import type {ReactNode} from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import HomepageFeatures from '@site/src/components/HomepageFeatures';
import Heading from '@theme/Heading';

import styles from './index.module.css';

function HomepageHeader() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <Heading as="h1" className="hero__title">
          {siteConfig.title}
        </Heading>
        <p className="hero__subtitle">{siteConfig.tagline}</p>
        <div className={styles.buttons}>
          <Link
            className="button button--secondary button--lg"
            to="/docs/intro">
            WELLCOME TO THE PHYSICAL AI TEXTBOOK
          </Link>
        </div>
      </div>
    </header>
  );
}

function HomepageImages() {
  return (
    <div className={styles.homepageImages}>
      <img
        src="C:\Users\user\OneDrive\Desktop\Robot Brain Builders\physical-ai-textbook\static\img\FIRST.jpg"
        alt="AI and Technology"
        className={styles.homepageImage}
      />
      <img
        src="C:\Users\user\OneDrive\Desktop\Robot Brain Builders\physical-ai-textbook\static\img\SECOND.jpg"
        alt="Robot working"
        className={styles.homepageImage}
      />
      <img
        src="C:\Users\user\OneDrive\Desktop\Robot Brain Builders\physical-ai-textbook\static\img\HAND_LEARNING.jpg"
        alt="Integrated Cloud System"
        className={styles.homepageImage}
      />
    </div>
  );
}

export default function Home(): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title={`Hello from ${siteConfig.title}`}
      description="Description will go into a meta tag in <head />">
      <HomepageHeader />
      <main>
        <HomepageFeatures />
      </main>
    </Layout>
  );
}
