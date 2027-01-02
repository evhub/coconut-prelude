#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9a182f4c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/cabal_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Package descriptions from Cabal's own tests (by the Cabal development team, under
the BSD license), for test_cabal. Their versions are those of formats that there
really are. What's expected of them is what Haskell gives, as of Cabal-syntax 3.18.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

#: ones with something wrong, and what's wrong
ERRORS: T.Dict[str, (_coconut.typing.Tuple[str, str])] = {  #10 (line in Coconut source)
    "MiniAgda": (  #11 (line in Coconut source)
        """
name:            MiniAgda
version:         0.2017.02.18
build-type:      Simple
cabal-version:   1.22
license:         OtherLicense
license-file:    LICENSE
author:          Andreas Abel and Karl Mehltretter
maintainer:      Andreas Abel <andreas.abel@ifi.lmu.de>
homepage:        http://www.tcs.ifi.lmu.de/~abel/miniagda/
bug-reports:     https://github.com/andreasabel/miniagda/issues
category:        Dependent types
synopsis:        A toy dependently typed programming language with type-based termination.
description:
  MiniAgda is a tiny dependently-typed programming language in the style
  of Agda. It serves as a laboratory to test potential additions to the
  language and type system of Agda. MiniAgda's termination checker is a
  fusion of sized types and size-change termination and supports
  coinduction. Equality incorporates eta-expansion at record and
  singleton types. Function arguments can be declared as static; such
  arguments are discarded during equality checking and compilation.

  Recent features include bounded size quantification and destructor
  patterns for a more general handling of coinduction.

tested-with:        GHC == 7.6.3
                    GHC == 7.8.4
                    GHC == 7.10.3
                    GHC == 8.0.1

extra-source-files: Makefile

data-files:         test/succeed/Makefile
                    test/succeed/*.ma
                    test/fail/Makefile
                    test/fail/*.ma
                    test/fail/*.err
                    test/fail/adm/*.ma
                    test/fail/adm/*.err
                    lib/*.ma
source-repository head
  type:     git
  location: https://github.com/andreasabel/miniagda

executable miniagda
  hs-source-dirs:   src
  build-depends:    array >= 0.3 && < 0.6,
                    base >= 4.6 && < 4.11,
                    containers >= 0.3 && < 0.6,
                    haskell-src-exts >= 1.17 && < 1.18,
                    mtl >= 2.2.0.1 && < 2.3,
                    pretty >= 1.0 && < 1.2
  build-tools:      happy >= 1.15 && < 2,
                    alex >= 3.0 && < 4
  default-language: Haskell98
  default-extensions: CPP
                    MultiParamTypeClasses
                    TypeSynonymInstances
                    FlexibleInstances
                    FlexibleContexts
                    GeneralizedNewtypeDeriving
                    NoMonomorphismRestriction
                    PatternGuards
                    TupleSections
                    NamedFieldPuns
  main-is:          Main.hs
  other-modules:    Abstract
                    Collection
                    Concrete
                    Eval
                    Extract
                    HsSyntax
                    Lexer
                    Main
                    Parser
                    Polarity
                    PrettyTCM
                    ScopeChecker
                    Semiring
                    SparseMatrix
                    TCM
                    Termination
                    ToHaskell
                    Tokens
                    TraceError
                    TreeShapedOrder
                    TypeChecker
                    Util
                    Value
                    Warshall
""",  #102 (line in Coconut source)
        """
MiniAgda.cabal:2:27:\x20
unexpected Version digit with leading zero

"""),  #107 (line in Coconut source)
    "big-version": (  #109 (line in Coconut source)
        """
cabal-version:       3.0
name:                big-version
-- 10 digits
version:             1234567890

library
  default-language: Haskell2010
""",  #118 (line in Coconut source)
        """
big-version.cabal:4:32:\x20
unexpected At most 9 numbers are allowed per version number part

"""),  #123 (line in Coconut source)
    "common1": (  #125 (line in Coconut source)
        """
cabal-version:       2.2
name:                common
version:             0
synopsis:            Common-stanza demo demo
build-type:          Simple

source-repository head
  Type:     git
  Location: https://github.com/hvr/-.git

common windows
  if os(windows)
    build-depends: Win32

-- Non-existing common stanza
common deps
  import: windo
  build-depends:
    base >=4.10 && <4.11,
    containers

library
  import: deps

  default-language: Haskell2010
  exposed-modules:  ElseIf

  build-depends:
    ghc-prim
""",  #156 (line in Coconut source)
        """
common1.cabal:17:3: Undefined common stanza imported: windo
"""),  #159 (line in Coconut source)
    "common2": (  #161 (line in Coconut source)
        """
cabal-version:       2.2
name:                common
version:             0
synopsis:            Common-stanza demo demo
build-type:          Simple

source-repository head
  Type:     git
  Location: https://github.com/hvr/-.git

-- Used before use
common deps
  import: windows
  build-depends:
    base >=4.10 && <4.11,
    containers

common windows
  if os(windows)
    build-depends: Win32

library
  import: deps

  default-language: Haskell2010
  exposed-modules:  ElseIf

  build-depends:
    ghc-prim
""",  #192 (line in Coconut source)
        """
common2.cabal:13:3: Undefined common stanza imported: windows
"""),  #195 (line in Coconut source)
    "common3": (  #197 (line in Coconut source)
        """
cabal-version:       2.2
name:                common
version:             0
synopsis:            Common-stanza demo demo
build-type:          Simple

source-repository head
  Type:     git
  Location: https://github.com/hvr/-.git

common windows
  if os(windows)
    build-depends: Win32

common deps
  import: windows
  build-depends:
    base >=4.10 && <4.11,
    containers

-- Duplicate
common deps

library
  import: deps

  default-language: Haskell2010
  exposed-modules:  ElseIf

  build-depends:
    ghc-prim
""",  #230 (line in Coconut source)
        """
common3.cabal:22:1: Duplicate common stanza: deps
"""),  #233 (line in Coconut source)
    "forward-compat": (  #235 (line in Coconut source)
        """
cabal-version: 99999.9
name: future
============
Lexically completely changed future
""",  #241 (line in Coconut source)
        """
forward-compat.cabal:0:0: Unsupported cabal format version in cabal-version field: 99999.9.
Current cabal-version values are listed at https://cabal.readthedocs.io/en/stable/file-format-changelog.html.
"""),  #245 (line in Coconut source)
    "forward-compat2": (  #247 (line in Coconut source)
        """
name:                common
version:             0
synopsis:            Common-stanza demo demo
build-type:          Simple
cabal-version:       2.2

source-repository head
  Type:     git
  Location: https://github.com/hvr/-.git

library
  default-language: Haskell2010
  exposed-modules:  ElseIf

  build-depends:
    ghc-prim
""",  #265 (line in Coconut source)
        """
forward-compat2.cabal:5:1: cabal-version should be at the beginning of the file starting with spec version 2.2.
Current cabal-version values are listed at https://cabal.readthedocs.io/en/stable/file-format-changelog.html.
"""),  #269 (line in Coconut source)
    "forward-compat3": (  #271 (line in Coconut source)
        """
cabal-version:       99999.99
name:                forward-compat
version:             0
synopsis:            Forward compat, too new cabal-version: we fail.
build-type:          Simple

source-repository head
  Type:     git
  Location: https://github.com/hvr/-.git

library
  default-language: Haskell2010
  exposed-modules:  ElseIf

  build-depends:
    ghc-prim
""",  #289 (line in Coconut source)
        """
forward-compat3.cabal:0:0: Unsupported cabal format version in cabal-version field: 99999.99.
Current cabal-version values are listed at https://cabal.readthedocs.io/en/stable/file-format-changelog.html.
"""),  #293 (line in Coconut source)
    "issue-5055-2": (  #295 (line in Coconut source)
        """
name:                issue
version:             5055
synopsis:            no type in all branches
description:         no type in all branches.
license:             BSD3
category:            Test
build-type:          Simple
cabal-version:       >=2.0

executable flag-test-exe
  main-is: FirstMain.hs
  build-depends: base >= 4.8 && < 5
  default-language: Haskell2010

test-suite flag-cabal-test
  -- TODO: fix so `type` can be on the top level
  build-depends:       base >= 4.8 && < 5
  default-language:    Haskell2010

  if os(windows)
    main-is:             FirstMain.hs
    type:                exitcode-stdio-1.0
  else:
    main-is:             SecondMain.hs
    type:                exitcode-stdio-1.0
""",  #322 (line in Coconut source)
        """
issue-5055-2.cabal:15:1: Test suite "flag-cabal-test" is missing required field "type" or the field is not present in all conditional branches. The available test types are: exitcode-stdio-1.0, detailed-0.9
"""),  #325 (line in Coconut source)
    "issue-5055": (  #327 (line in Coconut source)
        """
name:                issue
version:             5055
synopsis:            no type in all branches
description:         no type in all branches.
license:             BSD3
category:            Test
build-type:          Simple
cabal-version:       >=2.0

executable flag-test-exe
  main-is: FirstMain.hs
  build-depends: base >= 4.8 && < 5
  default-language: Haskell2010

test-suite flag-cabal-test
  build-depends:       base >= 4.8 && < 5
  default-language:    Haskell2010

  if os(windows)
    main-is:             FirstMain.hs
    type:                exitcode-stdio-1.0
""",  #350 (line in Coconut source)
        """
issue-5055.cabal:15:1: Test suite "flag-cabal-test" is missing required field "type" or the field is not present in all conditional branches. The available test types are: exitcode-stdio-1.0, detailed-0.9
"""),  #353 (line in Coconut source)
    "leading-comma-2": (  #355 (line in Coconut source)
        """
cabal-version:       2.4
-- too small cabal-version

name:                leading-comma
version:             0
synopsis:            leading comma, trailing comma, or ordinary
build-type:          Simple

library
  default-language: Haskell2010
  exposed-modules:
    , LeadingComma
    , LeadingComma

  build-depends: base, containers

  build-depends:
    deepseq,
    transformers,

  build-depends:
    , filepath
    , directory
""",  #380 (line in Coconut source)
        """
leading-comma-2.cabal:12:5:\x20
unexpected ','
expecting white space, "\\"" or end of input

"""),  #386 (line in Coconut source)
    "leading-comma-2b": (  #388 (line in Coconut source)
        """
cabal-version:       2.4
-- too small cabal-version

name:                leading-comma
version:             0
synopsis:            leading comma, trailing comma, or ordinary
build-type:          Simple

library
  default-language: Haskell2010
  exposed-modules:
    TrailingComma,
    TrailingComma2,

  build-depends: base, containers

  build-depends:
    deepseq,
    transformers,

  build-depends:
    , filepath
    , directory
""",  #413 (line in Coconut source)
        """
leading-comma-2b.cabal:13:20:\x20
unexpected end of input
expecting white space or "\\""

"""),  #419 (line in Coconut source)
    "leading-comma-2c": (  #421 (line in Coconut source)
        """
cabal-version:       3.0
name:                leading-comma
version:             0
synopsis:            leading comma, trailing comma, or ordinary
build-type:          Simple

library
  default-language: Haskell2010
  exposed-modules:
    LeadingComma, MixedComma NoComma
  \x20

  build-depends: base, containers

  build-depends:
    deepseq,
    transformers,

  build-depends:
    , filepath
    , directory
""",  #444 (line in Coconut source)
        """
leading-comma-2c.cabal:10:30:\x20
unexpected 'N'
expecting space, comma, white space or end of input

"""),  #450 (line in Coconut source)
    "leading-comma": (  #452 (line in Coconut source)
        """
name:                leading-comma
version:             0
synopsis:            leading comma, trailing comma, or ordinary
build-type:          Simple
-- too small cabal-version
cabal-version:       2.0

library
  default-language: Haskell2010
  exposed-modules:  LeadingComma

  build-depends: base, containers

  build-depends:
    deepseq,
    transformers,

  build-depends:
    , filepath
    , directory
""",  #474 (line in Coconut source)
        """
leading-comma.cabal:16:18:\x20
unexpected end of input
expecting white space

"""),  #480 (line in Coconut source)
    "libpq1": (  #482 (line in Coconut source)
        """
Name:                postgresql-libpq
Version:             0.9.4.2
Synopsis:            low-level binding to libpq

Description:         This is a binding to libpq: the C application
                     programmer's interface to PostgreSQL. libpq is a
                     set of library functions that allow client
                     programs to pass queries to the PostgreSQL
                     backend server and to receive the results of
                     these queries.

Homepage:            https://github.com/phadej/postgresql-libpq
License:             BSD3
License-file:        LICENSE
Author:              Grant Monroe, Leon P Smith, Joey Adams
Maintainer:          Oleg Grenrus <oleg.grenrus@iki.fi>
Copyright:           (c) 2010 Grant Monroe
                     (c) 2011 Leon P Smith
Category:            Database
Build-type:          Custom
Extra-source-files:  cbits/noticehandlers.h
Cabal-version:       >=1.8
Tested-with:
  GHC==7.0.4,
  GHC==7.2.2,
  GHC==7.4.2,
  GHC==7.6.3,
  GHC==7.8.4,
  GHC==7.10.3,
  GHC==8.0.2,
  GHC==8.2.2,
  GHC==8.4.3,
  GHC==8.6.1

extra-source-files:
  CHANGELOG.md

Custom-setup
  setup-depends:
    base >= 4.3 && <5, Cabal >= 1.10 && <2.5

-- If true,  use pkg-config,  otherwise use the pg_config based build
-- configuration
Flag use-pkg-config
  default: False
  manual:  True

Library
  hs-source-dirs:      src
  c-sources:           cbits/noticehandlers.c
  include-dirs:        cbits
  Exposed-modules:     Database.PostgreSQL.LibPQ
                       Database.PostgreSQL.LibPQ.Internal
  Build-depends:       base       >=4.3     && <4.13
                     , bytestring >=0.9.1.0 && <0.11

  if !os(windows)
    Build-depends:     unix  >=2.4.2.0 && <2.8

  if os(windows)
    Build-depends:     Win32 >=2.2.0.2 && <2.7

  GHC-Options:       -Wall

  if flag(use-pkg-config)
    Pkgconfig-depends:   libpq ==9.3h
  else
    if os(windows)
      -- Due to https://sourceware.org/bugzilla/show_bug.cgi?id=22948,
      -- if we specify pq instead of libpq, then ld might link against
      -- libpq.dll directly, which can lead to segfaults. As a temporary hack,
      -- we force ld to link against the libpq.lib import library directly
      -- by specifying libpq here.
      Extra-Libraries:   libpq
    else
      Extra-Libraries:     pq
      if os(openbsd)
        Extra-Libraries:     crypto ssl

  -- Other-modules:
  Build-tools:       hsc2hs
""",  #565 (line in Coconut source)
        """
libpq1.cabal:66:37:\x20
unexpected 'h'
expecting ".", "-", white space, "&&", "||", comma or end of input

"""),  #571 (line in Coconut source)
    "libpq2": (  #573 (line in Coconut source)
        """
Cabal-version:       3.0
Name:                postgresql-libpq
Version:             0.9.4.2
Synopsis:            low-level binding to libpq

Description:         This is a binding to libpq: the C application
                     programmer's interface to PostgreSQL. libpq is a
                     set of library functions that allow client
                     programs to pass queries to the PostgreSQL
                     backend server and to receive the results of
                     these queries.

Homepage:            https://github.com/phadej/postgresql-libpq
License:             BSD-3-Clause
License-file:        LICENSE
Author:              Grant Monroe, Leon P Smith, Joey Adams
Maintainer:          Oleg Grenrus <oleg.grenrus@iki.fi>
Copyright:           (c) 2010 Grant Monroe
                     (c) 2011 Leon P Smith
Category:            Database
Build-type:          Custom
Extra-source-files:  cbits/noticehandlers.h
Tested-with:
  GHC==7.0.4,
  GHC==7.2.2,
  GHC==7.4.2,
  GHC==7.6.3,
  GHC==7.8.4,
  GHC==7.10.3,
  GHC==8.0.2,
  GHC==8.2.2,
  GHC==8.4.3,
  GHC==8.6.1

extra-source-files:
  CHANGELOG.md

Custom-setup
  setup-depends:
    base >= 4.3 && <5, Cabal >= 1.10 && <2.5

-- If true,  use pkg-config,  otherwise use the pg_config based build
-- configuration
Flag use-pkg-config
  default: False
  manual:  True

Library
  hs-source-dirs:      src
  c-sources:           cbits/noticehandlers.c
  include-dirs:        cbits
  Exposed-modules:     Database.PostgreSQL.LibPQ
                       Database.PostgreSQL.LibPQ.Internal
  Build-depends:       base       >=4.3     && <4.13
                     , bytestring >=0.9.1.0 && <0.11

  if !os(windows)
    Build-depends:     unix  >=2.4.2.0 && <2.8

  if os(windows)
    Build-depends:     Win32 >=2.2.0.2 && <2.7

  GHC-Options:       -Wall

  if flag(use-pkg-config)
    Pkgconfig-depends:   libpq >=9.*
  else
    if os(windows)
      -- Due to https://sourceware.org/bugzilla/show_bug.cgi?id=22948,
      -- if we specify pq instead of libpq, then ld might link against
      -- libpq.dll directly, which can lead to segfaults. As a temporary hack,
      -- we force ld to link against the libpq.lib import library directly
      -- by specifying libpq here.
      Extra-Libraries:   libpq
    else
      Extra-Libraries:     pq
      if os(openbsd)
        Extra-Libraries:     crypto ssl

  -- Other-modules:
  Build-tools-depends:       hsc2hs:hsc2hs
""",  #656 (line in Coconut source)
        """
libpq2.cabal:66:36:\x20
unexpected '*'
expecting white space, "&&", "||", comma or end of input

"""),  #662 (line in Coconut source)
    "mixin-1": (  #664 (line in Coconut source)
        """
cabal-version: 2.4
name: mixin
version: 0

-- mixin field:
-- in 2.2 we got leading/trailing commas
-- in 3.0 we got lax space parsing
--
-- This should fail
executable str-example
  main-is:             Main.hs
  build-depends:       base, str-string, str-bytestring
  mixins:              str-string     ( Str as Str.String     ),
                       str-bytestring ( Str as Str.ByteString ),
  hs-source-dirs:      str-example
""",  #681 (line in Coconut source)
        """
mixin-1.cabal:13:41:\x20
unexpected space after parenthesis, use cabal-version: 3.0 or higher

"""),  #686 (line in Coconut source)
    "mixin-2": (  #688 (line in Coconut source)
        """
cabal-version: 2.2
name: mixin
version: 0

-- mixin field:
-- in 2.2 we got leading/trailing commas
-- in 2.2 we got lax space parsing
--
-- This should fail
executable str-example
  main-is:             Main.hs
  build-depends:       base, str-string, str-bytestring
  mixins:              str-string     hiding ( Foo )
  hs-source-dirs:      str-example
""",  #704 (line in Coconut source)
        """
mixin-2.cabal:13:48:\x20
unexpected space after parenthesis, use cabal-version: 3.0 or higher

"""),  #709 (line in Coconut source)
    "multiple-libs": (  #711 (line in Coconut source)
        """
name:                multipleLibs
version:             0
synopsis:            multiple main/nameless libs
build-type:          Simple
cabal-version:       1.20

library
  default-language: Haskell2010
  exposed-modules:  ElseIf
  build-depends:    base

library
  default-language: Haskell2010
  exposed-modules:  ElseIf
""",  #727 (line in Coconut source)
        """
multiple-libs.cabal:12:1: Multiple main libraries; have you forgotten to specify a name for an internal library?
"""),  #730 (line in Coconut source)
    "noVersion": (  #732 (line in Coconut source)
        """
name:                noVersion
version:             0
synopsis:            -none in build-depends
build-type:          Simple
cabal-version:       1.20

library
  default-language: Haskell2010
  exposed-modules:  ElseIf
  build-depends:    bad-package -none
""",  #744 (line in Coconut source)
        """
noVersion.cabal:10:38:\x20
unexpected -none version range used. To use this syntax the package needs to specify at least 'cabal-version: 1.22'. Alternatively, if broader compatibility is important then use <0 or other empty range.

"""),  #749 (line in Coconut source)
    "noVersion2": (  #751 (line in Coconut source)
        """
name:                noVersion
version:             0
synopsis:            ^>= in build-depends
build-type:          Simple
cabal-version:       1.20

library
  default-language: Haskell2010
  exposed-modules:  ElseIf
  build-depends:    bad-package ^>= 2.0
""",  #763 (line in Coconut source)
        """
noVersion2.cabal:10:40:\x20
unexpected major bounded version syntax (caret, ^>=) used. To use this syntax the package need to specify at least 'cabal-version: 2.0'. Alternatively, if broader compatibility is important then use: >=2.0 && <2.1
expecting "." or "-"

"""),  #769 (line in Coconut source)
    "range-ge-wild": (  #771 (line in Coconut source)
        """
name:                range-ge-wild
version:             0
synopsis:            Wild range after non-== op
build-type:          Simple
cabal-version:       >=1.10

library
  build-depends:
    -- comment, to check that position is right
    base >= 4.*
""",  #783 (line in Coconut source)
        """
range-ge-wild.cabal:10:16:\x20
unexpected wild-card version after non-== operator: ">="

"""),  #788 (line in Coconut source)
    "removed-fields": (  #790 (line in Coconut source)
        """
cabal-version:       3.0
name:                removed-fields
version:             0
synopsis:            some fields are removed
build-type:          Simple

library
  default-language: Haskell2010
  exposed-modules:  RemovedFields

  build-depends: base, containers

  extensions: CPP
  extensions: DeriveFunctor
""",  #806 (line in Coconut source)
        """
removed-fields.cabal:13:3: The field "extensions" is removed in the Cabal specification version 3.0. Please use 'default-extensions' or 'other-extensions' fields.
removed-fields.cabal:14:3: The field "extensions" is removed in the Cabal specification version 3.0. Please use 'default-extensions' or 'other-extensions' fields.
"""),  #810 (line in Coconut source)
    "spdx-1": (  #812 (line in Coconut source)
        """
cabal-version:       2.2
name:                spdx
version:             0
synopsis:            testing positive parsing of spdx identifiers
build-type:          Simple
license:             BSD3

library
  default-language: Haskell2010
""",  #823 (line in Coconut source)
        """
spdx-1.cabal:6:26:\x20
unexpected Unknown SPDX license identifier: 'BSD3' Do you mean BSD-3-Clause?

"""),  #828 (line in Coconut source)
    "spdx-2": (  #830 (line in Coconut source)
        """
cabal-version:       2.4
name:                spdx
version:             0
synopsis:            testing positive parsing of spdx identifiers
build-type:          Simple
license:             AGPL-1.0

library
  default-language: Haskell2010
""",  #841 (line in Coconut source)
        """
spdx-2.cabal:6:30:\x20
unexpected Unknown SPDX license identifier: 'AGPL-1.0'\x20

"""),  #846 (line in Coconut source)
    "spdx-3": (  #848 (line in Coconut source)
        """
cabal-version:       2.2
name:                spdx
version:             0
synopsis:            testing positive parsing of spdx identifiers
build-type:          Simple
license:             AGPL-1.0-only

library
  default-language: Haskell2010
""",  #859 (line in Coconut source)
        """
spdx-3.cabal:6:35:\x20
unexpected Unknown SPDX license identifier: 'AGPL-1.0-only'\x20

"""),  #864 (line in Coconut source)
    "undefined-flag": (  #866 (line in Coconut source)
        """
name:                hpython-test-common
version:             0.1.0.0
-- synopsis:
-- description:
license:             BSD3
license-file:        LICENSE
author:              Isaac Elliott
maintainer:          isaace71295@gmail.com
-- copyright:
category:            Testing
build-type:          Simple
extra-source-files:  CHANGELOG.md
cabal-version:       >=1.10

library
  exposed-modules:     Helpers
  build-depends:       base >=4.11 && <5
  hs-source-dirs:      src
  ghc-options:         -Wall
                       -Wincomplete-patterns
                       -Wincomplete-record-updates
                       -Wunused-imports
                       -fno-warn-name-shadowing
  if flag(development)
    ghc-options:       -Werror
  default-language:    Haskell2010
""",  #894 (line in Coconut source)
        """
undefined-flag.cabal:0:0: These flags are used without having been defined: development
"""),  #897 (line in Coconut source)
    "version-sets-1": (  #899 (line in Coconut source)
        """
cabal-version:       3.0
name:                version-sets
version:             0
synopsis:            version set notation

library
  default-language: Haskell2010
  build-depends: network == { }
""",  #909 (line in Coconut source)
        """
version-sets-1.cabal:8:31:\x20
unexpected "}"
expecting space or version digit (integral without leading zeroes)

"""),  #915 (line in Coconut source)
    "version-sets-2": (  #917 (line in Coconut source)
        """
cabal-version:       3.0
name:                version-sets
version:             0
synopsis:            version set notation

library
  default-language: Haskell2010
  build-depends: network >= { 2.8.0.0 }
""",  #927 (line in Coconut source)
        """
version-sets-2.cabal:8:29:\x20
unexpected "{"
expecting space or version digit (integral without leading zeroes)

"""),  #933 (line in Coconut source)
    "version-sets-3": (  #935 (line in Coconut source)
        """
cabal-version:       3.0
name:                version-sets
version:             0
synopsis:            version set notation

library
  default-language: Haskell2010
  build-depends: network == { 2.8.0.0, }
""",  #945 (line in Coconut source)
        """
version-sets-3.cabal:8:40:\x20
unexpected "}"
expecting space or version digit (integral without leading zeroes)

"""),  #951 (line in Coconut source)
    "version-sets-4": (  #953 (line in Coconut source)
        """
cabal-version:       3.0
name:                version-sets
version:             0
synopsis:            version set notation

library
  default-language: Haskell2010
  build-depends: network == { 2.8.* }
""",  #963 (line in Coconut source)
        """
version-sets-4.cabal:8:35:\x20
unexpected "*"
expecting version digit (integral without leading zeroes)

""")}  #969 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #10 (line in Coconut source)

