-- Embed the archived Mermaid graph in the offline pathway.
function CodeBlock(block)
  if block.classes:includes("mermaid") then
    -- Size the renderer for the archived diagram as its evidence links grow.
    local svg = pandoc.system.with_temporary_directory("beal-mermaid", function(dir)
      local config = pandoc.path.join({dir, "mermaid.json"})
      local file = assert(io.open(config, "w"))
      file:write(string.format('{"maxTextSize":%d}', #block.text + 1024))
      file:close()
      return pandoc.pipe("mmdc", {
        "--configFile", config, "--input", "-", "--output", "-", "--outputFormat", "svg",
        "--svgId", "proof-map-svg", "--theme", "neutral",
        "--backgroundColor", "transparent", "--quiet"
      }, block.text)
    end)
    -- Mermaid can return an error diagram with a successful exit status.
    if not svg:find('href="#approximation-question"', 1, true) then
      error("Rendered proof map has no link to the approximation question. Check the Mermaid output and its size limit.")
    end
    return pandoc.RawBlock("html", svg)
  end
end
