module.exports = function (eleventyConfig) {
  // Passthrough copy static assets
  const passthroughs = [
    "style.css",
    "site.js",
    "calculators.js",
    "ads.txt",
    "robots.txt",
    "sitemap.xml",
    "search-index.json",
    "assets",
    "fonts",
    "favicon.ico",
    "favicon.svg",
    "favicon-16x16.png",
    "favicon-32x32.png",
    "apple-touch-icon.png",
    "site.webmanifest",
  ];
  for (const item of passthroughs) {
    eleventyConfig.addPassthroughCopy(item);
  }

  return {
    dir: {
      input: "src",
      includes: "_includes",
      output: "_site",
    },
    templateFormats: ["html", "njk", "md"],
    htmlTemplateEngine: "njk",
  };
};
