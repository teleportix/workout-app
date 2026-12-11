import {useEffect, useRef, useState} from "react";
import {useNavigate, Link} from "react-router-dom";
import { LoaderCircle, CircleCheck, CircleX} from "lucide-react";
import axios from "axios";

import {Card, CardTitle, CardDescription} from "@/components/ui/card";

export default function OAuthCallbackPage() {
    const [status, setStatus] = useState("loading");
    const [userName, setUserName] = useState(null);

    const navigate = useNavigate();
    const started = useRef(false);

    useEffect(() => {
        if (started.current) return;
        started.current = true;

        async function handleCallback() {
            const params = new URLSearchParams(window.location.search);

            const code = params.get("code");
            const error = params.get("error");

            if (error || !code) {
                setStatus("error");
                return;
            }

            try {
                const response = await axios.post(`${import.meta.env.VITE_API_URL}/auth/google/callback`, {code}).then((response) => {
                    setUserName(`${response.data}`.trim())
                })

                setStatus("success");

                setTimeout(() => {
                    navigate("/home", {replace: true});
                }, 2000);

            } catch (error) {
                console.error("Google authentication failed:", error);
                setStatus("error");
            }
        }

        handleCallback();
    }, [navigate]);


    const title = {
        loading: "Completing sign-in...",
        success: userName ? `Welcome, ${userName}!` : "Successfully signed in!",
        error: "Authentication failed",
    };

    const description = {
        loading: "Please wait while we securely authenticate your account.",
        success: "Your account is ready. Redirecting you to your dashboard.",
        error: "We couldn't complete your Google sign-in. Please try again.",
    };

    return (


        <main className="flex min-h-screen items-center justify-center bg-background p-6">
            <Card
                className="flex min-h-[280px] w-full max-w-[440px] flex-col items-center justify-center gap-8 rounded-3xl border bg-card px-8 py-10 shadow-sm">

                {/* Authentication status */}
                <div className="flex w-full flex-col items-center gap-5 text-center">

                    {status === "loading" && (
                        <LoaderCircle className="size-10 animate-spin text-muted-foreground"/>
                    )}

                    {status === "success" && (
                        <CircleCheck className="size-10 text-green-600" strokeWidth={1.8}/>
                    )}

                    {status === "error" && (
                        <CircleX className="size-10 text-destructive" strokeWidth={1.8}/>
                    )}

                    <div className="space-y-2">
                        <CardTitle className="text-xl font-semibold">
                            {title[status]}
                        </CardTitle>

                        <CardDescription className="text-sm leading-relaxed">
                            {description[status]}
                        </CardDescription>
                    </div>
                </div>

                {/* Bottom message */}
                <div className="text-center text-sm text-muted-foreground">
                    {status === "loading" && (
                        "You will be redirected automatically."
                    )}

                    {status === "success" && (
                        "Welcome to Workout App!"
                    )}

                    {status === "error" && (
                        <Link
                            to="/"
                            className="underline underline-offset-4 transition-colors hover:text-primary"
                        >
                            Return to homepage
                        </Link>
                    )}
                </div>

            </Card>
        </main>


    );
}
