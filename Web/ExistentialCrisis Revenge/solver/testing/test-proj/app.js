const express = require("express");
const { JSDOM } = require("jsdom");
const createDOMPurify = require("dompurify");

const window = new JSDOM('').window;
const DOMPurify = createDOMPurify(window);

const app = express();
app.set("view engine", "ejs");
app.set("views", "./views");

app.get("/dashboard", (req, res) => {
  if (req.socket.remoteAddress.search("127.0.0.1") === -1) {
    console.log(req.socket.remoteAddress);
    return res.status(403).json({ message: "Access denied" });
  }

  const rawQuery = req.query.cok || "";
  const sanitized = DOMPurify.sanitize(rawQuery, {
    ALLOWED_TAGS: ["div", "img"],
    ALLOWED_ATTR: ["src", "alt", "style", "loading"]
  });

  res.render("dashboard", {
    data: sanitized,
    username: "adminkandlu"
  });
});

app.listen(3000, () => {
  console.log("Server running on http://localhost:3000");
});
