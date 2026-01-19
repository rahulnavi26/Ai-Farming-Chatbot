// middleware.js
export const verifyAdmin = (req, res, next) => {
  const user = req.session.user; // get logged-in user from session
  if (!user)
    return res.status(401).json({ success: false, message: "Not logged in" });

  if (user.role !== "admin")
    return res.status(403).json({ success: false, message: "Access denied" });

  req.user = user; // attach user to request if needed
  next();
};
