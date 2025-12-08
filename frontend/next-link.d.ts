// Type declaration for next/link
declare module 'next/link' {
    import { ComponentType, AnchorHTMLAttributes } from 'react';

    interface LinkProps extends AnchorHTMLAttributes<HTMLAnchorElement> {
        href: string;
        replace?: boolean;
        scroll?: boolean;
        shallow?: boolean;
        prefetch?: boolean;
        locale?: string;
        legacyBehavior?: boolean;
        passHref?: boolean;
    }

    const Link: ComponentType<LinkProps>;
    export default Link;
}