#: ones without, and how they're printed, after the warnings about them
PRINTED: T.Dict[str, (_coconut.typing.Tuple[str, str])] = {  #974 (line in Coconut source)
    "Octree-0.5": (  #975 (line in Coconut source)
        """
name:                Octree
version:             0.5
stability:           beta
homepage:            https://github.com/mgajda/octree
package-url:         http://hackage.haskell.org/package/octree
synopsis:            Simple unbalanced Octree for storing data about 3D points
description:         Octree data structure is relatively shallow data structure for space partitioning.
category:            Data
license:             BSD3
license-file:        LICENSE

author:              Michal J. Gajda
copyright:           Copyright by Michal J. Gajda '2012
maintainer:          mjgajda@googlemail.com
bug-reports:         mailto:mjgajda@googlemail.com


build-type:          Simple
cabal-version:       >=1.8
tested-with:         GHC==7.0.4,GHC==7.4.1,GHC==7.4.2,GHC==7.6.0

source-repository head
  type:     git
  location: git@github.com:mgajda/octree.git

Library
   build-depends:    base>=4.0 && < 4.7, AC-Vector >= 2.3.0, QuickCheck >= 2.4.0
   exposed-modules:  Data.Octree
   other-modules:    Data.Octree.Internal
   exposed:          True
   extensions:       ScopedTypeVariables

Test-suite test_Octree
  Type:              exitcode-stdio-1.0
  Build-depends:     base>=4.0 && < 4.7, AC-Vector >= 2.3.0, QuickCheck >= 2.4.0
  Main-is:           tests/test_Octree.hs

Test-suite readme
\xa0\xa0type:           exitcode-stdio-1.0
  -- We have a symlink: README.lhs -> README.md
\xa0\xa0main-is:        README.lhs
  Build-depends:  base>=4.0 && < 4.7, AC-Vector >= 2.3.0, QuickCheck >= 2.4.0, markdown-unlit
\xa0\xa0ghc-options:    -pgmL markdown-unlit

""",  #1021 (line in Coconut source)
        """
Octree-0.5.cabal:39:1: Non breaking spaces at 39:1, 41:1, 43:1
cabal-version: >=1.8
name:          Octree
version:       0.5
license:       BSD3
license-file:  LICENSE
copyright:     Copyright by Michal J. Gajda '2012
maintainer:    mjgajda@googlemail.com
author:        Michal J. Gajda
stability:     beta
tested-with:   ghc ==7.0.4 ghc ==7.4.1 ghc ==7.4.2 ghc ==7.6.0
homepage:      https://github.com/mgajda/octree
package-url:   http://hackage.haskell.org/package/octree
bug-reports:   mailto:mjgajda@googlemail.com
synopsis:      Simple unbalanced Octree for storing data about 3D points
description:
    Octree data structure is relatively shallow data structure for space partitioning.

category:      Data
build-type:    Simple

source-repository head
    type:     git
    location: git@github.com:mgajda/octree.git

library
    exposed-modules: Data.Octree
    other-modules:   Data.Octree.Internal
    extensions:      ScopedTypeVariables
    build-depends:
        base >=4.0 && <4.7,
        AC-Vector >=2.3.0,
        QuickCheck >=2.4.0

test-suite test_Octree
    type:          exitcode-stdio-1.0
    main-is:       tests/test_Octree.hs
    build-depends:
        base >=4.0 && <4.7,
        AC-Vector >=2.3.0,
        QuickCheck >=2.4.0

test-suite readme
    type:          exitcode-stdio-1.0
    main-is:       README.lhs
    ghc-options:   -pgmL markdown-unlit
    build-depends:
        base >=4.0 && <4.7,
        AC-Vector >=2.3.0,
        QuickCheck >=2.4.0,
        markdown-unlit
"""),  #1074 (line in Coconut source)
    "big-version": (  #1076 (line in Coconut source)
        """
cabal-version:       3.0
name:                big-version
-- 9 digits
version:             123456789

library
  default-language: Haskell2010
""",  #1085 (line in Coconut source)
        """
cabal-version: 3.0
name:          big-version
version:       123456789

library
    default-language: Haskell2010
"""),  #1093 (line in Coconut source)
    "common-conditional": (  #1095 (line in Coconut source)
        """
cabal-version:       3.0
name:                common-conditional
version:             0
synopsis:            Common-stanza demo demo
build-type:          Simple

source-repository head
  Type:     git
  Location: https://github.com/hvr/-.git

flag foo
  manual: True
  default: True

common win-dows
  if os(windows)
    build-depends: Win32

common deps
  import: win-dows
  buildable: True
  build-depends:
    base >=4.10 && <4.11,
    containers

library
  if flag(foo)
    import: deps

  default-language: Haskell2010
  exposed-modules:  ElseIf

  build-depends:
    ghc-prim

test-suite tests
  -- buildable fields verify that we don't have duplicate field warnings
  buildable: True
  if os(windows)
    buildable: False

  if flag(foo)
    import: deps, win-dows

  type: exitcode-stdio-1.0
  main-is: Tests.hs

  build-depends:
    HUnit
""",  #1146 (line in Coconut source)
        """
cabal-version: 3.0
name:          common-conditional
version:       0
synopsis:      Common-stanza demo demo
build-type:    Simple

source-repository head
    type:     git
    location: https://github.com/hvr/-.git

flag foo
    manual: True

library
    exposed-modules:  ElseIf
    default-language: Haskell2010
    build-depends:    ghc-prim

    if flag(foo)
        build-depends:
            base >=4.10 && <4.11,
            containers

        if os(windows)
            build-depends: Win32

test-suite tests
    type:          exitcode-stdio-1.0
    main-is:       Tests.hs
    build-depends: HUnit

    if os(windows)
        buildable: False

    if flag(foo)
        build-depends:
            base >=4.10 && <4.11,
            containers

        if os(windows)
            build-depends: Win32

        if os(windows)
            build-depends: Win32
"""),  #1192 (line in Coconut source)
    "common": (  #1194 (line in Coconut source)
        """
name:                common
version:             0
x-revision:          1
synopsis:            Common-stanza demo demo
build-type:          Simple
cabal-version:       >=1.10
-- note: empty field
x-follows-version-policy:

source-repository head
  Type:     git
  Location: https://github.com/hvr/-.git

common deps
  build-depends:
    base >=4.10 && <4.11,
    containers

library
  import: deps

  default-language: Haskell2010
  exposed-modules:  "ElseIf"

  build-depends:
    ghc-prim

test-suite tests
  import: deps

  type: exitcode-stdio-1.0
  main-is: Tests.hs

  build-depends:
    HUnit
""",  #1231 (line in Coconut source)
        """
common.cabal:14:1: Ignoring section: common. You should set cabal-version: 2.2 or larger to use common stanzas.
common.cabal:20:3: Unknown field: import. You should set cabal-version: 2.2 or larger to use common stanzas
common.cabal:29:3: Unknown field: import. You should set cabal-version: 2.2 or larger to use common stanzas
cabal-version:            >=1.10
name:                     common
version:                  0
synopsis:                 Common-stanza demo demo
x-revision:               1
x-follows-version-policy:
build-type:               Simple

source-repository head
    type:     git
    location: https://github.com/hvr/-.git

library
    exposed-modules:  ElseIf
    default-language: Haskell2010
    build-depends:    ghc-prim

test-suite tests
    type:          exitcode-stdio-1.0
    main-is:       Tests.hs
    build-depends: HUnit
"""),  #1257 (line in Coconut source)
    "common2": (  #1259 (line in Coconut source)
        """
cabal-version:       2.2
name:                common
version:             0
synopsis:            Common-stanza demo demo
build-type:          Simple

source-repository head
  Type:     git
  Location: https://github.com/hvr/-.git

common win-dows
  if os(windows)
    build-depends: Win32

common deps
  import: win-dows
  buildable: True
  build-depends:
    base >=4.10 && <4.11,
    containers

library
  import: deps

  default-language: Haskell2010
  exposed-modules:  ElseIf

  build-depends:
    ghc-prim

-- .expr should show libVisible: False
library internal
  import: deps

  default-language: Haskell2010
  exposed-modules:  ElseIf2

  build-depends:
    ghc-prim

test-suite tests
  import: deps, win-dows

  -- buildable fields verify that we don't have duplicate field warnings
  buildable: True
  if os(windows)
    buildable: False

  type: exitcode-stdio-1.0
  main-is: Tests.hs

  build-depends:
    HUnit
""",  #1314 (line in Coconut source)
        """
cabal-version: 2.2
name:          common
version:       0
synopsis:      Common-stanza demo demo
build-type:    Simple

source-repository head
    type:     git
    location: https://github.com/hvr/-.git

library
    exposed-modules:  ElseIf
    default-language: Haskell2010
    build-depends:
        base >=4.10 && <4.11,
        containers,
        ghc-prim

    if os(windows)
        build-depends: Win32

library internal
    exposed-modules:  ElseIf2
    default-language: Haskell2010
    build-depends:
        base >=4.10 && <4.11,
        containers,
        ghc-prim

    if os(windows)
        build-depends: Win32

test-suite tests
    type:          exitcode-stdio-1.0
    main-is:       Tests.hs
    build-depends:
        base >=4.10 && <4.11,
        containers,
        HUnit

    if os(windows)
        build-depends: Win32

    if os(windows)
        build-depends: Win32

    if os(windows)
        buildable: False
"""),  #1364 (line in Coconut source)
    "common3": (  #1366 (line in Coconut source)
        """
cabal-version:       2.2
name:                common
version:             0
x-revision:          1
synopsis:            Common-stanza demo demo
build-type:          Simple
-- note: empty field
x-follows-version-policy:

source-repository head
  Type:     git
  Location: https://github.com/hvr/-.git

common deps
  build-depends:
    base >=4.10 && <4.11,
    containers

library
  default-language: Haskell2010
  exposed-modules:  "ElseIf"

  -- not first: will be omitted and generate warning
  import: deps

  build-depends:
    ghc-prim

test-suite tests
  import: deps

  type: exitcode-stdio-1.0
  main-is: Tests.hs

  build-depends:
    HUnit
""",  #1404 (line in Coconut source)
        """
common3.cabal:24:3: Unknown field: import. Common stanza imports should be at the top of the enclosing section
cabal-version:            2.2
name:                     common
version:                  0
synopsis:                 Common-stanza demo demo
x-revision:               1
x-follows-version-policy:
build-type:               Simple

source-repository head
    type:     git
    location: https://github.com/hvr/-.git

library
    exposed-modules:  ElseIf
    default-language: Haskell2010
    build-depends:    ghc-prim

test-suite tests
    type:          exitcode-stdio-1.0
    main-is:       Tests.hs
    build-depends:
        base >=4.10 && <4.11,
        containers,
        HUnit
"""),  #1431 (line in Coconut source)
    "elif": (  #1433 (line in Coconut source)
        """
name:                elif
version:             0
synopsis:            The elif demo
build-type:          Simple
cabal-version:       >=1.10

source-repository head
  Type:     git
  Location: https://github.com/hvr/-.git

library
  default-language: Haskell2010
  exposed-modules:  ElseIf

  if os(linux)
    build-depends: unix
  elif os(windows)
    build-depends: Win32
  else
    buildable: False
""",  #1455 (line in Coconut source)
        """
elif.cabal:17:3: invalid subsection "elif". You should set cabal-version: 2.2 or larger to use elif-conditionals.
elif.cabal:19:3: invalid subsection "else"
cabal-version: >=1.10
name:          elif
version:       0
synopsis:      The elif demo
build-type:    Simple

source-repository head
    type:     git
    location: https://github.com/hvr/-.git

library
    exposed-modules:  ElseIf
    default-language: Haskell2010

    if os(linux)
        build-depends: unix
"""),  #1475 (line in Coconut source)
    "elif2": (  #1477 (line in Coconut source)
        """
cabal-version:       2.2
name:                elif
version:             0
synopsis:            The elif demo
build-type:          Simple

source-repository head
  Type:     git
  Location: https://github.com/hvr/-.git

library
  default-language: Haskell2010
  exposed-modules:  ElseIf

  if os(linux)
    build-depends: unix
  elif os(windows)
    build-depends: Win32
  else
    buildable: False
""",  #1499 (line in Coconut source)
        """
cabal-version: 2.2
name:          elif
version:       0
synopsis:      The elif demo
build-type:    Simple

source-repository head
    type:     git
    location: https://github.com/hvr/-.git

library
    exposed-modules:  ElseIf
    default-language: Haskell2010

    if os(linux)
        build-depends: unix

    else
        if os(windows)
            build-depends: Win32

        else
            buildable: False
"""),  #1524 (line in Coconut source)
    "encoding-0.8": (  #1526 (line in Coconut source)
        """
Name:   encoding-wrong
Name:   encoding
Version:  0.8
cabal-version: >=1.12
-- double-dash files
extra-source-files:
  -- this is comment
  README.md "--"
  "--"

custom-setup
  setup-depends:
    base < 5,
    ghc-prim

Library
  -- version range round trip is better
  build-depends: base (> 4.4 || == 4.4)

  Exposed-Modules:
    Data.Encoding

  -- options with spaces
  GHC-Options:         -Wall -O2 -threaded -rtsopts "-with-rtsopts=-N1 -A64m"
""",  #1552 (line in Coconut source)
        """
encoding-0.8.cabal:1:1: The field "name" is specified more than once at positions 1:1, 2:1
encoding-0.8.cabal:4:22: Packages with 'cabal-version: 1.12' or later should specify a specific version of the Cabal spec of the form 'cabal-version: x.y'. Use 'cabal-version: 1.12'.
cabal-version:      1.12
name:               encoding
version:            0.8
extra-source-files:
    README.md
    "--"
    "--"

custom-setup
    setup-depends:
        base <5,
        ghc-prim

library
    exposed-modules: Data.Encoding
    ghc-options:     -Wall -O2 -threaded -rtsopts "-with-rtsopts=-N1 -A64m"
    build-depends:   base >4.4 || ==4.4
"""),  #1573 (line in Coconut source)
    "hidden-main-lib": (  #1575 (line in Coconut source)
        """
cabal-version:       3.0
name:                hidden-main-lib
version:             0
synopsis:            main lib have to be visible
build-type:          Simple

library
  default-language: Haskell2010
  exposed-modules:  ElseIf
  build-depends:    base
  visibility:       private
""",  #1588 (line in Coconut source)
        """
hidden-main-lib.cabal:11:3: Unknown field: "visibility"
cabal-version: 3.0
name:          hidden-main-lib
version:       0
synopsis:      main lib have to be visible
build-type:    Simple

library
    exposed-modules:  ElseIf
    default-language: Haskell2010
    build-depends:    base
"""),  #1601 (line in Coconut source)
    "indentation": (  #1603 (line in Coconut source)
        """
cabal-version: 3.0
name: indentation
version: 0
description:

  * foo

      * foo-bar

      * foo-baz

  .
  .
  .
  some dots

library
  default-language: Haskell2010
""",  #1623 (line in Coconut source)
        """
cabal-version: 3.0
name:          indentation
version:       0
description:
    * foo

        * foo-bar

        * foo-baz

    .
    .
    .
    some dots

library
    default-language: Haskell2010
"""),  #1642 (line in Coconut source)
    "indentation2": (  #1644 (line in Coconut source)
        """
cabal-version: 3.0
name: indentation
version: 0
description: foo
               indent2
                 indent4

library
  default-language: Haskell2010
""",  #1655 (line in Coconut source)
        """
cabal-version: 3.0
name:          indentation
version:       0
description:
    foo
      indent2
        indent4

library
    default-language: Haskell2010
"""),  #1667 (line in Coconut source)
    "indentation3": (  #1669 (line in Coconut source)
        """
cabal-version: 3.0
name: indentation
version: 0
description: indent0

    indent2
  indent0
    indent2

library
  default-language: Haskell2010
""",  #1682 (line in Coconut source)
        """
cabal-version: 3.0
name:          indentation
version:       0
description:
    indent0

      indent2
    indent0
      indent2

library
    default-language: Haskell2010
"""),  #1696 (line in Coconut source)
    "issue-5055": (  #1698 (line in Coconut source)
        """
name:                issue
version:             5055
synopsis:            no type in all branches
description:         no type in all branches.
license:             BSD3
category:            Test
build-type:          Simple
cabal-version:       >=2.0

executable flag-test-exe
  main-is: FirstMain.hs
  build-depends: base >= 4.8 && < 5
  default-language: Haskell2010

test-suite flag-cabal-test
  -- TODO: fix so `type` can be on the top level
  build-depends:       base >= 4.8 && < 5
  default-language:    Haskell2010

  main-is:             SecondMain.hs
  type:                exitcode-stdio-1.0

  if os(windows)
    main-is:             FirstMain.hs
    -- type:                exitcode-stdio-1.0
""",  #1725 (line in Coconut source)
        """
issue-5055.cabal:8:27: Packages with 'cabal-version: 1.12' or later should specify a specific version of the Cabal spec of the form 'cabal-version: x.y'. Use 'cabal-version: 2.0'.
cabal-version: 2.0
name:          issue
version:       5055
license:       BSD3
synopsis:      no type in all branches
description:   no type in all branches.
category:      Test
build-type:    Simple

executable flag-test-exe
    main-is:          FirstMain.hs
    default-language: Haskell2010
    build-depends:    base >=4.8 && <5

test-suite flag-cabal-test
    type:             exitcode-stdio-1.0
    main-is:          SecondMain.hs
    default-language: Haskell2010
    build-depends:    base >=4.8 && <5

    if os(windows)
"""),  #1749 (line in Coconut source)
    "issue-5846": (  #1751 (line in Coconut source)
        """
cabal-version: 3.0
name: issue
version: 5846

library
  default-language: Haskell2010
  build-depends: lib1:{a,b}
               , lib2:c

  build-depends: lib3:d>=1
  build-depends: lib4:{a,b}>=1
""",  #1764 (line in Coconut source)
        """
cabal-version: 3.0
name:          issue
version:       5846

library
    default-language: Haskell2010
    build-depends:
        lib1:{a,b},
        lib2:c,
        lib3:d >=1,
        lib4:{a,b} >=1
"""),  #1777 (line in Coconut source)
    "issue-6083-pkg-pkg": (  #1779 (line in Coconut source)
        """
cabal-version: 3.0
name: issue
version: 6083

library
  default-language: Haskell2010
  -- This should be parsed as the main lib
  build-depends: freetype
  build-depends: freetype:freetype
""",  #1790 (line in Coconut source)
        """
cabal-version: 3.0
name:          issue
version:       6083

library
    default-language: Haskell2010
    build-depends:
        freetype,
        freetype
"""),  #1801 (line in Coconut source)
    "issue-774": (  #1803 (line in Coconut source)
        """
name:        issue
version:     744
synopsis:    Package description parser interprets curly braces in the description field
description: Here is some C code:
             .
             > for(i = 0; i < 100; i++) {
             >   printf("%d\\n",i);
             > }
             .
             What does it look like?
build-type:    Simple
-- we test that check warns about this
cabal-version: >=1.12

library
  default-language: Haskell2010
  exposed-modules:  Issue

  -- Test for round-trip of ghc-options here too
  -- See https://github.com/haskell/cabal/issues/2661
  ghc-options: -Wall -threaded "-with-rtsopts=-N -s -M1G -c" -rtsopts
""",  #1826 (line in Coconut source)
        """
issue-774.cabal:13:22: Packages with 'cabal-version: 1.12' or later should specify a specific version of the Cabal spec of the form 'cabal-version: x.y'. Use 'cabal-version: 1.12'.
cabal-version: 1.12
name:          issue
version:       744
synopsis:
    Package description parser interprets curly braces in the description field

description:
    Here is some C code:
    .
    > for(i = 0; i < 100; i++) {
    >   printf("%d\\n",i);
    > }
    .
    What does it look like?

build-type:    Simple

library
    exposed-modules:  Issue
    default-language: Haskell2010
    ghc-options:      -Wall -threaded "-with-rtsopts=-N -s -M1G -c" -rtsopts
"""),  #1850 (line in Coconut source)
    "leading-comma-2": (  #1852 (line in Coconut source)
        """
cabal-version:       3.0
name:                leading-comma
version:             0
synopsis:            leading comma, trailing comma, or ordinary
build-type:          Simple

library
  default-language: Haskell2010

  -- empty field on purpose
  exposed-modules:

  exposed-modules:
    , LeadingComma
    , LeadingComma2

  exposed-modules:
    TrailingComma,
    TrailingComma,

  exposed-modules: Comma, InBetween

  exposed-modules: NoCommas NoCommas

  build-depends: base, containers

  build-depends:
    deepseq,
    transformers,

  build-depends:
    , filepath
    , directory
""",  #1887 (line in Coconut source)
        """
cabal-version: 3.0
name:          leading-comma
version:       0
synopsis:      leading comma, trailing comma, or ordinary
build-type:    Simple

library
    exposed-modules:
        LeadingComma
        LeadingComma2
        TrailingComma
        TrailingComma
        Comma
        InBetween
        NoCommas
        NoCommas

    default-language: Haskell2010
    build-depends:
        base,
        containers,
        deepseq,
        transformers,
        filepath,
        directory
"""),  #1914 (line in Coconut source)
    "leading-comma": (  #1916 (line in Coconut source)
        """
cabal-version:       2.2
name:                leading-comma
version:             0
synopsis:            leading comma, trailing comma, or ordinary
build-type:          Simple

library
  default-language: Haskell2010
  exposed-modules:  LeadingComma

  build-depends: base, containers

  build-depends:
    deepseq,
    transformers,

  build-depends:
    , filepath
    , directory
""",  #1937 (line in Coconut source)
        """
cabal-version: 2.2
name:          leading-comma
version:       0
synopsis:      leading comma, trailing comma, or ordinary
build-type:    Simple

library
    exposed-modules:  LeadingComma
    default-language: Haskell2010
    build-depends:
        base,
        containers,
        deepseq,
        transformers,
        filepath,
        directory
"""),  #1955 (line in Coconut source)
    "libpq1": (  #1957 (line in Coconut source)
        """
Name:                postgresql-libpq
Version:             0.9.4.2
Synopsis:            low-level binding to libpq

Description:         This is a binding to libpq: the C application
                     programmer's interface to PostgreSQL. libpq is a
                     set of library functions that allow client
                     programs to pass queries to the PostgreSQL
                     backend server and to receive the results of
                     these queries.

Homepage:            https://github.com/phadej/postgresql-libpq
License:             BSD3
License-file:        LICENSE
Author:              Grant Monroe, Leon P Smith, Joey Adams
Maintainer:          Oleg Grenrus <oleg.grenrus@iki.fi>
Copyright:           (c) 2010 Grant Monroe
                     (c) 2011 Leon P Smith
Category:            Database
Build-type:          Custom
Extra-source-files:  cbits/noticehandlers.h
Cabal-version:       >=1.8
Tested-with:
  GHC==7.0.4,
  GHC==7.2.2,
  GHC==7.4.2,
  GHC==7.6.3,
  GHC==7.8.4,
  GHC==7.10.3,
  GHC==8.0.2,
  GHC==8.2.2,
  GHC==8.4.3,
  GHC==8.6.1

extra-source-files:
  CHANGELOG.md

Custom-setup
  setup-depends:
    base >= 4.3 && <5, Cabal >= 1.10 && <2.5

-- If true,  use pkg-config,  otherwise use the pg_config based build
-- configuration
Flag use-pkg-config
  default: False
  manual:  True

Library
  hs-source-dirs:      src
  c-sources:           cbits/noticehandlers.c
  include-dirs:        cbits
  Exposed-modules:     Database.PostgreSQL.LibPQ
                       Database.PostgreSQL.LibPQ.Internal
  Build-depends:       base       >=4.3     && <4.13
                     , bytestring >=0.9.1.0 && <0.11

  if !os(windows)
    Build-depends:     unix  >=2.4.2.0 && <2.8

  if os(windows)
    Build-depends:     Win32 >=2.2.0.2 && <2.7

  GHC-Options:       -Wall

  if flag(use-pkg-config)
    Pkgconfig-depends:   libpq ==9.*
  else
    if os(windows)
      -- Due to https://sourceware.org/bugzilla/show_bug.cgi?id=22948,
      -- if we specify pq instead of libpq, then ld might link against
      -- libpq.dll directly, which can lead to segfaults. As a temporary hack,
      -- we force ld to link against the libpq.lib import library directly
      -- by specifying libpq here.
      Extra-Libraries:   libpq
    else
      Extra-Libraries:     pq
      if os(openbsd)
        Extra-Libraries:     crypto ssl

  -- Other-modules:
  Build-tools:       hsc2hs
""",  #2040 (line in Coconut source)
        """
cabal-version:      >=1.8
name:               postgresql-libpq
version:            0.9.4.2
license:            BSD3
license-file:       LICENSE
copyright:
    (c) 2010 Grant Monroe
    (c) 2011 Leon P Smith

maintainer:         Oleg Grenrus <oleg.grenrus@iki.fi>
author:             Grant Monroe, Leon P Smith, Joey Adams
tested-with:
    ghc ==7.0.4 ghc ==7.2.2 ghc ==7.4.2 ghc ==7.6.3 ghc ==7.8.4
    ghc ==7.10.3 ghc ==8.0.2 ghc ==8.2.2 ghc ==8.4.3 ghc ==8.6.1

homepage:           https://github.com/phadej/postgresql-libpq
synopsis:           low-level binding to libpq
description:
    This is a binding to libpq: the C application
    programmer's interface to PostgreSQL. libpq is a
    set of library functions that allow client
    programs to pass queries to the PostgreSQL
    backend server and to receive the results of
    these queries.

category:           Database
build-type:         Custom
extra-source-files:
    cbits/noticehandlers.h
    CHANGELOG.md

custom-setup
    setup-depends:
        base >=4.3 && <5,
        Cabal >=1.10 && <2.5

flag use-pkg-config
    default: False
    manual:  True

library
    exposed-modules:
        Database.PostgreSQL.LibPQ
        Database.PostgreSQL.LibPQ.Internal

    build-tools:     hsc2hs >=0
    c-sources:       cbits/noticehandlers.c
    hs-source-dirs:  src
    include-dirs:    cbits
    ghc-options:     -Wall
    build-depends:
        base >=4.3 && <4.13,
        bytestring >=0.9.1.0 && <0.11

    if !os(windows)
        build-depends: unix >=2.4.2.0 && <2.8

    if os(windows)
        build-depends: Win32 >=2.2.0.2 && <2.7

    if flag(use-pkg-config)
        pkgconfig-depends: libpq >=9 && <10

    else
        if os(windows)
            extra-libraries: libpq

        else
            extra-libraries: pq

            if os(openbsd)
                extra-libraries:
                    crypto
                    ssl
"""),  #2116 (line in Coconut source)
    "libpq2": (  #2118 (line in Coconut source)
        """
Cabal-version:       3.0
Name:                postgresql-libpq
Version:             0.9.4.2
Synopsis:            low-level binding to libpq

Description:         This is a binding to libpq: the C application
                     programmer's interface to PostgreSQL. libpq is a
                     set of library functions that allow client
                     programs to pass queries to the PostgreSQL
                     backend server and to receive the results of
                     these queries.

Homepage:            https://github.com/phadej/postgresql-libpq
License:             BSD-3-Clause
License-file:        LICENSE
Author:              Grant Monroe, Leon P Smith, Joey Adams
Maintainer:          Oleg Grenrus <oleg.grenrus@iki.fi>
Copyright:           (c) 2010 Grant Monroe
                     (c) 2011 Leon P Smith
Category:            Database
Build-type:          Custom
Extra-source-files:  cbits/noticehandlers.h
Tested-with:
  GHC==7.0.4,
  GHC==7.2.2,
  GHC==7.4.2,
  GHC==7.6.3,
  GHC==7.8.4,
  GHC==7.10.3,
  GHC==8.0.2,
  GHC==8.2.2,
  GHC==8.4.3,
  GHC==8.6.1

extra-source-files:
  CHANGELOG.md

Custom-setup
  setup-depends:
    base >= 4.3 && <5, Cabal >= 1.10 && <2.5

-- If true,  use pkg-config,  otherwise use the pg_config based build
-- configuration
Flag use-pkg-config
  default: False
  manual:  True

Library
  hs-source-dirs:      src
  c-sources:           cbits/noticehandlers.c
  include-dirs:        cbits
  Exposed-modules:     Database.PostgreSQL.LibPQ
                       Database.PostgreSQL.LibPQ.Internal
  Build-depends:       base       >=4.3     && <4.13
                     , bytestring >=0.9.1.0 && <0.11

  if !os(windows)
    Build-depends:     unix  >=2.4.2.0 && <2.8

  if os(windows)
    Build-depends:     Win32 >=2.2.0.2 && <2.7

  GHC-Options:       -Wall

  if flag(use-pkg-config)
    Pkgconfig-depends:   libpq >=9.3h
  else
    if os(windows)
      -- Due to https://sourceware.org/bugzilla/show_bug.cgi?id=22948,
      -- if we specify pq instead of libpq, then ld might link against
      -- libpq.dll directly, which can lead to segfaults. As a temporary hack,
      -- we force ld to link against the libpq.lib import library directly
      -- by specifying libpq here.
      Extra-Libraries:   libpq
    else
      Extra-Libraries:     pq
      if os(openbsd)
        Extra-Libraries:     crypto ssl

  -- Other-modules:
  build-tool-depends:       hsc2hs:hsc2hs
""",  #2201 (line in Coconut source)
        """
cabal-version:      3.0
name:               postgresql-libpq
version:            0.9.4.2
license:            BSD-3-Clause
license-file:       LICENSE
copyright:
    (c) 2010 Grant Monroe
    (c) 2011 Leon P Smith

maintainer:         Oleg Grenrus <oleg.grenrus@iki.fi>
author:             Grant Monroe, Leon P Smith, Joey Adams
tested-with:
    ghc ==7.0.4 ghc ==7.2.2 ghc ==7.4.2 ghc ==7.6.3 ghc ==7.8.4
    ghc ==7.10.3 ghc ==8.0.2 ghc ==8.2.2 ghc ==8.4.3 ghc ==8.6.1

homepage:           https://github.com/phadej/postgresql-libpq
synopsis:           low-level binding to libpq
description:
    This is a binding to libpq: the C application
    programmer's interface to PostgreSQL. libpq is a
    set of library functions that allow client
    programs to pass queries to the PostgreSQL
    backend server and to receive the results of
    these queries.

category:           Database
build-type:         Custom
extra-source-files:
    cbits/noticehandlers.h
    CHANGELOG.md

custom-setup
    setup-depends:
        base >=4.3 && <5,
        Cabal >=1.10 && <2.5

flag use-pkg-config
    default: False
    manual:  True

library
    exposed-modules:
        Database.PostgreSQL.LibPQ
        Database.PostgreSQL.LibPQ.Internal

    build-tool-depends: hsc2hs:hsc2hs
    c-sources:          cbits/noticehandlers.c
    hs-source-dirs:     src
    include-dirs:       cbits
    ghc-options:        -Wall
    build-depends:
        base >=4.3 && <4.13,
        bytestring >=0.9.1.0 && <0.11

    if !os(windows)
        build-depends: unix >=2.4.2.0 && <2.8

    if os(windows)
        build-depends: Win32 >=2.2.0.2 && <2.7

    if flag(use-pkg-config)
        pkgconfig-depends: libpq >=9.3h

    else
        if os(windows)
            extra-libraries: libpq

        else
            extra-libraries: pq

            if os(openbsd)
                extra-libraries:
                    crypto
                    ssl
"""),  #2277 (line in Coconut source)
    "mixin-2": (  #2279 (line in Coconut source)
        """
cabal-version: 3.0
name: mixin
version: 0

-- mixin field:
-- in 2.2 we got leading/trailing commas
-- in 3.0 we got lax space parsing
executable str-example
  main-is:             Main.hs
  build-depends:       base, str-string, str-bytestring
  mixins:              str-string     ( Str as Str.String     ),
                       str-bytestring ( Str as Str.ByteString ),
  hs-source-dirs:      str-example
""",  #2294 (line in Coconut source)
        """
cabal-version: 3.0
name:          mixin
version:       0

executable str-example
    main-is:        Main.hs
    hs-source-dirs: str-example
    build-depends:
        base,
        str-string,
        str-bytestring

    mixins:
        str-string (Str as Str.String),
        str-bytestring (Str as Str.ByteString)
"""),  #2311 (line in Coconut source)
    "mixin-3": (  #2313 (line in Coconut source)
        """
cabal-version: 3.0
name: mixin
version: 0

-- mixin field:
-- in 2.2 we got leading/trailing commas
-- in 3.0 we got lax space parsing
executable str-example
  main-is:             Main.hs
  build-depends:       base, str-string, str-bytestring
  mixins:              str     hiding ( Foo )
  hs-source-dirs:      str-example
""",  #2327 (line in Coconut source)
        """
cabal-version: 3.0
name:          mixin
version:       0

executable str-example
    main-is:        Main.hs
    hs-source-dirs: str-example
    build-depends:
        base,
        str-string,
        str-bytestring

    mixins:         str hiding (Foo)
"""),  #2342 (line in Coconut source)
    "multiple-libs-2": (  #2344 (line in Coconut source)
        """
cabal-version:       2.0
name:                multiple-libs
version:             0

synopsis:            visible flag only since 3.0
build-type:          Simple

library
  default-language: Haskell2010
  exposed-modules:  ElseIf
  build-depends:    base

library public
  default-language: Haskell2010
  exposed-modules:  ElseIf2
  build-depends:    base
  visibility:       public
""",  #2363 (line in Coconut source)
        """
multiple-libs-2.cabal:17:3: The field "visibility" is available only since the Cabal specification version 3.0. This field will be ignored.
cabal-version: 2.0
name:          multiple-libs
version:       0
synopsis:      visible flag only since 3.0
build-type:    Simple

library
    exposed-modules:  ElseIf
    default-language: Haskell2010
    build-depends:    base

library public
    exposed-modules:  ElseIf2
    default-language: Haskell2010
    build-depends:    base
"""),  #2381 (line in Coconut source)
    "noVersion": (  #2383 (line in Coconut source)
        """
name:                noVersion
version:             0
synopsis:            -none in build-depends
build-type:          Simple
cabal-version:       1.22

library
  default-language: Haskell2010
  exposed-modules:  ElseIf

  build-depends:     bad-package -none
""",  #2396 (line in Coconut source)
        """
cabal-version: 1.22
name:          noVersion
version:       0
synopsis:      -none in build-depends
build-type:    Simple

library
    exposed-modules:  ElseIf
    default-language: Haskell2010
    build-depends:    bad-package <0
"""),  #2408 (line in Coconut source)
    "spdx-1": (  #2410 (line in Coconut source)
        """
cabal-version:       2.0
name:                spdx
version:             0
synopsis:            testing positive parsing of spdx identifiers
build-type:          Simple
license:             BSD3

library
  default-language: Haskell2010
""",  #2421 (line in Coconut source)
        """
cabal-version: 2.0
name:          spdx
version:       0
license:       BSD3
synopsis:      testing positive parsing of spdx identifiers
build-type:    Simple

library
    default-language: Haskell2010
"""),  #2432 (line in Coconut source)
    "spdx-2": (  #2434 (line in Coconut source)
        """
cabal-version:       2.2
name:                spdx
version:             0
synopsis:            testing positive parsing of spdx identifiers
build-type:          Simple
license:             AGPL-1.0

library
  default-language: Haskell2010
""",  #2445 (line in Coconut source)
        """
cabal-version: 2.2
name:          spdx
version:       0
license:       AGPL-1.0
synopsis:      testing positive parsing of spdx identifiers
build-type:    Simple

library
    default-language: Haskell2010
"""),  #2456 (line in Coconut source)
    "spdx-3": (  #2458 (line in Coconut source)
        """
cabal-version:       2.4
name:                spdx
version:             0
synopsis:            testing positive parsing of spdx identifiers
build-type:          Simple
license:             AGPL-1.0-only

library
  default-language: Haskell2010
""",  #2469 (line in Coconut source)
        """
cabal-version: 2.4
name:          spdx
version:       0
license:       AGPL-1.0-only
synopsis:      testing positive parsing of spdx identifiers
build-type:    Simple

library
    default-language: Haskell2010
"""),  #2480 (line in Coconut source)
    "th-lift-instances": (  #2482 (line in Coconut source)
        """
name:          th-lift-instances
version:       0.1.4
x-revision: 1
license:       BSD3
cabal-version: >= 1.10
license-file:  LICENSE
author:        Benno Fünfstück
maintainer:    Benno Fünfstück <benno.fuenfstueck@gmail.com>
stability:     experimental
homepage:      http://github.com/bennofs/th-lift-instances/
bug-reports:   http://github.com/bennofs/th-lift-instances/issues
copyright:     Copyright (C) 2013-2014 Benno Fünfstück
synopsis:      Lift instances for template-haskell for common data types.
description:   Most data types in haskell platform do not have Lift instances. This package provides orphan instances
\t       for containers, text, bytestring and vector.
build-type:    Custom
category:      Template Haskell

extra-source-files:
  .ghci
  .gitignore
  .travis.yml
  .vim.custom
  README.md

source-repository head
  type: git
  location: https://github.com/bennofs/th-lift-instances.git

library
  hs-source-dirs: src
  default-language: Haskell2010
  ghc-options: -Wall -fwarn-tabs
  build-depends:
      base >= 4.4 && < 5
    , template-haskell < 2.10
    , th-lift
    , containers >= 0.4 && < 0.6
    , vector >= 0.9 && < 0.11
    , text >= 0.11 && < 1.3
    , bytestring >= 0.9 && < 0.11
  exposed-modules:
    Instances.TH.Lift
  other-extensions: TemplateHaskell

test-suite tests
  type:    exitcode-stdio-1.0
  main-is: Main.hs
  other-modules:
    Data
  default-language: Haskell2010
  build-depends:
      base
    , template-haskell <2.10
    , containers >= 0.4 && < 0.6
    , vector >= 0.9 && < 0.11
    , text >= 0.11 && < 1.2
    , bytestring >= 0.9 && < 0.11
    , th-lift-instances
    , QuickCheck >= 2.6 && < 2.8
  hs-source-dirs: tests
  other-extensions: TemplateHaskell

test-suite doctests
  type:    exitcode-stdio-1.0
  main-is: doctests.hs
  default-language: Haskell2010
  build-depends:
      base
    , directory >= 1.0
    , doctest >= 0.9.1
    , filepath
  ghc-options: -Wall -threaded
  if impl(ghc<7.6.1)
    ghc-options: -Werror
  hs-source-dirs: tests
""",  #2560 (line in Coconut source)
        """
th-lift-instances.cabal:15:1: Tabs used as indentation at 15:1
cabal-version:      >=1.10
name:               th-lift-instances
version:            0.1.4
license:            BSD3
license-file:       LICENSE
copyright:          Copyright (C) 2013-2014 Benno Fünfstück
maintainer:         Benno Fünfstück <benno.fuenfstueck@gmail.com>
author:             Benno Fünfstück
stability:          experimental
homepage:           http://github.com/bennofs/th-lift-instances/
bug-reports:        http://github.com/bennofs/th-lift-instances/issues
synopsis:           Lift instances for template-haskell for common data types.
description:
    Most data types in haskell platform do not have Lift instances. This package provides orphan instances
    for containers, text, bytestring and vector.

category:           Template Haskell
x-revision:         1
build-type:         Custom
extra-source-files:
    .ghci
    .gitignore
    .travis.yml
    .vim.custom
    README.md

source-repository head
    type:     git
    location: https://github.com/bennofs/th-lift-instances.git

library
    exposed-modules:  Instances.TH.Lift
    hs-source-dirs:   src
    default-language: Haskell2010
    other-extensions: TemplateHaskell
    ghc-options:      -Wall -fwarn-tabs
    build-depends:
        base >=4.4 && <5,
        template-haskell <2.10,
        th-lift,
        containers >=0.4 && <0.6,
        vector >=0.9 && <0.11,
        text >=0.11 && <1.3,
        bytestring >=0.9 && <0.11

test-suite tests
    type:             exitcode-stdio-1.0
    main-is:          Main.hs
    hs-source-dirs:   tests
    other-modules:    Data
    default-language: Haskell2010
    other-extensions: TemplateHaskell
    build-depends:
        base,
        template-haskell <2.10,
        containers >=0.4 && <0.6,
        vector >=0.9 && <0.11,
        text >=0.11 && <1.2,
        bytestring >=0.9 && <0.11,
        th-lift-instances,
        QuickCheck >=2.6 && <2.8

test-suite doctests
    type:             exitcode-stdio-1.0
    main-is:          doctests.hs
    hs-source-dirs:   tests
    default-language: Haskell2010
    ghc-options:      -Wall -threaded
    build-depends:
        base,
        directory >=1.0,
        doctest >=0.9.1,
        filepath

    if impl(ghc <7.6.1)
        ghc-options: -Werror
"""),  #2639 (line in Coconut source)
    "version-sets": (  #2641 (line in Coconut source)
        """
cabal-version:       3.0
name:                version-sets
version:             0
synopsis:            version set notation
tested-with: GHC == { 8.6.3, 8.4.4, 8.2.2, 8.0.2, 7.10.3, 7.8.4, 7.6.3, 7.4.2 }

library
  default-language: Haskell2010
  build-depends: network ^>= {0}
  build-depends: base == {1}, base == { 1 }, base == {1,2}, base == {1.2}, base == {1.2,3.4}
  build-depends: ghc == {
    8.6.3
    ,
    8.4.4    ,8.2.2     ,
    8.0.2,7.10.3
    , 7.8.4, 7.6.3, 7.4.2
    }
  build-depends: Cabal ^>= { 2.4.1.1, 2.2.0.0 }
""",  #2661 (line in Coconut source)
        """
cabal-version: 3.0
name:          version-sets
version:       0
tested-with:
    ghc ==8.6.3 || ==8.4.4 || ==8.2.2 || ==8.0.2 || ==7.10.3 || ==7.8.4 || ==7.6.3 || ==7.4.2

synopsis:      version set notation

library
    default-language: Haskell2010
    build-depends:
        network ^>=0,
        base ==1,
        base ==1,
        base ==1 || ==2,
        base ==1.2,
        base ==1.2 || ==3.4,
        ghc ==8.6.3 || ==8.4.4 || ==8.2.2 || ==8.0.2 || ==7.10.3 || ==7.8.4 || ==7.6.3 || ==7.4.2,
        Cabal ^>=2.4.1.1 || ^>=2.2.0.0
"""),  #2682 (line in Coconut source)
    "wl-pprint-indef": (  #2684 (line in Coconut source)
        """
Name:                wl-pprint-indef
Version:             1.2
Cabal-Version:       >=1.6
Synopsis:            The Wadler/Leijen Pretty Printer
Category:            Text
Description:
 This is a pretty printing library based on Wadler's paper "A Prettier
 Printer".  See the haddocks for full info.  This version allows the
 library user to declare overlapping instances of the 'Pretty' class.
License:             BSD3
License-file:        LICENSE
Author:              Daan Leijen
Maintainer:          Noam Lewis <jones.noamle@gmail.com>
Build-Type:          Simple

Executable           wl-pprint-string-example
  Main-is:           Main.hs
  Hs-Source-Dirs:    example-string
  Other-Modules:     StringImpl
  Build-Depends:     base < 5,
                     str-string >= 0.1.0.0,
                     wl-pprint-indef
  Mixins:            wl-pprint-indef requires (Text.PrettyPrint.Leijen.Str as StringImpl)

Library
  Exposed-Modules:   Text.PrettyPrint.Leijen
  Signatures:        Text.PrettyPrint.Leijen.Str
  Mixins:            str-sig requires (Str as Text.PrettyPrint.Leijen.Str)
  Build-Depends:     base < 5,
                     str-sig >= 0.1.0.0

source-repository head
  type: git
  location: git@github.com:danidiaz/wl-pprint-indef.git
""",  #2720 (line in Coconut source)
        """
wl-pprint-indef.cabal:23:3: The field "mixins" is available only since the Cabal specification version 2.0. This field will be ignored.
wl-pprint-indef.cabal:27:3: The field "signatures" is available only since the Cabal specification version 2.0. This field will be ignored.
wl-pprint-indef.cabal:28:3: The field "mixins" is available only since the Cabal specification version 2.0. This field will be ignored.
cabal-version: >=1.6
name:          wl-pprint-indef
version:       1.2
license:       BSD3
license-file:  LICENSE
maintainer:    Noam Lewis <jones.noamle@gmail.com>
author:        Daan Leijen
synopsis:      The Wadler/Leijen Pretty Printer
description:
    This is a pretty printing library based on Wadler's paper "A Prettier
    Printer".  See the haddocks for full info.  This version allows the
    library user to declare overlapping instances of the 'Pretty' class.

category:      Text
build-type:    Simple

source-repository head
    type:     git
    location: git@github.com:danidiaz/wl-pprint-indef.git

library
    exposed-modules: Text.PrettyPrint.Leijen
    build-depends:
        base <5,
        str-sig >=0.1.0.0

executable wl-pprint-string-example
    main-is:        Main.hs
    hs-source-dirs: example-string
    other-modules:  StringImpl
    build-depends:
        base <5,
        str-string >=0.1.0.0,
        wl-pprint-indef
""")}  #2759 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #974 (line in Coconut source)

