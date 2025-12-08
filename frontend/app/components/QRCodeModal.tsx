'use client';

import { QRCodeSVG } from 'qrcode.react';
import { useRef } from 'react';
import { API_URL } from '../api/config';

interface QRCodeModalProps {
    shortCode: string | null;
    isOpen: boolean;
    onClose: () => void;
}

export default function QRCodeModal({ shortCode, isOpen, onClose }: QRCodeModalProps) {
    const qrRef = useRef<HTMLDivElement>(null);

    if (!isOpen || !shortCode) return null;

    const fullUrl = `${API_URL}/urls/${shortCode}`;

    const downloadQR = () => {
        if (!qrRef.current) return;

        const svg = qrRef.current.querySelector('svg');
        if (!svg) return;

        try {
            const svgData = new XMLSerializer().serializeToString(svg);
            const canvas = document.createElement('canvas');
            const ctx = canvas.getContext('2d');
            if (!ctx) return;

            const img = new Image();
            const svgBlob = new Blob([svgData], { type: 'image/svg+xml;charset=utf-8' });
            const url = URL.createObjectURL(svgBlob);

            img.onload = () => {
                canvas.width = img.width;
                canvas.height = img.height;
                ctx.drawImage(img, 0, 0);
                canvas.toBlob((blob) => {
                    if (blob) {
                        const downloadUrl = URL.createObjectURL(blob);
                        const a = document.createElement('a');
                        a.href = downloadUrl;
                        a.download = `qr-${shortCode}.png`;
                        document.body.appendChild(a);
                        a.click();
                        document.body.removeChild(a);
                        URL.revokeObjectURL(downloadUrl);
                    }
                    URL.revokeObjectURL(url);
                });
            };

            img.onerror = () => {
                URL.revokeObjectURL(url);
                alert('Failed to generate QR code image');
            };

            img.src = url;
        } catch (error) {
            console.error('Error downloading QR code:', error);
            alert('Failed to download QR code');
        }
    };

    return (
        <div
            className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50"
            onClick={onClose}
        >
            <div
                className="bg-white p-6 rounded-lg shadow-xl max-w-md w-full mx-4"
                onClick={(e) => e.stopPropagation()}
            >
                <div className="flex justify-between items-center mb-4">
                    <h2 className="text-xl font-bold">QR Code</h2>
                    <button
                        onClick={onClose}
                        className="text-gray-500 hover:text-gray-700 text-2xl leading-none"
                    >
                        ×
                    </button>
                </div>

                <div ref={qrRef} className="flex flex-col items-center mb-4">
                    <QRCodeSVG
                        value={fullUrl}
                        size={256}
                        level="H"
                        includeMargin={true}
                    />
                    <p className="mt-4 text-sm text-gray-600 break-all text-center max-w-xs">
                        {fullUrl}
                    </p>
                </div>

                <div className="flex gap-2">
                    <button
                        onClick={downloadQR}
                        className="flex-1 bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600 transition-colors"
                    >
                        📥 Download PNG
                    </button>
                    <button
                        onClick={() => {
                            navigator.clipboard.writeText(fullUrl);
                            alert('QR code URL copied to clipboard!');
                        }}
                        className="flex-1 bg-green-500 text-white px-4 py-2 rounded hover:bg-green-600 transition-colors"
                    >
                        📋 Copy URL
                    </button>
                </div>
            </div>
        </div>
    );
}