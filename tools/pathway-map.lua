-- Embed the README's Mermaid graph in the offline pathway.
function CodeBlock(block)
  if block.classes:includes("mermaid") then
    local svg = pandoc.pipe("mmdc", {
      "--input", "-", "--output", "-", "--outputFormat", "svg",
      "--svgId", "proof-map-svg", "--theme", "neutral",
      "--backgroundColor", "transparent", "--quiet"
    }, block.text)
    -- Mermaid can return an error diagram with a successful exit status.
    if not svg:find('href="#current-direction"', 1, true) then
      error("Rendered proof map has no link to the current direction. Check the Mermaid output and its size limit.")
    end
    return pandoc.RawBlock("html", svg)
  end
end