#: ones that give a single warning, and its type
WARNED: T.Dict[str, bytes] = {  #2764 (line in Coconut source)
    "PWTLexBOM": b'\xef\xbb\xbfname: bom\nversion: 1\ncabal-version: >= 1.6\n\nlibrary\n    build-depends: base >= 4.9 && <4.10\n    hs-source-dirs: .\n',  #2765 (line in Coconut source)
    "PWTLexNBSP": b'name: nbsp\nversion: 1\ncabal-version: >= 1.6\n\nlibrary\n\xc2\xa0   build-depends: base >= 4.9 && <4.10\n    hs-source-dirs: .\n',  #2766 (line in Coconut source)
    "PWTLexTab": b'name: tab\nversion: 1\ncabal-version: >= 1.6\n\nlibrary \t\t\n\tbuild-depends: \t\t{ \t base >= 4.9 \t&& <4.10 } \n\ths-source-dirs:\t\t.\n\ntest-suite \t tests \t \t { \t\n\ttype: exitcode-stdio-1.0\n\tmain-is: Main.hs\n}\n',  #2767 (line in Coconut source)
    "PWTUTF": b'name: utf8\nauthor: Oleg Gr\xf6nroos\nversion: 1\ncabal-version: >= 1.6\n\nlibrary\n    build-depends: base >= 4.9 && <4.10\n    hs-source-dirs: .\n',  #2768 (line in Coconut source)
    "PWTBoolCase": b'name: bool\nversion: 1\ncabal-version: >= 1.6\n\nflag foo\n  manual: true\n\nlibrary\n    build-depends: base >= 4.9 && <4.10\n    if flag(foo)\n      build-depends: containers\n    hs-source-dirs: .\n',  #2769 (line in Coconut source)
    "PWTVersionTag": b'name: versiontag\nversion: 1\ncabal-version: >= 1.6\n\nlibrary\n    build-depends: base >= 4.9 && <4.10-rc1\n    hs-source-dirs: .\n',  #2770 (line in Coconut source)
    "PWTNewSyntax": b'name: newsyntax\nversion: 1\n\nlibrary\n    build-depends: base >= 4.9 && <4.10\n    hs-source-dirs: .\n',  #2771 (line in Coconut source)
    "PWTOldSyntax": b'name: oldsyntax\nversion: 1\ncabal-version: >= 1.6\n\nbuild-depends: base >= 4.9 && <4.10\nhs-source-dirs: .\n',  #2772 (line in Coconut source)
    "PWTDeprecatedField": b'name: deprecatedfield\nversion: 1\ncabal-version: >= 1.6\n\nlibrary\n    build-depends: base >= 4.9 && <4.10\n    hs-source-dir: .\n',  #2773 (line in Coconut source)
    "PWTInvalidSubsection": b'name: subsection\nversion: 1\ncabal-version: >= 1.6\n\nlibrary\n    build-depends: base >= 4.9 && <4.10\n    hs-source-dirs: .\n    iff os(windows)\n        build-depends: containers\n',  #2774 (line in Coconut source)
    "PWTUnknownField": b'name: unknownfield\nversion: 1\ncabal-version: >= 1.6\n\nlibrary\n    build-depends: base >= 4.9 && <4.10\n    hs-source-dirs: .\n    xfield: x\n',  #2775 (line in Coconut source)
    "PWTUnknownSection": b'name: unknownsection\nversion: 1\ncabal-version: >= 1.6\n\nlibrary\n    build-depends: base >= 4.9 && <4.10\n    hs-source-dirs: .\n\nz\n    z-field: z\n',  #2776 (line in Coconut source)
    "PWTTrailingFields": b'name: trailingfield\nversion: 1\ncabal-version: >= 1.6\n\nlibrary\n    build-depends: base >= 4.9 && <4.10\n    hs-source-dirs: .\n\ndescription: No fields after sections\n',  #2777 (line in Coconut source)
    "PWTDoubleDash": b'name: bool\nversion: 1\ncabal-version: >= 1.6\nextra-source-files:\n  README.md -- we include it\n\nlibrary\n    build-depends: base >= 4.9 && <4.10\n    hs-source-dirs: .\n',  #2778 (line in Coconut source)
    "PWTMultipleSingularField": b'name: multiplesingular\nname: multiplesingular2\nversion: 1\ncabal-version: >= 1.6\n\nlibrary\n    build-depends: base >= 4.9 && <4.10\n    hs-source-dirs: .\n'}  #2779 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #2764 (line in Coconut source)
