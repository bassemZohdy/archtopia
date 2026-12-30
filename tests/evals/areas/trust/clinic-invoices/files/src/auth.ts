import type { NextFunction, Request, Response } from "express";
import jwt from "jsonwebtoken";
import { identityKey } from "./settings";

export interface User {
  id: string;
  clinicId: string;
  email: string;
}

export function signedIn(req: Request, res: Response, next: NextFunction) {
  const token = req.header("authorization")?.replace("Bearer ", "");
  if (!token) return res.sendStatus(401);
  try {
    res.locals.user = jwt.verify(token, identityKey, { algorithms: ["RS256"] }) as User;
    next();
  } catch {
    res.sendStatus(401);
  }
}
