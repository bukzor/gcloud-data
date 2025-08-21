#!/bin/bash
exec > >(tee redo-stamp)
date -Ih
