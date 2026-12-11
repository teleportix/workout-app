
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  LoaderCircle,
  CheckCircle2,
  AlertCircle,
} from "lucide-react";

import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import axios from "axios";

export default function OAuthCallbackPage() {
  const [status, setStatus] = useState("loading");
  const navigate = useNavigate();

  useEffect(() => {
    async function handleCallback() {

      const params = new URLSearchParams(window.location.search);
      const code = params.get("code");
      console.log(`code is = ${code}`);

      if (code){
        await axios.post(`${import.meta.env.VITE_API_URL}/auth/google/callback`, {code})
      }else{
        setStatus("error");
      }
    }

    handleCallback();
  }, [navigate]);

  return (
    <main className="flex min-h-screen items-center justify-center bg-muted/40 p-4">
      <Card className="w-full max-w-md">
        <CardHeader className="items-center text-center space-y-2">
          <div className="flex size-14 items-center justify-center rounded-full bg-muted">
            {status === "loading" && (
              <LoaderCircle className="size-7 animate-spin text-primary" />
            )}

            {status === "success" && (
              <CheckCircle2 className="size-7 text-green-600" />
            )}

            {status === "error" && (
              <AlertCircle className="size-7 text-destructive" />
            )}
          </div>

          <CardTitle>
            {status === "loading" && "Completing sign-in"}
            {status === "success" && "Successfully signed in!"}
            {status === "error" && "Authentication failed"}
          </CardTitle>

          <CardDescription>
            {status === "loading" &&
              "Please wait while we authenticate your account."}

            {status === "success" &&
              "Your account is ready. Redirecting you to your dashboard..."}

            {status === "error" &&
              "We couldn't complete your Google sign-in. Please try again."}
          </CardDescription>
        </CardHeader>

        {status === "error" && (
          <CardContent>
            <Button
              className="w-full"
              onClick={() => navigate("/login", { replace: true })}
            >
              Back to login
            </Button>
          </CardContent>
        )}
      </Card>
    </main>
  );
}

// export default function GoogleCallbackPage() {
//     useEffect(() => {
//         const queryParams = new URLSearchParams(window.location.search)
//
//         const code = queryParams.get("code")
//
//         if (code) {
//             axios.post(`${import.meta.env.VITE_API_URL}`, code)
//         } else {
//
//         }
//     }, []);
// }