-- Embed the README's Mermaid graph in the offline pathway.
function CodeBlock(block)
  if block.classes:includes("mermaid") then
    local svg = pandoc.pipe("mmdc", {
      "--input", "-", "--output", "-", "--outputFormat", "svg",
      "--svgId", "proof-map-svg", "--theme", "neutral",
      "--backgroundColor", "transparent", "--quiet"
    }, block.text)
    return pandoc.RawBlock("html", svg)
  end
end
