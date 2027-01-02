#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc8bc7ea0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/haskell_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haskell from the tests of the haskell-src-exts package (by Niklas Broberg and
contributors, under a BSD-style license), for test_haskell_exts: the files, and
hashes of what Haskell's parser and pretty printer make of them.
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


FILES: T.Dict[str, str] = {  #10 (line in Coconut source)
    "AmbiguousFixities.hs": r'''f = (+ 1) . head &&& tail
''',  #12 (line in Coconut source)
    "ArityMismatch.hs": r'''module ArityMismatch where

foo a b = 1
foo a = 2

bar = 1
baz = 2
''',  #20 (line in Coconut source)
    "ArrowBrackets.hs": r'''{-# LANGUAGE Arrows #-}
module ArrowBrackets where

foo = proc (x, y) -> (| f (g -< x) |) y

bar = proc (x, y) -> do
  z <- (| f (g -< x) |) y
  (| f (h -< z) |) y
''',  #29 (line in Coconut source)
    "ArrowLayout.hs": r'''{-# LANGUAGE Arrows #-}
module ArrowLayout where

exp = proc () -> do
  rec let e = 1 + i
      i <- integral -< e
  returnA -< e
''',  #37 (line in Coconut source)
    "AtOperator.hs": r'''{-# LANGUAGE TypeApplications #-}
{-# LANGUAGE TypeOperators #-}

data a :+: b = Proxy

foo = id @(Int :+: Int)

_ @> m = m
''',  #46 (line in Coconut source)
    "AtSign.hs": r'''{-# LANGUAGE TypeFamilies #-}
{-# LANGUAGE TypeOperators #-}
{-# LANGUAGE TypeApplications #-}
{- |
Accelerate interface to the native CUDA implementation
of the Fourier Transform provided by the CUFFT library.
-}
module Data.Array.Accelerate.CUFFT.Private where


transform hndl@(Handle fallback mode width _) =
   wrap mode (A.constant width) $
   A.foreignAcc
      (AF.CUDAForeignAcc "transformForeign" $ transformForeign hndl)
      (unwrap mode (A.constant width) fallback)


''',  #64 (line in Coconut source)
    "BadStringLineBreak.hs": r'''module BadStringLineBreak where

main = print $ "hello" ++ "world
-- any random junk that goes here gets added onto the character count
-- and the quote ends it with some garbage "
''',  #70 (line in Coconut source)
    "BangPatterns.hs": r'''{-# LANGUAGE BangPatterns #-}
module BangPatterns where

firstnonspace :: Ptr Word8 -> Int -> Int -> IO Int
firstnonspace !ptr !n !m
    | n >= m    = return n
    | otherwise = do w <- peekElemOff ptr n
                     if isSpaceWord8 w then firstnonspace ptr (n+1) m else return n
''',  #79 (line in Coconut source)
    "BangViewPat.hs": r'''{-# LANGUAGE BangPatterns, ViewPatterns #-}
someFun (id -> !arg) = undefined
''',  #82 (line in Coconut source)
    "BinaryLiteralsBad.hs": r'''-- Missing binary literals extension. Should fail.
f :: Int -> ()
f 0b0 = ()
f _   = ()
''',  #87 (line in Coconut source)
    "BinaryLiteralsGood.hs": r'''{-# LANGUAGE BinaryLiterals #-}
{-# LANGUAGE MagicHash #-}

import GHC.Types

main = do
    print [ I# 0b0#, I# -0b0#, I# 0b1#, I# -0b1#
          , I# 0b00000000000000000000000000000000000000000000000000000000000000000000000000001#
          , I# -0b00000000000000000000000000000000000000000000000000000000000000000000000000001#
          , I# -0b11001001#, I# -0b11001001#
          , I# -0b11111111#, I# -0b11111111#
          ]
    print [ W# 0b0##, W# 0b1##, W# 0b11001001##, W# 0b11##, W# 0b11111111##
          , W# 0b00000000000000000000000000000000000000000000000000000000000000000000000000001##
          ]

    print [ 0b0, 0b1, 0b10, 0b11, 0b100, 0b101, 0b110, 0b111 :: Integer
          , -0b0, -0b1, -0b10, -0b11, -0b100, -0b101, -0b110, -0b111
          , 0b11111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
          , -0b11111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
          ]

    print [ I8# -0B10000000#, I8# 0B1111111# ]
''',  #111 (line in Coconut source)
    "BlockArguments.hs": r'''{-# LANGUAGE BlockArguments #-}
module BlockArguments where

foo = when (x > 0) do
  print x
  exitFailure

bar = withForeignPtr fptr \ptr -> c_memcpy buf ptr size

baz arg1 arg2 arg3 arg4 = initialValue
  &   someFunction arg1 arg2
  >>= traverse \(x, y) -> do
        a <- f x
        b <- g y
        h a b
  >>= anotherFunction arg3 arg4
''',  #128 (line in Coconut source)
    "BracketInstanceHead.hs": r'''instance (Bounded a => Bounded [a]) where
''',  #130 (line in Coconut source)
    "Bug.hs": r'''import Test.QuickCheck
-- prop_susShortest = 2 > 1 ==> 1 /= 2
''',  #133 (line in Coconut source)
    "Bundles.hs": r'''{-# LANGUAGE PatternSynonyms #-}
module Bundles(Foo(..), Baz(..,Q), Qux(F,..), Tux(Q,..,F)) where

main = main
''',  #138 (line in Coconut source)
    "CApiFFI.hs": r'''{-# LANGUAGE CApiFFI #-}
foo = capi

''',  #142 (line in Coconut source)
    "CStyleLinePragmas.hs": r'''#line 1 "Main.hs"
#line 2 "Main.hs"
''',  #145 (line in Coconut source)
    "ClassContext.hs": r'''f :: Ord (i Int) => i Int -> i Int
f = undefined
''',  #148 (line in Coconut source)
    "ClassDeclSrcSpan.hs": r'''
class C1 a where
    toString :: a -> String

t1 :: String
t1 = "Hello"
''',  #155 (line in Coconut source)
    "ClassInstType.hs": r'''module ClassInstType where

class Dir d where
  localDir :: d -> IO FilePath

instance Dir Directory where
  localDir (Local f) = return f

  localDir (Darcs {url=url,darcsVersion=Patch patch,subDirectory=subDir}) = do
    tmp <- createTempDir 0 "haskelld"
    darcsOut <- runDarcsCommand tmp "get" ["--lazy","--to-match","hash "++ patch,url,"fs"]
    print darcsOut
    let (ExitSuccess,"",out) = darcsOut
    print out
    return $ tmp </> "fs" </> subDir

type URL = String
''',  #173 (line in Coconut source)
    "ClosedTypeFamily.hs": r'''{-# LANGUAGE TypeFamilies, DataKinds #-}

module ClosedTypeFamily where

type family Eq x y where
  Eq x x = True
  Eq x y = False

''',  #182 (line in Coconut source)
    "Completesig03A.hs": r'''module Completesig03A where

data A = A | B

{-# COMPLETE A #-}

''',  #189 (line in Coconut source)
    "ConstraintKinds.hs": r'''{-# LANGUAGE TypeFamilies #-}
{-# LANGUAGE ConstraintKinds #-}
{-# LANGUAGE MultiParamTypeClasses #-}
class Foo a where

data Bar a
type Bazable a b = (Bar a ~ Maybe b)

baz :: Bazable a b => a -> a
baz = id
''',  #200 (line in Coconut source)
    "ConstraintKinds2.hs": r'''{-# LANGUAGE ConstraintKinds #-}
{-# LANGUAGE GADTs #-}
{-# LANGUAGE RankNTypes #-}

data Dict p where
    Dict :: p => Dict p
''',  #207 (line in Coconut source)
    "ConstraintKinds3.hs": r'''{-# LANGUAGE ConstraintKinds #-}
{-# LANGUAGE MultiParamTypeClasses #-}

class Foo c a where

  bar :: (c a) => a -> a

''',  #215 (line in Coconut source)
    "ConstructorAndClassOperators.hs": r'''{-# LANGUAGE TypeOperators, MultiParamTypeClasses #-}

ins :: (:=>) b h => b :- h

data (:><:) a b = (:><:) a b
''',  #221 (line in Coconut source)
    "ContextOrdering.hs": r'''{-# LANGUAGE ConstraintKinds #-}
module ContextOrdering where

foo :: (x m a) => Int
foo = 5
''',  #227 (line in Coconut source)
    "CxtWhitespace.hs": r'''-- is not ok
instance ( Eq h) => Eq h

-- is ok
instance ( Eq h, Eq h) => Eq h

''',  #234 (line in Coconut source)
    "DataHeadParen.hs": r'''{-# LANGUAGE TypeOperators #-}
module DataHeadParen where

data (a1 :< a2)  = Foo
''',  #239 (line in Coconut source)
    "DataKinds.hs": r'''{-# LANGUAGE KindSignatures #-}
{-# LANGUAGE DataKinds #-}
{-# LANGUAGE PolyKinds #-}

class C1 (a :: Bool {- 1 -}) where
    c :: proxy a -> Int

class C2 (a :: [ * ])

data Baz = Baz
data Foo = Foo

class C3 (a :: [(Baz, Foo)])

class C4 (a :: ( * ))


class C5 (a :: App foo baz)

class C6 (a :: (parens))

data X (a :: [*])

x1 = undefined :: X '[Int]
x2 = undefined :: X '[Int, Double]

data Y (a :: (*, Bool))

y1 = undefined :: Y '(Double, True)
y2 = undefined :: Y '(Double, 'False {-comment-})


z1 = undefined :: X [ a -> b, X '[] ]
z2 = undefined :: Y (a -> b, True)
''',  #274 (line in Coconut source)
    "DataKinds2.hs": r'''{-# LANGUAGE DataKinds #-}

data Foo a = Foo

type FooB = Foo "a"

type FooC = Foo 1

instance Show (Foo "bar") where
''',  #284 (line in Coconut source)
    "DefaultSignatures.hs": r'''{-# LANGUAGE DefaultSignatures #-}
class C a where
    f :: a -> a -> Bool
    default f :: (Eq a) => a -> a -> Bool
    f x y = x == y
''',  #290 (line in Coconut source)
    "DeriveGeneric.hs": r'''{-# LANGUAGE DeriveGeneric #-}

data UserTree a = Node a (UserTree a) (UserTree a) | Leaf
  deriving Generic
''',  #295 (line in Coconut source)
    "DerivingParen.hs": r'''data X = X deriving Show
data X = X deriving (Show)
''',  #298 (line in Coconut source)
    "DerivingStrategies.hs": r'''{-# LANGUAGE DeriveAnyClass #-}
{-# LANGUAGE DerivingStrategies #-}
{-# LANGUAGE GeneralizedNewtypeDeriving #-}
{-# LANGUAGE StandaloneDeriving #-}
module DerivingStrategies where

class C a
class D a

newtype Foo a = MkFoo a
  deriving ()
  deriving stock (Eq, Ord)
  deriving newtype Show
  deriving anyclass C

deriving stock instance Read a => Read (Foo a)
deriving newtype instance Num a => Num (Foo a)
deriving anyclass instance D (Foo a)
''',  #317 (line in Coconut source)
    "DerivingVia.hs": ''.join([  #318 (line in Coconut source)
        '{-# LANGUAGE DerivingStrategies #-}\n',  #319 (line in Coconut source)
        '{-# LANGUAGE DerivingVia #-}\n',  #320 (line in Coconut source)
        '{-# LANGUAGE GeneralizedNewtypeDeriving #-}\n',  #321 (line in Coconut source)
        '{-# LANGUAGE KindSignatures #-}\n',  #322 (line in Coconut source)
        '{-# LANGUAGE RankNTypes #-}\n',  #323 (line in Coconut source)
        '{-# LANGUAGE StandaloneDeriving #-}\n',  #324 (line in Coconut source)
        '{-# LANGUAGE InstanceSigs #-}\n',  #325 (line in Coconut source)
        '{-# LANGUAGE TypeInType #-}\n',  #326 (line in Coconut source)
        '{-# LANGUAGE GADTs #-}\n',  #327 (line in Coconut source)
        '{-# LANGUAGE TypeApplications #-}\n',  #328 (line in Coconut source)
        '{-# LANGUAGE ConstraintKinds #-}\n',  #329 (line in Coconut source)
        '{-# LANGUAGE MultiParamTypeClasses #-}\n',  #330 (line in Coconut source)
        '{-# LANGUAGE MultiWayIf #-}\n',  #331 (line in Coconut source)
        '{-# LANGUAGE TypeOperators #-}\n',  #332 (line in Coconut source)
        '{-# LANGUAGE ScopedTypeVariables #-}\n',  #333 (line in Coconut source)
        '{-# LANGUAGE FlexibleInstances #-}\n',  #334 (line in Coconut source)
        '{-# LANGUAGE TypeFamilies #-}\n',  #335 (line in Coconut source)
        '{-# LANGUAGE FlexibleContexts #-}\n',  #336 (line in Coconut source)
        '{-# LANGUAGE UndecidableInstances #-}\n',  #337 (line in Coconut source)
        'module DerivingVia where\n',  #338 (line in Coconut source)
        '\n',  #339 (line in Coconut source)
        'import Data.Void\n',  #340 (line in Coconut source)
        'import Data.Complex\n',  #341 (line in Coconut source)
        'import Data.Functor.Const\n',  #342 (line in Coconut source)
        'import Data.Functor.Identity\n',  #343 (line in Coconut source)
        'import Data.Ratio\n',  #344 (line in Coconut source)
        'import Control.Monad.Reader\n',  #345 (line in Coconut source)
        'import Control.Monad.State\n',  #346 (line in Coconut source)
        'import Control.Monad.Writer\n',  #347 (line in Coconut source)
        'import Control.Applicative hiding (WrappedMonad(..))\n',  #348 (line in Coconut source)
        '\n',  #349 (line in Coconut source)
        'import Data.Bifunctor\n',  #350 (line in Coconut source)
        'import Data.Monoid\n',  #351 (line in Coconut source)
        'import Data.Kind\n',  #352 (line in Coconut source)
        '\n',  #353 (line in Coconut source)
        'type f ~> g = forall xx. f xx -> g xx\n',  #354 (line in Coconut source)
        '\n',  #355 (line in Coconut source)
        '-----\n',  #356 (line in Coconut source)
        '-- Simple example\n',  #357 (line in Coconut source)
        '-----\n',  #358 (line in Coconut source)
        '\n',  #359 (line in Coconut source)
        'data Foo a = MkFoo a a\n',  #360 (line in Coconut source)
        '  deriving Show\n',  #361 (line in Coconut source)
        '       via (Identity (Foo a))\n',  #362 (line in Coconut source)
        '\n',  #363 (line in Coconut source)
        '-----\n',  #364 (line in Coconut source)
        '-- Eta reduction at work\n',  #365 (line in Coconut source)
        '-----\n',  #366 (line in Coconut source)
        '\n',  #367 (line in Coconut source)
        'newtype Flip p a b = Flip { runFlip :: p b a }\n',  #368 (line in Coconut source)
        '\n',  #369 (line in Coconut source)
        'instance Bifunctor p => Bifunctor (Flip p) where\n',  #370 (line in Coconut source)
        '  bimap f g = Flip . bimap g f . runFlip\n',  #371 (line in Coconut source)
        '\n',  #372 (line in Coconut source)
        'instance Bifunctor p => Functor (Flip p a) where\n',  #373 (line in Coconut source)
        '  fmap f = Flip . first f . runFlip\n',  #374 (line in Coconut source)
        '\n',  #375 (line in Coconut source)
        'newtype Bar a = MkBar (Either a Int)\n',  #376 (line in Coconut source)
        '  deriving Functor\n',  #377 (line in Coconut source)
        '       via (Flip Either Int)\n',  #378 (line in Coconut source)
        '\n',  #379 (line in Coconut source)
        '-----\n',  #380 (line in Coconut source)
        '-- Monad transformers\n',  #381 (line in Coconut source)
        '-----\n',  #382 (line in Coconut source)
        '\n',  #383 (line in Coconut source)
        'type MTrans = (Type -> Type) -> (Type -> Type)\n',  #384 (line in Coconut source)
        '\n',  #385 (line in Coconut source)
        "-- From `constraints'\n",  #386 (line in Coconut source)
        'data Dict c where\n',  #387 (line in Coconut source)
        '  Dict :: c => Dict c\n',  #388 (line in Coconut source)
        '\n',  #389 (line in Coconut source)
        'newtype a :- b = Sub (a => Dict b)\n',  #390 (line in Coconut source)
        '\n',  #391 (line in Coconut source)
        'infixl 1 \\\\\n',  #392 (line in Coconut source)
        '(\\\\) :: a => (b => r) -> (a :- b) -> r\n',  #393 (line in Coconut source)
        'r \\\\ Sub Dict = r\n',  #394 (line in Coconut source)
        '\n',  #395 (line in Coconut source)
        "-- With `-XQuantifiedConstraints' this just becomes\n",  #396 (line in Coconut source)
        '--\n',  #397 (line in Coconut source)
        '--    type Lifting cls  trans = forall mm. cls mm => cls (trans mm)\n',  #398 (line in Coconut source)
        '--\n',  #399 (line in Coconut source)
        '--    type LiftingMonad trans = Lifting Monad trans\n',  #400 (line in Coconut source)
        '--\n',  #401 (line in Coconut source)
        'class LiftingMonad (trans :: MTrans) where\n',  #402 (line in Coconut source)
        '  proof :: Monad m :- Monad (trans m)\n',  #403 (line in Coconut source)
        '\n',  #404 (line in Coconut source)
        'instance LiftingMonad (StateT s :: MTrans) where\n',  #405 (line in Coconut source)
        '  proof :: Monad m :- Monad (StateT s m)\n',  #406 (line in Coconut source)
        '  proof = Sub Dict\n',  #407 (line in Coconut source)
        '\n',  #408 (line in Coconut source)
        'instance Monoid w => LiftingMonad (WriterT w :: MTrans) where\n',  #409 (line in Coconut source)
        '  proof :: Monad m :- Monad (WriterT w m)\n',  #410 (line in Coconut source)
        '  proof = Sub Dict\n',  #411 (line in Coconut source)
        '\n',  #412 (line in Coconut source)
        "instance (LiftingMonad trans, LiftingMonad trans') => LiftingMonad (ComposeT trans trans' :: MTrans) where\n",  #413 (line in Coconut source)
        "  proof :: forall m. Monad m :- Monad (ComposeT trans trans' m)\n",  #414 (line in Coconut source)
        "  proof = Sub (Dict \\\\ proof @trans @(trans' m) \\\\ proof @trans' @m)\n",  #415 (line in Coconut source)
        '\n',  #416 (line in Coconut source)
        'newtype Stack :: MTrans where\n',  #417 (line in Coconut source)
        '  Stack :: ReaderT Int (StateT Bool (WriterT String m)) a -> Stack m a\n',  #418 (line in Coconut source)
        '  deriving newtype\n',  #419 (line in Coconut source)
        '    ( Functor\n',  #420 (line in Coconut source)
        '    , Applicative\n',  #421 (line in Coconut source)
        '    , Monad\n',  #422 (line in Coconut source)
        '    , MonadReader Int\n',  #423 (line in Coconut source)
        '    , MonadState Bool\n',  #424 (line in Coconut source)
        '    , MonadWriter String\n',  #425 (line in Coconut source)
        '    )\n',  #426 (line in Coconut source)
        '  deriving (MonadTrans, MFunctor)\n',  #427 (line in Coconut source)
        '       via (ReaderT Int `ComposeT` StateT Bool `ComposeT` WriterT String)\n',  #428 (line in Coconut source)
        '\n',  #429 (line in Coconut source)
        'class MFunctor (trans :: MTrans) where\n',  #430 (line in Coconut source)
        "  hoist :: Monad m => (m ~> m') -> (trans m ~> trans m')\n",  #431 (line in Coconut source)
        '\n',  #432 (line in Coconut source)
        'instance MFunctor (ReaderT r :: MTrans) where\n',  #433 (line in Coconut source)
        "  hoist :: Monad m => (m ~> m') -> (ReaderT r m ~> ReaderT r m')\n",  #434 (line in Coconut source)
        '  hoist nat = ReaderT . fmap nat . runReaderT\n',  #435 (line in Coconut source)
        '\n',  #436 (line in Coconut source)
        'instance MFunctor (StateT s :: MTrans) where\n',  #437 (line in Coconut source)
        "  hoist :: Monad m => (m ~> m') -> (StateT s m ~> StateT s m')\n",  #438 (line in Coconut source)
        '  hoist nat = StateT . fmap nat . runStateT\n',  #439 (line in Coconut source)
        '\n',  #440 (line in Coconut source)
        'instance MFunctor (WriterT w :: MTrans) where\n',  #441 (line in Coconut source)
        "  hoist :: Monad m => (m ~> m') -> (WriterT w m ~> WriterT w m')\n",  #442 (line in Coconut source)
        '  hoist nat = WriterT . nat . runWriterT\n',  #443 (line in Coconut source)
        '\n',  #444 (line in Coconut source)
        'infixr 9 `ComposeT`\n',  #445 (line in Coconut source)
        'newtype ComposeT :: MTrans -> MTrans -> MTrans where\n',  #446 (line in Coconut source)
        '  ComposeT :: { getComposeT :: f (g m) a } -> ComposeT f g m a\n',  #447 (line in Coconut source)
        '  deriving newtype (Functor, Applicative, Monad)\n',  #448 (line in Coconut source)
        '\n',  #449 (line in Coconut source)
        'instance (MonadTrans f, MonadTrans g, LiftingMonad g) => MonadTrans (ComposeT f g) where\n',  #450 (line in Coconut source)
        '  lift :: forall m. Monad m => m ~> ComposeT f g m\n',  #451 (line in Coconut source)
        '  lift = ComposeT . lift . lift\n',  #452 (line in Coconut source)
        '    \\\\ proof @g @m\n',  #453 (line in Coconut source)
        '\n',  #454 (line in Coconut source)
        'instance (MFunctor f, MFunctor g, LiftingMonad g) => MFunctor (ComposeT f g) where\n',  #455 (line in Coconut source)
        "  hoist :: forall m m'. Monad m => (m ~> m') -> (ComposeT f g m ~> ComposeT f g m')\n",  #456 (line in Coconut source)
        '  hoist f = ComposeT . hoist (hoist f) . getComposeT\n',  #457 (line in Coconut source)
        '    \\\\ proof @g @m\n',  #458 (line in Coconut source)
        '\n',  #459 (line in Coconut source)
        '-----\n',  #460 (line in Coconut source)
        '-- Using tuples in a `via` type\n',  #461 (line in Coconut source)
        '-----\n',  #462 (line in Coconut source)
        '\n',  #463 (line in Coconut source)
        'newtype X a = X (a, a)\n',  #464 (line in Coconut source)
        '  deriving (Semigroup, Monoid)\n',  #465 (line in Coconut source)
        '       via (Product a, Sum a)\n',  #466 (line in Coconut source)
        '\n',  #467 (line in Coconut source)
        '  deriving (Show, Eq)\n',  #468 (line in Coconut source)
        '       via (a, a)\n',  #469 (line in Coconut source)
        '\n',  #470 (line in Coconut source)
        '-----\n',  #471 (line in Coconut source)
        '-- Abstract data types\n',  #472 (line in Coconut source)
        '-----\n',  #473 (line in Coconut source)
        '\n',  #474 (line in Coconut source)
        'class C f where\n',  #475 (line in Coconut source)
        '  c :: f a -> Int\n',  #476 (line in Coconut source)
        '\n',  #477 (line in Coconut source)
        'newtype X2 f a = X2 (f a)\n',  #478 (line in Coconut source)
        '\n',  #479 (line in Coconut source)
        'instance C (X2 f) where\n',  #480 (line in Coconut source)
        '  c = const 0\n',  #481 (line in Coconut source)
        '\n',  #482 (line in Coconut source)
        'deriving via (X2 IO) instance C IO\n',  #483 (line in Coconut source)
        '\n',  #484 (line in Coconut source)
        '----\n',  #485 (line in Coconut source)
        '-- Testing parser\n',  #486 (line in Coconut source)
        '----\n',  #487 (line in Coconut source)
        '\n',  #488 (line in Coconut source)
        'newtype P0 a = P0 a             deriving Show via a\n',  #489 (line in Coconut source)
        'newtype P1 a = P1 [a]           deriving Show via [a]\n',  #490 (line in Coconut source)
        'newtype P2 a = P2 (a, a)        deriving Show via (a, a)\n',  #491 (line in Coconut source)
        'newtype P3 a = P3 (Maybe a)     deriving Show via (First a)\n',  #492 (line in Coconut source)
        'newtype P4 a = P4 (Maybe a)     deriving Show via (First $ a)\n',  #493 (line in Coconut source)
        'newtype P5 a = P5 a             deriving Show via (Identity $ a)\n',  #494 (line in Coconut source)
        'newtype P6 a = P6 [a]           deriving Show via ([] $ a)\n',  #495 (line in Coconut source)
        'newtype P7 a = P7 (a, a)        deriving Show via (Identity $ (a, a))\n',  #496 (line in Coconut source)
        'newtype P8 a = P8 (Either () a) deriving Functor via (($) (Either ()))\n',  #497 (line in Coconut source)
        '\n',  #498 (line in Coconut source)
        'newtype f $ a = APP (f a) deriving newtype Show deriving newtype Functor\n',  #499 (line in Coconut source)
        '\n',  #500 (line in Coconut source)
        '----\n',  #501 (line in Coconut source)
        "-- From Baldur's notes\n",  #502 (line in Coconut source)
        '----\n',  #503 (line in Coconut source)
        '\n',  #504 (line in Coconut source)
        '----\n',  #505 (line in Coconut source)
        '-- 1\n',  #506 (line in Coconut source)
        '----\n',  #507 (line in Coconut source)
        'newtype WrapApplicative f a = WrappedApplicative (f a)\n',  #508 (line in Coconut source)
        '  deriving (Functor, Applicative)\n',  #509 (line in Coconut source)
        '\n',  #510 (line in Coconut source)
        'instance (Applicative f, Num a) => Num (WrapApplicative f a) where\n',  #511 (line in Coconut source)
        '  (+)         = liftA2 (+)\n',  #512 (line in Coconut source)
        '  (*)         = liftA2 (*)\n',  #513 (line in Coconut source)
        '  negate      = fmap negate\n',  #514 (line in Coconut source)
        '  fromInteger = pure . fromInteger\n',  #515 (line in Coconut source)
        '  abs         = fmap abs\n',  #516 (line in Coconut source)
        '  signum      = fmap signum\n',  #517 (line in Coconut source)
        '\n',  #518 (line in Coconut source)
        'instance (Applicative f, Fractional a) => Fractional (WrapApplicative f a) where\n',  #519 (line in Coconut source)
        '  recip        = fmap recip\n',  #520 (line in Coconut source)
        '  fromRational = pure . fromRational\n',  #521 (line in Coconut source)
        '\n',  #522 (line in Coconut source)
        'instance (Applicative f, Floating a) => Floating (WrapApplicative f a) where\n',  #523 (line in Coconut source)
        '  pi    = pure pi\n',  #524 (line in Coconut source)
        '  sqrt  = fmap sqrt\n',  #525 (line in Coconut source)
        '  exp   = fmap exp\n',  #526 (line in Coconut source)
        '  log   = fmap log\n',  #527 (line in Coconut source)
        '  sin   = fmap sin\n',  #528 (line in Coconut source)
        '  cos   = fmap cos\n',  #529 (line in Coconut source)
        '  asin  = fmap asin\n',  #530 (line in Coconut source)
        '  atan  = fmap atan\n',  #531 (line in Coconut source)
        '  acos  = fmap acos\n',  #532 (line in Coconut source)
        '  sinh  = fmap sinh\n',  #533 (line in Coconut source)
        '  cosh  = fmap cosh\n',  #534 (line in Coconut source)
        '  asinh = fmap asinh\n',  #535 (line in Coconut source)
        '  atanh = fmap atanh\n',  #536 (line in Coconut source)
        '  acosh = fmap acosh\n',  #537 (line in Coconut source)
        '\n',  #538 (line in Coconut source)
        'instance (Applicative f, Semigroup s) => Semigroup (WrapApplicative f s) where\n',  #539 (line in Coconut source)
        '  (<>) = liftA2 (<>)\n',  #540 (line in Coconut source)
        '\n',  #541 (line in Coconut source)
        'instance (Applicative f, Monoid m) => Monoid (WrapApplicative f m) where\n',  #542 (line in Coconut source)
        '  mempty = pure mempty\n',  #543 (line in Coconut source)
        '\n',  #544 (line in Coconut source)
        '----\n',  #545 (line in Coconut source)
        '-- 2\n',  #546 (line in Coconut source)
        '----\n',  #547 (line in Coconut source)
        'class Pointed p where\n',  #548 (line in Coconut source)
        '  pointed :: a -> p a\n',  #549 (line in Coconut source)
        '\n',  #550 (line in Coconut source)
        'newtype WrapMonad f a = WrappedMonad (f a)\n',  #551 (line in Coconut source)
        '  deriving newtype (Pointed, Monad)\n',  #552 (line in Coconut source)
        '\n',  #553 (line in Coconut source)
        'instance (Monad m, Pointed m) => Functor (WrapMonad m) where\n',  #554 (line in Coconut source)
        '  fmap = liftM\n',  #555 (line in Coconut source)
        '\n',  #556 (line in Coconut source)
        'instance (Monad m, Pointed m) => Applicative (WrapMonad m) where\n',  #557 (line in Coconut source)
        '  pure  = pointed\n',  #558 (line in Coconut source)
        '  (<*>) = ap\n',  #559 (line in Coconut source)
        '\n',  #560 (line in Coconut source)
        '-- data\n',  #561 (line in Coconut source)
        'data Sorted a = Sorted a a a\n',  #562 (line in Coconut source)
        '  deriving (Functor, Applicative)\n',  #563 (line in Coconut source)
        '    via (WrapMonad Sorted)\n',  #564 (line in Coconut source)
        '  deriving (Num, Fractional, Floating, Semigroup, Monoid)\n',  #565 (line in Coconut source)
        '    via (WrapApplicative Sorted a)\n',  #566 (line in Coconut source)
        '\n',  #567 (line in Coconut source)
        '\n',  #568 (line in Coconut source)
        'instance Monad Sorted where\n',  #569 (line in Coconut source)
        '  (>>=) :: Sorted a -> (a -> Sorted b) -> Sorted b\n',  #570 (line in Coconut source)
        "  Sorted a b c >>= f = Sorted a' b' c' where\n",  #571 (line in Coconut source)
        "    Sorted a' _  _  = f a\n",  #572 (line in Coconut source)
        "    Sorted _  b' _  = f b\n",  #573 (line in Coconut source)
        "    Sorted _  _  c' = f c\n",  #574 (line in Coconut source)
        '\n',  #575 (line in Coconut source)
        'instance Pointed Sorted where\n',  #576 (line in Coconut source)
        '  pointed :: a -> Sorted a\n',  #577 (line in Coconut source)
        '  pointed a = Sorted a a a\n',  #578 (line in Coconut source)
        '\n',  #579 (line in Coconut source)
        '----\n',  #580 (line in Coconut source)
        '-- 3\n',  #581 (line in Coconut source)
        '----\n',  #582 (line in Coconut source)
        'class IsZero a where\n',  #583 (line in Coconut source)
        '  isZero :: a -> Bool\n',  #584 (line in Coconut source)
        '\n',  #585 (line in Coconut source)
        'newtype WrappedNumEq  a = WrappedNumEq a\n',  #586 (line in Coconut source)
        'newtype WrappedShow   a = WrappedShow  a\n',  #587 (line in Coconut source)
        'newtype WrappedNumEq2 a = WrappedNumEq2 a\n',  #588 (line in Coconut source)
        '\n',  #589 (line in Coconut source)
        'instance (Num a, Eq a) => IsZero (WrappedNumEq a) where\n',  #590 (line in Coconut source)
        '  isZero :: WrappedNumEq a -> Bool\n',  #591 (line in Coconut source)
        '  isZero (WrappedNumEq a) = 0 == a\n',  #592 (line in Coconut source)
        '\n',  #593 (line in Coconut source)
        'instance Show a => IsZero (WrappedShow a) where\n',  #594 (line in Coconut source)
        '  isZero :: WrappedShow a -> Bool\n',  #595 (line in Coconut source)
        '  isZero (WrappedShow a) = "0" == show a\n',  #596 (line in Coconut source)
        '\n',  #597 (line in Coconut source)
        'instance (Num a, Eq a) => IsZero (WrappedNumEq2 a) where\n',  #598 (line in Coconut source)
        '  isZero :: WrappedNumEq2 a -> Bool\n',  #599 (line in Coconut source)
        '  isZero (WrappedNumEq2 a) = a + a == a\n',  #600 (line in Coconut source)
        '\n',  #601 (line in Coconut source)
        'newtype INT = INT Int\n',  #602 (line in Coconut source)
        '  deriving newtype Show\n',  #603 (line in Coconut source)
        '  deriving IsZero via (WrappedNumEq Int)\n',  #604 (line in Coconut source)
        '\n',  #605 (line in Coconut source)
        'newtype VOID = VOID Void deriving IsZero via (WrappedShow Void)\n',  #606 (line in Coconut source)
        '\n',  #607 (line in Coconut source)
        '----\n',  #608 (line in Coconut source)
        '-- 4\n',  #609 (line in Coconut source)
        '----\n',  #610 (line in Coconut source)
        'class Bifunctor p => Biapplicative p where\n',  #611 (line in Coconut source)
        '  bipure :: a -> b -> p a b\n',  #612 (line in Coconut source)
        '\n',  #613 (line in Coconut source)
        '  biliftA2\n',  #614 (line in Coconut source)
        '    :: (a  -> b  -> c)\n',  #615 (line in Coconut source)
        "    -> (a' -> b' -> c')\n",  #616 (line in Coconut source)
        "    -> p a a'\n",  #617 (line in Coconut source)
        "    -> p b b'\n",  #618 (line in Coconut source)
        "    -> p c c'\n",  #619 (line in Coconut source)
        '\n',  #620 (line in Coconut source)
        'instance Biapplicative (,) where\n',  #621 (line in Coconut source)
        '  bipure = (,)\n',  #622 (line in Coconut source)
        '\n',  #623 (line in Coconut source)
        "  biliftA2 f f' (a, a') (b, b') =\n",  #624 (line in Coconut source)
        "    (f a b, f' a' b')\n",  #625 (line in Coconut source)
        '\n',  #626 (line in Coconut source)
        'newtype WrapBiapp p a b = WrapBiap (p a b)\n',  #627 (line in Coconut source)
        '  deriving newtype (Bifunctor, Biapplicative, Eq)\n',  #628 (line in Coconut source)
        '\n',  #629 (line in Coconut source)
        'instance (Biapplicative p, Num a, Num b) => Num (WrapBiapp p a b) where\n',  #630 (line in Coconut source)
        '  (+) = biliftA2 (+) (+)\n',  #631 (line in Coconut source)
        '  (-) = biliftA2 (*) (*)\n',  #632 (line in Coconut source)
        '  (*) = biliftA2 (*) (*)\n',  #633 (line in Coconut source)
        '  negate = bimap negate negate\n',  #634 (line in Coconut source)
        '  abs = bimap abs abs\n',  #635 (line in Coconut source)
        '  signum = bimap signum signum\n',  #636 (line in Coconut source)
        '  fromInteger n = fromInteger n `bipure` fromInteger n\n',  #637 (line in Coconut source)
        '\n',  #638 (line in Coconut source)
        'newtype INT2 = INT2 (Int, Int)\n',  #639 (line in Coconut source)
        '  deriving IsZero via (WrappedNumEq2 (WrapBiapp (,) Int Int))\n',  #640 (line in Coconut source)
        '\n',  #641 (line in Coconut source)
        '----\n',  #642 (line in Coconut source)
        '-- 5\n',  #643 (line in Coconut source)
        '----\n',  #644 (line in Coconut source)
        'class Monoid a => MonoidNull a where\n',  #645 (line in Coconut source)
        '  null :: a -> Bool\n',  #646 (line in Coconut source)
        '\n',  #647 (line in Coconut source)
        'newtype WrpMonNull a = WRM a deriving (Eq, Semigroup, Monoid)\n',  #648 (line in Coconut source)
        '\n',  #649 (line in Coconut source)
        'instance (Eq a, Monoid a) => MonoidNull (WrpMonNull a) where\n',  #650 (line in Coconut source)
        '  null :: WrpMonNull a -> Bool\n',  #651 (line in Coconut source)
        '  null = (== mempty)\n',  #652 (line in Coconut source)
        '\n',  #653 (line in Coconut source)
        'deriving via (WrpMonNull Any) instance MonoidNull Any\n',  #654 (line in Coconut source)
        'deriving via ()               instance MonoidNull ()\n',  #655 (line in Coconut source)
        'deriving via Ordering         instance MonoidNull Ordering\n',  #656 (line in Coconut source)
        '\n',  #657 (line in Coconut source)
        '----\n',  #658 (line in Coconut source)
        '-- 6\n',  #659 (line in Coconut source)
        '----\n',  #660 (line in Coconut source)
        '-- https://github.com/mikeizbicki/subhask/blob/f53fd8f465747681c88276c7dabe3646fbdf7d50/src/SubHask/Algebra.hs#L635\n',  #661 (line in Coconut source)
        '\n',  #662 (line in Coconut source)
        'class Lattice a where\n',  #663 (line in Coconut source)
        '  sup   :: a -> a -> a\n',  #664 (line in Coconut source)
        '  (.>=) :: a -> a -> Bool\n',  #665 (line in Coconut source)
        '  (.>)  :: a -> a -> Bool\n',  #666 (line in Coconut source)
        '\n',  #667 (line in Coconut source)
        'newtype WrapOrd a = WrappedOrd a\n',  #668 (line in Coconut source)
        '  deriving newtype (Eq, Ord)\n',  #669 (line in Coconut source)
        '\n',  #670 (line in Coconut source)
        'instance Ord a => Lattice (WrapOrd a) where\n',  #671 (line in Coconut source)
        '  sup   = max\n',  #672 (line in Coconut source)
        '  (.>=) = (>=)\n',  #673 (line in Coconut source)
        '  (.>)  = (>)\n',  #674 (line in Coconut source)
        '\n',  #675 (line in Coconut source)
        'deriving via [a]    instance Ord a          => Lattice [a]\n',  #676 (line in Coconut source)
        'deriving via (a, b) instance (Ord a, Ord b) => Lattice (a, b)\n',  #677 (line in Coconut source)
        '--mkLattice_(Bool)\n',  #678 (line in Coconut source)
        'deriving via Bool instance Lattice Bool\n',  #679 (line in Coconut source)
        '--mkLattice_(Char)\n',  #680 (line in Coconut source)
        'deriving via Char instance Lattice Char\n',  #681 (line in Coconut source)
        '--mkLattice_(Int)\n',  #682 (line in Coconut source)
        'deriving via Int instance Lattice Int\n',  #683 (line in Coconut source)
        '--mkLattice_(Integer)\n',  #684 (line in Coconut source)
        'deriving via Integer instance Lattice Integer\n',  #685 (line in Coconut source)
        '--mkLattice_(Float)\n',  #686 (line in Coconut source)
        'deriving via Float instance Lattice Float\n',  #687 (line in Coconut source)
        '--mkLattice_(Double)\n',  #688 (line in Coconut source)
        'deriving via Double instance Lattice Double\n',  #689 (line in Coconut source)
        '--mkLattice_(Rational)\n',  #690 (line in Coconut source)
        'deriving via Rational instance Lattice Rational\n',  #691 (line in Coconut source)
        '\n',  #692 (line in Coconut source)
        '----\n',  #693 (line in Coconut source)
        '-- 7\n',  #694 (line in Coconut source)
        '----\n',  #695 (line in Coconut source)
        '-- https://hackage.haskell.org/package/linear-1.20.7/docs/src/Linear-Affine.html\n',  #696 (line in Coconut source)
        '\n',  #697 (line in Coconut source)
        'class Functor f => Additive f where\n',  #698 (line in Coconut source)
        '  zero :: Num a => f a\n',  #699 (line in Coconut source)
        '  (^+^) :: Num a => f a -> f a -> f a\n',  #700 (line in Coconut source)
        '  (^+^) = liftU2 (+)\n',  #701 (line in Coconut source)
        '  (^-^) :: Num a => f a -> f a -> f a\n',  #702 (line in Coconut source)
        '  x ^-^ y = x ^+^ fmap negate y\n',  #703 (line in Coconut source)
        '  liftU2 :: (a -> a -> a) -> f a -> f a -> f a\n',  #704 (line in Coconut source)
        '\n',  #705 (line in Coconut source)
        'instance Additive [] where\n',  #706 (line in Coconut source)
        '  zero = []\n',  #707 (line in Coconut source)
        '  liftU2 f = go where\n',  #708 (line in Coconut source)
        '    go (x:xs) (y:ys) = f x y : go xs ys\n',  #709 (line in Coconut source)
        '    go [] ys = ys\n',  #710 (line in Coconut source)
        '    go xs [] = xs\n',  #711 (line in Coconut source)
        '\n',  #712 (line in Coconut source)
        'instance Additive Maybe where\n',  #713 (line in Coconut source)
        '  zero = Nothing\n',  #714 (line in Coconut source)
        '  liftU2 f (Just a) (Just b) = Just (f a b)\n',  #715 (line in Coconut source)
        '  liftU2 _ Nothing ys = ys\n',  #716 (line in Coconut source)
        '  liftU2 _ xs Nothing = xs\n',  #717 (line in Coconut source)
        '\n',  #718 (line in Coconut source)
        'instance Applicative f => Additive (WrapApplicative f) where\n',  #719 (line in Coconut source)
        '  zero   = pure 0\n',  #720 (line in Coconut source)
        '  liftU2 = liftA2\n',  #721 (line in Coconut source)
        '\n',  #722 (line in Coconut source)
        'deriving via (WrapApplicative ((->) a)) instance Additive ((->) a)\n',  #723 (line in Coconut source)
        'deriving via (WrapApplicative Complex)  instance Additive Complex\n',  #724 (line in Coconut source)
        'deriving via (WrapApplicative Identity) instance Additive Identity\n',  #725 (line in Coconut source)
        '\n',  #726 (line in Coconut source)
        'instance Additive ZipList where\n',  #727 (line in Coconut source)
        '  zero = ZipList []\n',  #728 (line in Coconut source)
        '  liftU2 f (ZipList xs) (ZipList ys) = ZipList (liftU2 f xs ys)\n',  #729 (line in Coconut source)
        '\n',  #730 (line in Coconut source)
        'class Additive (Diff p) => Affine p where\n',  #731 (line in Coconut source)
        '  type Diff p :: Type -> Type\n',  #732 (line in Coconut source)
        '\n',  #733 (line in Coconut source)
        '  (.-.) :: Num a => p a -> p a -> Diff p a\n',  #734 (line in Coconut source)
        '  (.+^) :: Num a => p a -> Diff p a -> p a\n',  #735 (line in Coconut source)
        '  (.-^) :: Num a => p a -> Diff p a -> p a\n',  #736 (line in Coconut source)
        '  p .-^ v = p .+^ fmap negate v\n',  #737 (line in Coconut source)
        '\n',  #738 (line in Coconut source)
        '-- #define ADDITIVEC(CTX,T) instance CTX => Affine T where type Diff T = T ; \\\n',  #739 (line in Coconut source)
        '--   (.-.) = (^-^) ; {-# INLINE (.-.) #-} ; (.+^) = (^+^) ; {-# INLINE (.+^) #-} ; \\\n',  #740 (line in Coconut source)
        '--   (.-^) = (^-^) ; {-# INLINE (.-^) #-}\n',  #741 (line in Coconut source)
        '-- #define ADDITIVE(T) ADDITIVEC((), T)\n',  #742 (line in Coconut source)
        'newtype WrapAdditive f a = WrappedAdditive (f a)\n',  #743 (line in Coconut source)
        '\n',  #744 (line in Coconut source)
        'instance Additive f => Affine (WrapAdditive f) where\n',  #745 (line in Coconut source)
        '  type Diff (WrapAdditive f) = f\n',  #746 (line in Coconut source)
        '\n',  #747 (line in Coconut source)
        '  WrappedAdditive a .-. WrappedAdditive b = a ^-^ b\n',  #748 (line in Coconut source)
        '  WrappedAdditive a .+^ b = WrappedAdditive (a ^+^ b)\n',  #749 (line in Coconut source)
        '  WrappedAdditive a .-^ b = WrappedAdditive (a ^-^ b)\n',  #750 (line in Coconut source)
        '\n',  #751 (line in Coconut source)
        '-- ADDITIVE(((->) a))\n',  #752 (line in Coconut source)
        'deriving via (WrapAdditive ((->) a)) instance Affine ((->) a)\n',  #753 (line in Coconut source)
        '-- ADDITIVE([])\n',  #754 (line in Coconut source)
        'deriving via (WrapAdditive [])       instance Affine []\n',  #755 (line in Coconut source)
        '-- ADDITIVE(Complex)\n',  #756 (line in Coconut source)
        'deriving via (WrapAdditive Complex)  instance Affine Complex\n',  #757 (line in Coconut source)
        '-- ADDITIVE(Maybe)\n',  #758 (line in Coconut source)
        'deriving via (WrapAdditive Maybe)    instance Affine Maybe\n',  #759 (line in Coconut source)
        '-- ADDITIVE(ZipList)\n',  #760 (line in Coconut source)
        'deriving via (WrapAdditive ZipList)  instance Affine ZipList\n',  #761 (line in Coconut source)
        '-- ADDITIVE(Identity)\n',  #762 (line in Coconut source)
        'deriving via (WrapAdditive Identity) instance Affine Identity\n',  #763 (line in Coconut source)
        '\n',  #764 (line in Coconut source)
        '----\n',  #765 (line in Coconut source)
        '-- 8\n',  #766 (line in Coconut source)
        '----\n',  #767 (line in Coconut source)
        '\n',  #768 (line in Coconut source)
        'class C2 a b c where\n',  #769 (line in Coconut source)
        '  c2 :: a -> b -> c\n',  #770 (line in Coconut source)
        '\n',  #771 (line in Coconut source)
        'instance C2 a b (Const a b) where\n',  #772 (line in Coconut source)
        '  c2 x _ = Const x\n',  #773 (line in Coconut source)
        '\n',  #774 (line in Coconut source)
        'newtype Fweemp a = Fweemp a\n',  #775 (line in Coconut source)
        '  deriving (C2 a b)\n',  #776 (line in Coconut source)
        '       via (Const a (b :: Type))\n']),  #777 (line in Coconut source)
    "DerivingVia2.hs": r'''{-# LANGUAGE DerivingStrategies #-}
{-# LANGUAGE DerivingVia #-}
{-# LANGUAGE FlexibleInstances #-}
{-# LANGUAGE GeneralizedNewtypeDeriving #-}
{-# LANGUAGE MultiParamTypeClasses #-}
{-# LANGUAGE PolyKinds #-}
{-# LANGUAGE RankNTypes #-}
{-# LANGUAGE StandaloneDeriving #-}
module DerivingVia2 where

import Control.Applicative
import Data.Functor.Compose
import Data.Proxy
import Data.Semigroup

newtype App (f :: * -> *) a = App (f a)
  deriving newtype
    (Functor, Applicative)

instance (Applicative f, Semigroup a) => Semigroup (App f a) where
  (<>) = liftA2 (<>)

deriving via (App (Compose (f :: * -> *) g) a)
         instance (Applicative f, Applicative g, Semigroup a)
               => Semigroup (Compose f g a)

class C (a :: k -> *)
instance C Proxy

newtype MyProxy a = MyProxy (Proxy a)
deriving via (Proxy :: * -> *) instance C MyProxy

class Z a b
data T a
data X1 a
data X2 a
data X3 a

deriving via (forall a. T a) instance           Z a (X1 b)
deriving via           (T a) instance forall b. Z a (X2 b)
deriving via (forall a. T a) instance forall b. Z a (X3 b)
''',  #820 (line in Coconut source)
    "DerivingViaStealing.hs": r'''module DerivingViaStealing where

via = ()
stock = ()
anyclass = ()
''',  #826 (line in Coconut source)
    "DoRec.hs": r'''{-# LANGUAGE DoRec #-}

main = do rec let x = 1
          return ()
''',  #831 (line in Coconut source)
    "DoubleHashOp.hs": r'''{-# LANGUAGE UnboxedTuples #-}
module DoubleHashOp where

(##) :: a -> b -> Int
a ## b = 0

(#*) :: a -> b -> Int
a #* b = 1

-- This still does not work though:
-- (#) :: a -> b -> Int
-- a # b = 2
''',  #844 (line in Coconut source)
    "DsStrictData.hs": r'''{-# LANGUAGE ScopedTypeVariables, StrictData, GADTs #-}

-- | Tests the StrictData LANGUAGE pragma.
module Main where

import qualified Control.Exception as E
import System.IO.Unsafe (unsafePerformIO)

data Strict a = S a
data Strict2 b = S2 !b
data Strict3 c where
  S3 :: c -> Strict3 c

data UStrict = US {-# UNPACK #-} Int

data Lazy d = L ~d
data Lazy2 e where
  L2 :: ~e -> Lazy2 e

main :: IO ()
main =
  do print (isBottom (S bottom))
     print (isBottom (S2 bottom))
     print (isBottom (US bottom))
     print (isBottom (S3 bottom))
     putStrLn ""
     print (not (isBottom (L bottom)))
     print (not (isBottom (L2 bottom)))
     print (not (isBottom (Just bottom))) -- sanity check

------------------------------------------------------------------------
-- Support for testing for bottom

bottom :: a
bottom = error "_|_"

isBottom :: a -> Bool
isBottom f = unsafePerformIO $
  (E.evaluate f >> return False) `E.catches`
    [ E.Handler (\(_ :: E.ArrayException)   -> return True)
    , E.Handler (\(_ :: E.ErrorCall)        -> return True)
    , E.Handler (\(_ :: E.NoMethodError)    -> return True)
    , E.Handler (\(_ :: E.NonTermination)   -> return True)
    , E.Handler (\(_ :: E.PatternMatchFail) -> return True)
    , E.Handler (\(_ :: E.RecConError)      -> return True)
    , E.Handler (\(_ :: E.RecSelError)      -> return True)
    , E.Handler (\(_ :: E.RecUpdError)      -> return True)
    ]
''',  #893 (line in Coconut source)
    "EmptyAnn.hs": r'''{-# ANN foo "Hlint: ignore Test4" #-}
''',  #895 (line in Coconut source)
    "EmptyCase.hs": r'''{-# LANGUAGE EmptyCase #-}
{-# LANGUAGE LambdaCase #-}

f x = case x of {}

g x = \case {}
''',  #902 (line in Coconut source)
    "EmptyContext.hs": r'''happyThen :: () => P a
''',  #904 (line in Coconut source)
    "EmptyFunDepPremise.hs": r'''{-# LANGUAGE FunctionalDependencies #-}
module EmptyFunDepPremise where

class C a | -> a
''',  #909 (line in Coconut source)
    "EmptyInstance.hs": r'''instance Traversable Tree where

x :: Int
x = 1
''',  #914 (line in Coconut source)
    "EmptyList.hs": r'''module EmptyList where

eAttrs = []
''',  #918 (line in Coconut source)
    "EmptyWhere.hs": r'''foo = 5 where
''',  #920 (line in Coconut source)
    "EqualityConstraints1.hs": r'''-- https://github.com/haskell-suite/haskell-src-exts/issues/91
{-# LANGUAGE GADTs #-}

one :: a ~ Int => a
one = 1
''',  #926 (line in Coconut source)
    "EqualityConstraints2.hs": r'''one :: a ~ Int => a
one = 1
''',  #929 (line in Coconut source)
    "ExplicitNamespaces1.hs": r'''{-# LANGUAGE ExplicitNamespaces #-}
import Data.Array.Repa ( type (++) )
import Data.Array.Repa ( type {- comment here -} (++) )
import Data.Array.Repa (    type {- comment2 here -} (++)  {- and here -} )
''',  #934 (line in Coconut source)
    "ExplicitNamespaces2.hs": r'''{-# LANGUAGE ExplicitNamespaces #-}
module ExplicitNamespaces2 ( f, type (++) ) where

f = undefined
''',  #939 (line in Coconut source)
    "ExplicitNamespaces3.hs": r'''{-# LANGUAGE ExplicitNamespaces #-}

module Foo(type Str) where

data Str = Str
''',  #945 (line in Coconut source)
    "ExplicitNamespaces4.hs": r'''{-# LANGUAGE ExplicitNamespaces #-}
{-# LANGUAGE TypeOperators #-}
module Foo (type (:-)) where

data (:-) = Foo
''',  #951 (line in Coconut source)
    "ExprHole.hs": r'''
foo = _

foo = _ x

foo =    _

foo x = baz
  where
    foo _ = _
''',  #962 (line in Coconut source)
    "ExtraEndBrace.hs": r'''module ExtraEndBrace where

data A = B {c :: D}}
''',  #966 (line in Coconut source)
    "ExtraPrettyParentheses.hs": r'''data Q a = Q a a

-- In this example, the pretty-printer should insert extra parentheses around
-- the negative literal pattern.
x * - 1 = negate x

-- In these examples, the pretty-printer should not insert extra parentheses.
Just x <> Nothing = Just x
f (- 1 `Q` _) = ()
''',  #976 (line in Coconut source)
    "FFIExtensions.hs": r'''{-# LANGUAGE ForeignFunctionInterface, InterruptibleFFI, CApiFFI #-}
module FFIExtensions where

foreign import ccall interruptible
   "sleep" sleep :: CUint -> IO CUint

foreign import capi "header.h f" f :: CInt -> IO CInt
''',  #984 (line in Coconut source)
    "FFIInterruptible.hs": r'''{-# LANGUAGE InterruptibleFFI #-}
foo = interruptible

''',  #988 (line in Coconut source)
    "FamilyKindSig.hs": r'''{-# LANGUAGE TypeFamilies #-}
module FamilyKindSig where

type family WithKindSig (a :: * -> *)
''',  #993 (line in Coconut source)
    "FamilyVarid.hs": r'''{-# LANGUAGE TypeFamilies #-}
module FamilyVarid where

f family forall = undefined
''',  #998 (line in Coconut source)
    "Fixity2.hs": r'''foo = pure 1 <^> pure 2 <^> pure (+) where
  (<^>) = flip (<*>)
  infixr 4 <^>
''',  #1002 (line in Coconut source)
    "Fixity3.hs": r'''class Foo f where
  (<^>) :: Applicative f => f a -> f (a -> b) -> f b
  infixr 4 <^>

foo = pure 1 <^> pure 2 <^> pure (+)
''',  #1008 (line in Coconut source)
    "FixityTests.hs": r'''main = forM_ cmdReports $ \x -> do
               putStrLn $ "Writing report to " ++ x ++ " ..."
               writeReport x ideas
''',  #1012 (line in Coconut source)
    "FlexibleContextsWithoutVars.hs": r'''{-# LANGUAGE FlexibleContexts #-}
f :: Log.Stack => a -> a
f = id
''',  #1016 (line in Coconut source)
    "ForallInInstance.hs": r'''{-# LANGUAGE ScopedTypeVariables #-}
module ForallInInstance where

instance forall a. MyClass a => MyClass [a] where
''',  #1021 (line in Coconut source)
    "ForeignImport.hs": r'''{- If compiled without ForeignFunctionInterface (part of Haskell2010),
   it complains not about FFI but about missing TemplateHaskell -}
foreign import ccall unsafe "getProgArgv"
 getProgArgv :: Ptr CInt -> Ptr (Ptr CString) -> IO ()
''',  #1026 (line in Coconut source)
    "ForeignImportJavascript.hs": r'''{-# LANGUAGE JavascriptFFI #-}

foreign import javascript unsafe "somethingUseful_ = $1"
    js_set_somethingUseful :: JSFun a -> IO ()
''',  #1031 (line in Coconut source)
    "GADTRecord.hs": r'''{-# LANGUAGE GADTs #-}

data T where
  T :: { field :: Int } -> T
''',  #1036 (line in Coconut source)
    "GADTRecord2.hs": r'''{-# LANGUAGE GADTs #-}

data T where
  T :: () => { field :: Int } -> T
''',  #1041 (line in Coconut source)
    "GadtDeriving.hs": r'''{-# LANGUAGE GADTs #-}

data Foo where
    Foo :: Int -> Foo
    deriving (Eq,Ord,Typeable)
''',  #1047 (line in Coconut source)
    "GadtRecordFields.hs": r'''{-# LANGUAGE GADTs #-}

data Ty where
  TCon :: { field1 :: Int, field2 :: Bool } -> Ty
  TCon2 :: Ty
''',  #1053 (line in Coconut source)
    "GadtStrictness.hs": r'''{-# LANGUAGE GADTs #-}

data X where
  X :: !Int -> X
''',  #1058 (line in Coconut source)
    "GenericTree.hs": r'''{-# LANGUAGE RankNTypes #-}
module GenericTree where

import Data.Typeable

dynRep :: (Typeable a) => a -> (TypeRep, forall b. (Typeable b) => b -> (Maybe b))
dynRep a = (typeOf a, \_ -> cast a)
''',  #1066 (line in Coconut source)
    "GhcDeriving.hs": r'''

newtype CodeGenModule a = CGM (StateT CGMState IO a)
   deriving (Monad, MonadState [s], MonadIO)
''',  #1071 (line in Coconut source)
    "GroupKeyword.hs": r'''-- {-# LANGUAGE TransformListComp #-}
module GroupKeyword where

a = map head $ group $ sort [1..100]
''',  #1076 (line in Coconut source)
    "HaddockComments.hs": r'''{-|
Module      : W
Description : Short description
Copyright   : (c) Some Guy, 2013
                  Someone Else, 2014
License     : GPL-3
Maintainer  : sample@email.com
Stability   : experimental
Portability : POSIX

Here is a longer description of this module, containing some
commentary with @some markup@.
-}
module HaddockComments where

-- | Function1 comment
fun1
   :: Int      -- ^ The 'Int' argument
   -> Float    -- ^ The 'Float' argument
   -> IO ()    -- ^ The return value
fun1 = undefined


-- not a haddock comment
fun2 = undefined

fun3 :: Int -> Int
-- ^ Function3 comment
fun3 = undefined

{-|
  The 'square' function squares an integer.
  It takes one argument, of type 'Int'.
-}
square :: Int -> Int
square x = x * x -- beware!

class C a where
   -- | This is the documentation for the 'f' method
   f :: a -> Int
   -- | This is the documentation for the 'g' method
   g :: Int -> a

-- | Data type comment
-- With a second line
data MyData =
  -- | Constructor1 comment
  Cons1
    { cons1Field1 :: Int -- ^ Constructor 1 field 1 comment
                         -- spanning two lines
      -- | Constructor 1 field 2 comment
    , cons1Field2 :: Int
    , cons1Field3 :: String -- Not a haddock comment
    }
  | Cons2 -- ^ Constructor 2 comment
      Int -- ^ Last
''',  #1133 (line in Coconut source)
    "HappyDoAction.hs": r'''{-# LANGUAGE MagicHash #-}
module HappyDoAction where

foo :: Int#

happyDoAction i tk st
    = {- nothing -}


      case action of
        0#        -> {- nothing -}
                     happyFail i tk st
        -1#       -> {- nothing -}
                     happyAccept i tk st
        n | (n <# (0# :: Int#)) -> {- nothing -}

                     (happyReduceArr ! rule) i tk st
                     where rule = (I# ((negateInt# ((n +# (1# :: Int#))))))
        n         -> {- nothing -}


                     happyShift new_state i tk st
                     where new_state = (n -# (1# :: Int#))
   where off    = indexShortOffAddr happyActOffsets st
         off_i  = (off +# i)
         check  = if (off_i >=# (0# :: Int#))
                   then (indexShortOffAddr happyCheck off_i ==#  i)
                   else False
         action | check     = indexShortOffAddr happyTable off_i
                | otherwise = indexShortOffAddr happyDefActions st
''',  #1164 (line in Coconut source)
    "HashOperator.hs": r'''{-# LANGUAGE OverloadedLabels #-}

(#.) :: Int -> Int -> Int
x #. y = x + y

infixr 9 #.
''',  #1171 (line in Coconut source)
    "HaskellParser.hs": r'''import qualified Language.Haskell.Exts.Annotated as Parser
import qualified Language.Haskell.Exts.Annotated.Syntax as Syn
import qualified Language.Haskell.Exts.Extension as Ext

parse originalFileName input = Parser.parseModuleWithMode parseMode input
    where
      parseMode :: Parser.ParseMode
      parseMode = Parser.defaultParseMode { Parser.parseFilename = originalFileName
                                          , Parser.extensions =
                                              Ext.glasgowExts ++
                                              [Ext.ExplicitForall]
                                          }
main =
    do s <- readFile "Bug.hs"
       let x = parse "Bug.hs" s
       putStrLn (show x)
''',  #1188 (line in Coconut source)
    "HexPrec.hs": r'''module HexPrec where

(%%) :: Int -> Int -> Int
a %% b = 0

infixl 0x02 %%
''',  #1195 (line in Coconut source)
    "IfThenElseLayout.hs": r'''{-# LANGUAGE DoAndIfThenElse #-}
module IfThenElseLayout where

askCardsForExchange :: Hand -> IO [Card]
askCardsForExchange h = do
                         putStrLn "Wich card do you want to exchange? (Max. 3)"
                         response <- getLine
                         if length (readCards response) > 3 || not (all (flip elem h) h) then
                                 askCardsForExchange h
                         else
                                 return (readCards response)

''',  #1208 (line in Coconut source)
    "IllDataTypeDecl.hs": r'''{-# LANGUAGE TypeOperators #-}
module IllDataTypeDecl where

data (f :+: g) p = L
''',  #1213 (line in Coconut source)
    "ImplicitWhereBlocks.hs": r'''foo = x where x = 1
              z = 19


y = 2

''',  #1220 (line in Coconut source)
    "ImportQualifiedPost.hs": r'''{-# LANGUAGE ImportQualifiedPost #-}
module ImportQualifiedPost where

import Data.List qualified as L
''',  #1225 (line in Coconut source)
    "IndentedModule1.hs": r'''{-# LANGUAGE NamedFieldPuns #-}
 module Main where
main = putStr "foo"
''',  #1229 (line in Coconut source)
    "IndentedModule2.hs": r'''{-# LANGUAGE NamedFieldPuns #-}
{- -} module Main where
main = putStr "foo"
''',  #1233 (line in Coconut source)
    "IndentedTopLevelWhere.hs": r'''module IndentedTopLevelWhere where

 foo :: Int
 foo = 5 where

 bar :: Int
 bar = 3
''',  #1241 (line in Coconut source)
    "IndentedWhere.hs": r'''
f x = g
  where g :: Int
        g = 0
''',  #1246 (line in Coconut source)
    "IndentedWhereBlock.hs": r'''module Graph where

 countryLookUp :: String -> Graph -> Maybe Int
 countryLookUp country graph = indexOf country graph where

 indexOf :: String -> Graph -> Maybe Int
 indexOf _ Empty = Nothing
''',  #1254 (line in Coconut source)
    "InfixApp.hs": r'''f = -w/2

''',  #1257 (line in Coconut source)
    "InfixBang.hs": r'''{-# LANGUAGE BangPatterns #-}

(!) arr i = arr i
''',  #1261 (line in Coconut source)
    "InfixFunBind.hs": r'''left `first` _ = left
''',  #1263 (line in Coconut source)
    "InfixParser.hs": r'''module InfixParser where

type Parse a b = [a] -> [(b, [a])]

(<|>) :: Parse a b -> Parse a b -> Parse a b
(p1 <|> p2) i = p1 i ++ p2 i
''',  #1270 (line in Coconut source)
    "InfixTypeMinus.hs": r'''{-# LANGUAGE DataKinds, KindSignatures, TypeOperators, GADTs #-}
module Foo where

-- Test cases
data Vec (n :: Nat) where { VCons :: (m ~ (n-1)) => Double -> Vec m -> Vec n }
data Vec (n :: Nat) where { VCons :: ((n-1) ~ m) => Double -> Vec m -> Vec n }
data Vec (n :: Nat) where { VCons :: ((m+1) ~ n) => Double -> Vec m -> Vec n }
data Vec (n :: Nat) where { VCons :: (n ~ (m+1)) => Double -> Vec m -> Vec n }
''',  #1279 (line in Coconut source)
    "InjectiveTypeFamilies.hs": r'''{-# LANGUAGE DataKinds                 #-}
{-# LANGUAGE MultiParamTypeClasses     #-}
{-# LANGUAGE PolyKinds                 #-}
{-# LANGUAGE TypeFamilyDependencies     #-}
{-# LANGUAGE TypeFamilies     #-}
{-# LANGUAGE UndecidableInstances      #-}
{-# LANGUAGE ScopedTypeVariables       #-}
{-# LANGUAGE NoMonomorphismRestriction #-}

module T6018 where

import T6018a -- defines G, identical to F

type family F a b c = (result :: k) | result -> a b c
type instance F Int  Char Bool = Bool
type instance F Char Bool Int  = Int
type instance F Bool Int  Char = Char


type instance G Bool Int  Char = Char

type family I (a :: k) b (c :: k) = r | r -> a b
type instance I Int  Char Bool = Bool
type instance I Int  Char Int  = Bool
type instance I Bool Int  Int  = Int

-- this is injective - a type variable introduced in the LHS is not mentioned on
-- RHS but we don't claim injectivity in that argument.
type family J a (b :: k) = r | r -> a
type instance J Int b = Char

type MaybeSyn a = Maybe a
newtype MaybeNew a = MaybeNew (Maybe a)

-- make sure we look through type synonyms...
type family K a = r | r -> a
type instance K a = MaybeSyn a

-- .. but not newtypes
type family M a = r | r -> a
type instance M (Maybe a)    = MaybeSyn a
type instance M (MaybeNew a) = MaybeNew a

-- Closed type families

-- these are simple conversions from open type families. They should behave the
-- same
type family FClosed a b c = result | result -> a b c where
    FClosed Int  Char Bool = Bool
    FClosed Char Bool Int  = Int
    FClosed Bool Int  Char = Char

type family IClosed (a :: *) (b :: *) (c :: *) = r | r -> a b where
    IClosed Int  Char Bool = Bool
    IClosed Int  Char Int  = Bool
    IClosed Bool Int  Int  = Int

type family JClosed a (b :: k) = r | r -> a where
    JClosed Int b = Char

type family KClosed a = r | r -> a where
    KClosed a = MaybeSyn a

-- Here the last equation might return both Int and Char but we have to
-- recognize that it is not possible due to equation overlap
type family Bak a = r | r -> a where
     Bak Int  = Char
     Bak Char = Int
     Bak a    = a

-- This is similar, except that the last equation contains concrete type.  Since
-- it is overlapped it should be dropped with a warning
type family Foo a = r | r -> a where
    Foo Int  = Bool
    Foo Bool = Int
    Foo Bool = Bool

-- this one was tricky in the early implementation of injectivity.  Now it is
-- identical to the above but we still keep it as a regression test.
type family Bar a = r | r -> a where
    Bar Int  = Bool
    Bar Bool = Int
    Bar Bool = Char

-- Now let's use declared type families. All the below definitions should work

-- No ambiguity for any of the arguments - all are injective
f :: F a b c -> F a b c
f x = x

-- From 1st instance of F: a ~ Int, b ~ Char, c ~ Bool
fapp :: Bool
fapp = f True

-- now the closed variant of F
fc :: FClosed a b c -> FClosed a b c
fc x = x

fcapp :: Bool
fcapp = fc True

-- The last argument is not injective so it must be instantiated
i :: I a b Int -> I a b Int
i x = x

-- From 1st instance of I: a ~ Int, b ~ Char
iapp :: Bool
iapp = i True

-- again, closed variant of I
ic :: IClosed a b Int -> IClosed a b Int
ic x = x

icapp :: Bool
icapp = ic True

-- Now we have to test weird closed type families:
bak :: Bak a -> Bak a
bak x = x

bakapp1 :: Char
bakapp1 = bak 'c'

bakapp2 :: Double
bakapp2 = bak 1.0

bakapp3 :: ()
bakapp3 = bak ()

foo :: Foo a -> Foo a
foo x = x

fooapp1 :: Bool
fooapp1 = foo True

bar :: Bar a -> Bar a
bar x = x

barapp1 :: Bool
barapp1 = bar True

barapp2 :: Int
barapp2 = bar 1

-- Declarations below test more liberal RHSs of injectivity annotations:
-- permiting variables to appear in different order than the one in which they
-- were declared.
type family H a b = r | r -> b a
type family Hc a b = r | r -> b a where
  Hc a b = a b
class Hcl a b where
  type Ht a b = r | r -> b a

-- repeated tyvars in the RHS of injectivity annotation: no warnings or errors
-- (consistent with behaviour for functional dependencies)
type family Jx a b = r | r -> a a
type family Jcx a b = r | r -> a a where
  Jcx a b = a b
class Jcl a b where
  type Jt a b = r | r -> a a

type family Kx a b = r | r -> a b b
type family Kcx a b = r | r -> a b b where
  Kcx a b = a b
class Kcl a b where
  type Kt a b = r | r -> a b b

-- Declaring kind injectivity. Here we only claim that knowing the RHS
-- determines the LHS kind but not the type.
type family L (a :: k1) = (r :: k2) | r -> k1 where
    L 'True  = Int
    L 'False = Int
    L Maybe  = 3
    L IO     = 3

data KProxy (a :: *) = KProxy
type family KP (kproxy :: KProxy k) = r | r -> k
type instance KP ('KProxy :: KProxy Bool) = Int
type instance KP ('KProxy :: KProxy *)    = Char

kproxy_id :: KP ('KProxy :: KProxy k) -> KP ('KProxy :: KProxy k)
kproxy_id x = x

kproxy_id_use = kproxy_id 'a'

-- Now test some awkward cases from The Injectivity Paper.  All should be
-- accepted.
type family Gx a
type family Hx a
type family Gi a = r | r -> a
type instance Gi Int = Char
type family Hi a = r | r -> a

type family F2 a = r | r -> a
type instance F2 [a]       = [Gi a]
type instance F2 (Maybe a) = Hi a -> Int

type family F4 a = r | r -> a
type instance F4 [a]       = (Gx a, a,   a,    a)
type instance F4 (Maybe a) = (Hx a, a, Int, Bool)

type family G2 a b = r | r -> a b
type instance G2 a    Bool = (a, a)
type instance G2 Bool b    = (b, Bool)

type family G6 a = r | r -> a
type instance G6 [a]  = [Gi a]
type instance G6 Bool = Int

g6_id :: G6 a -> G6 a
g6_id x = x

g6_use :: [Char]
g6_use = g6_id "foo"

-- A sole exception to "bare variables in the RHS" rule
type family Id (a :: k) = (result :: k) | result -> a
type instance Id a = a

-- This makes sure that over-saturated type family applications at the top-level
-- are accepted.
type family IdProxy (a :: k) b = r | r -> a
type instance IdProxy a b = (Id a) b

-- make sure we look through type synonyms properly
type IdSyn a = Id a
type family IdProxySyn (a :: k) b = r | r -> a
type instance IdProxySyn a b = (IdSyn a) b

-- this has bare variable in the RHS but all LHS varaiables are also bare so it
-- should be accepted
type family Fa (a :: k) (b :: k) = (r :: k2) | r -> k
type instance Fa a b = a

-- Taken from #9587. This exposed a bug in the solver.
type family Arr (repr :: * -> *) (a :: *) (b :: *) = (r :: *) | r -> repr a b

class ESymantics repr where
    int :: Int  -> repr Int
    add :: repr Int  -> repr Int -> repr Int

    lam :: (repr a -> repr b) -> repr (Arr repr a b)
    app :: repr (Arr repr a b) -> repr a -> repr b

te4 = let c3 = lam (\f -> lam (\x -> f `app` (f `app` (f `app` x))))
      in (c3 `app` (lam (\x -> x `add` int 14))) `app` (int 0)

-- This used to fail during development
class Manifold' a where
    type Base  a = r | r -> a
    project :: a -> Base a
    unproject :: Base a -> a

id' :: forall a. ( Manifold' a ) => Base a -> Base a
id' = project . unproject
''',  #1535 (line in Coconut source)
    "InlineConlike.hs": r'''{-# INLINE CONLIKE size #-}
size :: Int
size = 64
''',  #1539 (line in Coconut source)
    "InstanceSigs.hs": r'''{-# LANGUAGE ScopedTypeVariables #-}
{-# LANGUAGE InstanceSigs #-}
{-# LANGUAGE TypeFamilies #-}

instance SupportsDelta (Map k v) where
  type Delta (Map k v) = Map k v

  mkDelta :: Map k v -> Map k v -> Delta (Map k v)
  mkDelta = undefined
''',  #1549 (line in Coconut source)
    "LambdaCase.hs": r'''{-# LANGUAGE LambdaCase #-}
module LambdaCase where

foo = \case
        Nothing -> e1
        Just e2 -> e2

bar = \    case { _ -> True }
''',  #1558 (line in Coconut source)
    "LanguagePragma.hs": r'''{-# LANGUAGE
RecordWildCards
 #-}
main = print "hello"
''',  #1563 (line in Coconut source)
    "Lib.hs": r'''{-# LANGUAGE UnboxedSums, MagicHash #-}

module Lib (flip, getInt) where

import GHC.Exts
import Prelude (Int)

{-# NOINLINE flip #-}
flip :: (# Int | Int# #) -> (# Int# | Int #)
flip (# i | #) = (# | i #)
flip (# | i #) = (# i | #)

{-# NOINLINE getInt #-}
getInt :: (# Int# | Int #) -> Int
getInt (# i | #) = I# i
getInt (# | i #) = i

''',  #1581 (line in Coconut source)
    "LineOptionsPragma.hs": r'''{-# OPTIONS #-}
{-# LINE 49 "src/Language/C/Parser/Lexer.x" #-}
module Fail where
''',  #1585 (line in Coconut source)
    "List2.hs": ''.join([  #1586 (line in Coconut source)
        '{-# LANGUAGE TypeFamilyDependencies #-}\n',  #1587 (line in Coconut source)
        '{-# LANGUAGE PatternSynonyms #-}\n',  #1588 (line in Coconut source)
        '{-# LANGUAGE ConstraintKinds #-}\n',  #1589 (line in Coconut source)
        '{-# LANGUAGE RankNTypes #-}\n',  #1590 (line in Coconut source)
        '{-# LANGUAGE StandaloneDeriving #-}\n',  #1591 (line in Coconut source)
        '{-# LANGUAGE FlexibleInstances #-}\n',  #1592 (line in Coconut source)
        '{-# LANGUAGE FunctionalDependencies #-}\n',  #1593 (line in Coconut source)
        '{-# LANGUAGE UndecidableInstances #-}\n',  #1594 (line in Coconut source)
        '{-# LANGUAGE TypeFamilies #-}\n',  #1595 (line in Coconut source)
        '{-# LANGUAGE LambdaCase #-}\n',  #1596 (line in Coconut source)
        '{-# LANGUAGE TypeOperators #-}\n',  #1597 (line in Coconut source)
        '{-# LANGUAGE KindSignatures #-}\n',  #1598 (line in Coconut source)
        '{-# LANGUAGE DataKinds #-}\n',  #1599 (line in Coconut source)
        '{-# LANGUAGE PolyKinds #-}\n',  #1600 (line in Coconut source)
        '{-# LANGUAGE GADTs #-}\n',  #1601 (line in Coconut source)
        '-----------------------------------------------------------------------------\n',  #1602 (line in Coconut source)
        '-- |\n',  #1603 (line in Coconut source)
        '-- Module      :  Type.Family.List\n',  #1604 (line in Coconut source)
        '-- Copyright   :  Copyright (C) 2015 Kyle Carter\n',  #1605 (line in Coconut source)
        '-- License     :  BSD3\n',  #1606 (line in Coconut source)
        '--\n',  #1607 (line in Coconut source)
        '-- Maintainer  :  Kyle Carter <kylcarte@indiana.edu>\n',  #1608 (line in Coconut source)
        '-- Stability   :  experimental\n',  #1609 (line in Coconut source)
        '-- Portability :  RankNTypes\n',  #1610 (line in Coconut source)
        '--\n',  #1611 (line in Coconut source)
        '-- Convenient aliases and type families for working with\n',  #1612 (line in Coconut source)
        '-- type-level lists.\n',  #1613 (line in Coconut source)
        '----------------------------------------------------------------------------\n',  #1614 (line in Coconut source)
        '\n',  #1615 (line in Coconut source)
        'module Type.Family.List where\n',  #1616 (line in Coconut source)
        '\n',  #1617 (line in Coconut source)
        "type \xd8    = '[]\n",  #1618 (line in Coconut source)
        "type (:<) = '(:)\n",  #1619 (line in Coconut source)
        'infixr 5 :<\n',  #1620 (line in Coconut source)
        '\n']),  #1621 (line in Coconut source)
    "MagicHashN.hs": r'''{-# LANGUAGE MagicHash #-}
module MagicHashN where

a# = 1
b## = 2
c### = 3
main = print (a#, b##, c###)
''',  #1630 (line in Coconut source)
    "MagicHashUnboxedTuples.hs": r'''{-# LANGUAGE MagicHash, UnboxedTuples #-}
module MagicHashUnboxedTuples where

f (#x, y #) = (# a#, b #) where
  a# = a#
  b = b
''',  #1637 (line in Coconut source)
    "MinimalPragma.hs": r'''class Eq a where
     (==) :: a -> a -> Bool
     (/=) :: a -> a -> Bool
     x == y = not (x /= y)
     x /= y = not (x == y)
     {-# MINIMAL (==) | (/=) #-}

''',  #1645 (line in Coconut source)
    "MultiCtxt.hs": r'''{-# LANGUAGE RankNTypes #-}

module MultiCtxt where

multipleCtx :: Eq a => (Show a => a)
multipleCtx = undefined
''',  #1652 (line in Coconut source)
    "MultiLinePragma.hs": r'''{-# OPTIONS_GHC
    -a
    -a
    -a
    -a
    -a
    -a
    -a
    -a
    -a
    -a
    -a #-}
main :: IO ()
main = dat
''',  #1667 (line in Coconut source)
    "MultiParam.hs": r'''module MultiParam where

foo :: MonadError e m => e -> m ()
foo = undefined
''',  #1672 (line in Coconut source)
    "MultiWayIf.hs": r'''{-# LANGUAGE MultiWayIf #-}
module MultiWayIf where

foo = if | test1 -> e1
         | test2 witharg -> e2
         | otherwise -> def

bar = if { | test1 -> if { | test2 -> e1
                           | test3 -> e2 }
           | test4 -> e3
         }

-- taken from GHC's test suite
x  = 10
x1 = if | x < 10 -> "< 10" | otherwise -> ""
x2 = if | x < 10 -> "< 10"
        | otherwise -> ""
x3 = if | x < 10 -> "< 10"
        | otherwise -> ""
x4 = if | True -> "yes"
x5 = if | True -> if | False -> 1 | True -> 2

x6 = if | x < 10 -> if | True -> "yes"
                       | False -> "no"
        | otherwise -> "maybe"

x7 = (if | True -> 0)

-- issue #98
spam = if | () <- () -> ()
''',  #1703 (line in Coconut source)
    "NPlusK.hs": r'''{-# LANGUAGE NPlusKPatterns #-}

f (n+3) = n
''',  #1707 (line in Coconut source)
    "NegPrimWordLiteral.hs": r'''{-# LANGUAGE MagicHash #-}
dummyWord = W# (-0x8000000000000000##)
''',  #1710 (line in Coconut source)
    "NegativePatterns.hs": r'''f 1 = -1
f (-1) = 1
f ( - 2) = 2
f (  -  3) = 3

data Z a = Higher a a | Same a a | Lower a a

infixr 7 `Higher`
infixr 6 `Same`
infixr 5 `Lower`

g :: Z Int -> ()
g (   -1 `Higher`  x) = ()
g (  -  2 `Same`   x) = ()
g ( -    3 `Lower` x) = ()
''',  #1726 (line in Coconut source)
    "NestedAsPat.hs": r'''module NestedAsPat where

nestedAsPat [x@(Just _)] = undefined
''',  #1730 (line in Coconut source)
    "NoStartNumIdents.hs": r'''1a = ()
''',  #1732 (line in Coconut source)
    "NonDecreasing.hs": r'''module NonDecreasing where

-- This should not work unless NondecreasingIndentation is
-- on (which is is by default in GHC)
main = do
  print 16
  do
  print 17
  print 18
''',  #1742 (line in Coconut source)
    "Nounpack2.hs": r'''

data Foo = Foo {-# NOUNPACK #-} Int
''',  #1746 (line in Coconut source)
    "OptionsPragma.hs": r'''{-# OPTIONS -fno-warn-orphans #-}

''',  #1749 (line in Coconut source)
    "Overlapable.hs": r'''instance {-# OVERLAP #-} C a

instance {-# NO_OVERLAP #-} C a

instance {-# INCOHERENT #-} C a

''',  #1756 (line in Coconut source)
    "Overlapping.hs": r'''{-# LANGUAGE FlexibleInstances     #-}
{-# LANGUAGE MultiParamTypeClasses #-}

module Overlapping where

class C a b where
  f :: a -> b -> Bool

instance C a b where
  f _ _ = False

instance {-# OVERLAPPING #-} C a a where
  f _ _ = True

instance {-# OVERLAPS #-} C a a where
  f _ _ = True

instance {-# OVERLAPPABLE #-} C a a where
  f _ _ = True

-- >>> f 'a' 'b'
-- True
--
-- >>> f 'a' "starfish"
-- False
''',  #1782 (line in Coconut source)
    "OverloadedLabels.hs": r'''-- Basic tests of overloaded labels

{-# LANGUAGE OverloadedLabels
           , DataKinds
           , FlexibleContexts
           , FlexibleInstances
           , MultiParamTypeClasses
           , NoMonomorphismRestriction
  #-}

import GHC.OverloadedLabels

instance IsLabel "true" Bool where
  fromLabel _ = True

instance IsLabel "_False1'" Bool where
  fromLabel _ = False

a :: IsLabel "true" t => t
a = #true

b = #_False1'

c :: Bool
c = #true

main = do print (a :: Bool)
          print (b :: Bool)
          print c
''',  #1812 (line in Coconut source)
    "PackageImports.hs": r'''{-# LANGUAGE PackageImports #-}
module PackageImports where

import "wibble" PackageImports.Default
import "wibble" PackageImports.Builtin.All
''',  #1818 (line in Coconut source)
    "PackageImportsMissing.hs": r'''module PackageImportsMissing where

import "wibble" PackageImports.Default
import "wibble" PackageImports.Builtin.All
''',  #1823 (line in Coconut source)
    "ParallelArrays.hs": r'''{-# LANGUAGE ParallelArrays #-}

dotp_double :: [:Double:] -> [:Double:] -> Double
dotp_double xs ys = sumP [:x * y | x <- xs | y <- ys:]


''',  #1830 (line in Coconut source)
    "ParallelArrays2.hs": r'''-- Should fail without extensions.
dotp_double :: [:Double:] -> [:Double:] -> Double
dotp_double xs ys = sumP [:x * y | x <- xs | y <- ys:]

''',  #1835 (line in Coconut source)
    "ParallelListComp.hs": r'''{-# LANGUAGE ParallelListComp #-}

f xs ys zs = [ (x,y,z) | x <- xs | y <- ys, y > 2 | z <- zs ]
''',  #1839 (line in Coconut source)
    "ParenFunBind.hs": r'''module ParenFunBind where

(foo x) y = x + y
''',  #1843 (line in Coconut source)
    "PartialSignatures.hs": ''.join([  #1844 (line in Coconut source)
        '{-# LANGUAGE GADTs, NamedWildCards, ScopedTypeVariables #-}\n',  #1845 (line in Coconut source)
        '\n',  #1846 (line in Coconut source)
        'bar :: Int -> _ Int\n',  #1847 (line in Coconut source)
        'bar x = Foo True () x\n',  #1848 (line in Coconut source)
        '\n',  #1849 (line in Coconut source)
        '\n',  #1850 (line in Coconut source)
        'addAndOr1 :: _\n',  #1851 (line in Coconut source)
        'addAndOr1 (a, b) (c, d) = (a `plus` d, b || c)\n',  #1852 (line in Coconut source)
        '  where plus :: Int -> Int -> Int\n',  #1853 (line in Coconut source)
        '        x `plus` y = x + y\n',  #1854 (line in Coconut source)
        '\n',  #1855 (line in Coconut source)
        '\n',  #1856 (line in Coconut source)
        'addAndOr2 :: _ -> _\n',  #1857 (line in Coconut source)
        'addAndOr2 (a, b) (c, d) = (a `plus` d, b || c)\n',  #1858 (line in Coconut source)
        '  where plus :: Int -> Int -> Int\n',  #1859 (line in Coconut source)
        '        x `plus` y = x + y\n',  #1860 (line in Coconut source)
        '\n',  #1861 (line in Coconut source)
        '\n',  #1862 (line in Coconut source)
        'addAndOr3 :: _ -> _ -> _\n',  #1863 (line in Coconut source)
        'addAndOr3 (a, b) (c, d) = (a `plus` d, b || c)\n',  #1864 (line in Coconut source)
        '  where plus :: Int -> Int -> Int\n',  #1865 (line in Coconut source)
        '        x `plus` y = x + y\n',  #1866 (line in Coconut source)
        '\n',  #1867 (line in Coconut source)
        '\n',  #1868 (line in Coconut source)
        'addAndOr4 :: (_ _ _) -> (_ _ _) -> (_ _ _)\n',  #1869 (line in Coconut source)
        'addAndOr4 (a, b) (c, d) = (a `plus` d, b || c)\n',  #1870 (line in Coconut source)
        '  where plus :: Int -> Int -> Int\n',  #1871 (line in Coconut source)
        '        x `plus` y = x + y\n',  #1872 (line in Coconut source)
        '\n',  #1873 (line in Coconut source)
        '\n',  #1874 (line in Coconut source)
        'addAndOr5 :: (_, _) -> (_, _) -> (_, _)\n',  #1875 (line in Coconut source)
        'addAndOr5 (a, b) (c, d) = (a `plus` d, b || c)\n',  #1876 (line in Coconut source)
        '  where plus :: Int -> Int -> Int\n',  #1877 (line in Coconut source)
        '        x `plus` y = x + y\n',  #1878 (line in Coconut source)
        '\n',  #1879 (line in Coconut source)
        '\n',  #1880 (line in Coconut source)
        'addAndOr6 :: (Int, _) -> (Bool, _) -> (_ Int Bool)\n',  #1881 (line in Coconut source)
        'addAndOr6 (a, b) (c, d) = (a `plus` d, b || c)\n',  #1882 (line in Coconut source)
        '  where plus :: Int -> Int -> Int\n',  #1883 (line in Coconut source)
        '        x `plus` y = x + y\n',  #1884 (line in Coconut source)
        '\n',  #1885 (line in Coconut source)
        '\n',  #1886 (line in Coconut source)
        'bar :: _ -> _\n',  #1887 (line in Coconut source)
        'bar x = not x\n',  #1888 (line in Coconut source)
        '\n',  #1889 (line in Coconut source)
        '\n',  #1890 (line in Coconut source)
        'alpha :: _\n',  #1891 (line in Coconut source)
        'alpha = 3\n',  #1892 (line in Coconut source)
        '\n',  #1893 (line in Coconut source)
        '\n',  #1894 (line in Coconut source)
        'bravo :: _ => _\n',  #1895 (line in Coconut source)
        'bravo = 3\n',  #1896 (line in Coconut source)
        '\n',  #1897 (line in Coconut source)
        '\n',  #1898 (line in Coconut source)
        'bravo :: _ => _\n',  #1899 (line in Coconut source)
        'bravo = 3\n',  #1900 (line in Coconut source)
        '\n',  #1901 (line in Coconut source)
        'barry :: _a -> (_b _a, _b _)\n',  #1902 (line in Coconut source)
        'barry x = (Left "x", Right x)\n',  #1903 (line in Coconut source)
        '\n',  #1904 (line in Coconut source)
        'foo :: a ~ Bool => (a, _)\n',  #1905 (line in Coconut source)
        'foo = (True, False)\n',  #1906 (line in Coconut source)
        '\n',  #1907 (line in Coconut source)
        '\n',  #1908 (line in Coconut source)
        'every :: _ -> _ -> Bool\n',  #1909 (line in Coconut source)
        'every _ [] = True\n',  #1910 (line in Coconut source)
        'every p (x:xs) = p x && every p xs\n',  #1911 (line in Coconut source)
        '\n',  #1912 (line in Coconut source)
        'every :: (_a -> Bool) -> [_a] -> Bool\n',  #1913 (line in Coconut source)
        'every _ [] = True\n',  #1914 (line in Coconut source)
        'every p (x:xs) = p x && every p xs\n',  #1915 (line in Coconut source)
        '\n',  #1916 (line in Coconut source)
        '\n',  #1917 (line in Coconut source)
        'bar :: Bool -> Bool\n',  #1918 (line in Coconut source)
        'bar x = (x :: _)\n',  #1919 (line in Coconut source)
        '\n',  #1920 (line in Coconut source)
        'bar :: _a -> _a\n',  #1921 (line in Coconut source)
        'bar True  = (False :: _a)\n',  #1922 (line in Coconut source)
        'bar False = (True :: _a)\n',  #1923 (line in Coconut source)
        '\n',  #1924 (line in Coconut source)
        '\n',  #1925 (line in Coconut source)
        'arbitCs1 :: _ => a -> String\n',  #1926 (line in Coconut source)
        'arbitCs1 x = show (succ x) ++ show (x == x)\n',  #1927 (line in Coconut source)
        '\n',  #1928 (line in Coconut source)
        'arbitCs2 :: (Show a, _) => a -> String\n',  #1929 (line in Coconut source)
        'arbitCs2 x = arbitCs1 x\n',  #1930 (line in Coconut source)
        '\n',  #1931 (line in Coconut source)
        'arbitCs3 :: (Show a, Enum a, _) => a -> String\n',  #1932 (line in Coconut source)
        'arbitCs3 x = arbitCs1 x\n',  #1933 (line in Coconut source)
        '\n',  #1934 (line in Coconut source)
        'arbitCs4 :: (Eq a, _) => a -> String\n',  #1935 (line in Coconut source)
        'arbitCs4 x = arbitCs1 x\n',  #1936 (line in Coconut source)
        '\n',  #1937 (line in Coconut source)
        'arbitCs5 :: (Eq a, Enum a, Show a, _) => a -> String\n',  #1938 (line in Coconut source)
        'arbitCs5 x = arbitCs1 x\n',  #1939 (line in Coconut source)
        '\n',  #1940 (line in Coconut source)
        '\n',  #1941 (line in Coconut source)
        'foo :: _ => String\n',  #1942 (line in Coconut source)
        'foo = "x"\n',  #1943 (line in Coconut source)
        '\n',  #1944 (line in Coconut source)
        '-- No extra constraints\n',  #1945 (line in Coconut source)
        '\n',  #1946 (line in Coconut source)
        '\n',  #1947 (line in Coconut source)
        '\n',  #1948 (line in Coconut source)
        'foo :: _ => a\n',  #1949 (line in Coconut source)
        'foo = 3\n',  #1950 (line in Coconut source)
        '\n',  #1951 (line in Coconut source)
        '\n',  #1952 (line in Coconut source)
        'foo :: _ => a\n',  #1953 (line in Coconut source)
        'foo = 3\n',  #1954 (line in Coconut source)
        '\n',  #1955 (line in Coconut source)
        'fall :: forall a . _ -> a\n',  #1956 (line in Coconut source)
        'fall v = v\n',  #1957 (line in Coconut source)
        '\n',  #1958 (line in Coconut source)
        'bar :: _a -> _a\n',  #1959 (line in Coconut source)
        'bar x = not x\n',  #1960 (line in Coconut source)
        '\n',  #1961 (line in Coconut source)
        'foo :: (forall a. [a] -> [a]) -> _\n',  #1962 (line in Coconut source)
        "foo x = (x [True, False], x ['a', 'b'])\n",  #1963 (line in Coconut source)
        '\n',  #1964 (line in Coconut source)
        'foo :: (forall a. [a] -> [a]) -> (_, _ _)\n',  #1965 (line in Coconut source)
        "foo x = (x [True, False], x ['a', 'b'])\n",  #1966 (line in Coconut source)
        '\n',  #1967 (line in Coconut source)
        '\n',  #1968 (line in Coconut source)
        'monoLoc :: forall a. a -> ((a, String), (a, _))\n',  #1969 (line in Coconut source)
        'monoLoc x = (g True , g False)\n',  #1970 (line in Coconut source)
        '  where\n',  #1971 (line in Coconut source)
        '    g :: t -> (a, String)\n',  #1972 (line in Coconut source)
        '    g _ = (x, "foo")\n',  #1973 (line in Coconut source)
        '\n',  #1974 (line in Coconut source)
        '-- Test case for (fixed) bug that previously generated the following error message:\n',  #1975 (line in Coconut source)
        '\n',  #1976 (line in Coconut source)
        '-- LocalDefinitionBug.hs:9:16:\n',  #1977 (line in Coconut source)
        '--     GHC internal error: \u2018a\u2019 is not in scope during type checking, but it passed the renamer\n',  #1978 (line in Coconut source)
        '--     tcl_env of environment: [alA :-> Type variable \u2018_\u2019 = _,\n',  #1979 (line in Coconut source)
        '--                              alC :-> Identifier[x::a, <NotTopLevel>],\n',  #1980 (line in Coconut source)
        '--                              alE :-> Type variable \u2018t\u2019 = t,\n',  #1981 (line in Coconut source)
        '--                              rjF :-> Identifier[monoLoc::a\n',  #1982 (line in Coconut source)
        '--                                                          -> ((a, String), (a, _)), <NotTopLevel>]]\n',  #1983 (line in Coconut source)
        '--     In the type signature for \u2018g\u2019: g :: t -> (a, String)\n',  #1984 (line in Coconut source)
        '--     In an equation for \u2018monoLoc\u2019:\n',  #1985 (line in Coconut source)
        '--         monoLoc x\n',  #1986 (line in Coconut source)
        '--           = (g True, g False)\n',  #1987 (line in Coconut source)
        '--           where\n',  #1988 (line in Coconut source)
        '--               g :: t -> (a, String)\n',  #1989 (line in Coconut source)
        '--               g _ = (x, "foo")\n',  #1990 (line in Coconut source)
        '\n',  #1991 (line in Coconut source)
        '\n',  #1992 (line in Coconut source)
        '-- Fixed by using tcExtendTyVarEnv2 instead of tcExtendTyVarEnv\n',  #1993 (line in Coconut source)
        '\n',  #1994 (line in Coconut source)
        'data NukeMonad a b c\n',  #1995 (line in Coconut source)
        '\n',  #1996 (line in Coconut source)
        'instance Functor (NukeMonad a b) where\n',  #1997 (line in Coconut source)
        '  fmap = undefined\n',  #1998 (line in Coconut source)
        '\n',  #1999 (line in Coconut source)
        'instance Applicative (NukeMonad a b) where\n',  #2000 (line in Coconut source)
        '  pure = undefined\n',  #2001 (line in Coconut source)
        '  (<*>) = undefined\n',  #2002 (line in Coconut source)
        '\n',  #2003 (line in Coconut source)
        'instance Monad (NukeMonad a b) where\n',  #2004 (line in Coconut source)
        '  return = undefined\n',  #2005 (line in Coconut source)
        '  (>>=) = undefined\n',  #2006 (line in Coconut source)
        '\n',  #2007 (line in Coconut source)
        '\n',  #2008 (line in Coconut source)
        'isMeltdown :: NukeMonad param1 param2 Bool\n',  #2009 (line in Coconut source)
        'isMeltdown = undefined\n',  #2010 (line in Coconut source)
        '\n',  #2011 (line in Coconut source)
        'unlessMeltdown :: _nm () ->  _nm ()\n',  #2012 (line in Coconut source)
        'unlessMeltdown c = do m <- isMeltdown\n',  #2013 (line in Coconut source)
        '                      if m then return () else c\n',  #2014 (line in Coconut source)
        '\n',  #2015 (line in Coconut source)
        '\n',  #2016 (line in Coconut source)
        '\n',  #2017 (line in Coconut source)
        'monoLoc :: forall a. a -> ((a, String), (a, String))\n',  #2018 (line in Coconut source)
        "monoLoc x = (g True , g 'v')\n",  #2019 (line in Coconut source)
        '  where\n',  #2020 (line in Coconut source)
        '    -- g :: b -> (a, String) -- #1\n',  #2021 (line in Coconut source)
        '    g :: b -> (a, _) -- #2\n',  #2022 (line in Coconut source)
        '    g y = (x, "foo")\n',  #2023 (line in Coconut source)
        '\n',  #2024 (line in Coconut source)
        '-- For #2, we should infer the same type as in #1.\n',  #2025 (line in Coconut source)
        '\n',  #2026 (line in Coconut source)
        'foo :: (_a, b) -> (a, _b)\n',  #2027 (line in Coconut source)
        'foo (x, y) = (x, y)\n',  #2028 (line in Coconut source)
        '\n',  #2029 (line in Coconut source)
        '\n',  #2030 (line in Coconut source)
        'f :: (_) => a -> a -> Bool\n',  #2031 (line in Coconut source)
        'f x y = x == y\n',  #2032 (line in Coconut source)
        '\n',  #2033 (line in Coconut source)
        '\n',  #2034 (line in Coconut source)
        'foo :: _\n',  #2035 (line in Coconut source)
        'Just foo = Just id\n',  #2036 (line in Coconut source)
        '\n',  #2037 (line in Coconut source)
        '\n',  #2038 (line in Coconut source)
        'foo :: Bool -> _\n',  #2039 (line in Coconut source)
        'Just foo = Just id\n',  #2040 (line in Coconut source)
        '\n',  #2041 (line in Coconut source)
        'bar :: Bool -> Bool\n',  #2042 (line in Coconut source)
        'bar (x :: _) = True\n',  #2043 (line in Coconut source)
        '\n',  #2044 (line in Coconut source)
        '\n',  #2045 (line in Coconut source)
        'orr :: a -> a -> a\n',  #2046 (line in Coconut source)
        'orr = undefined\n',  #2047 (line in Coconut source)
        '\n',  #2048 (line in Coconut source)
        'g :: _\n',  #2049 (line in Coconut source)
        'g = f `orr` True\n',  #2050 (line in Coconut source)
        '\n',  #2051 (line in Coconut source)
        'f :: _\n',  #2052 (line in Coconut source)
        'f = g\n',  #2053 (line in Coconut source)
        '\n',  #2054 (line in Coconut source)
        '\n',  #2055 (line in Coconut source)
        'test3 :: _\n',  #2056 (line in Coconut source)
        'test3 x = const (let x :: _b\n',  #2057 (line in Coconut source)
        '                     x = True in False) $\n',  #2058 (line in Coconut source)
        '          const (let x :: _b\n',  #2059 (line in Coconut source)
        "                     x = 'a' in True) $\n",  #2060 (line in Coconut source)
        '          not x\n',  #2061 (line in Coconut source)
        '\n',  #2062 (line in Coconut source)
        '\n',  #2063 (line in Coconut source)
        "-- The named wildcards aren't scoped as the ScopedTypeVariables extension\n",  #2064 (line in Coconut source)
        "-- isn't enabled, of which the behaviour is copied. Thus, the _a annotation of\n",  #2065 (line in Coconut source)
        "-- x, which must be Bool, isn't the same as the _a in g, which is now\n",  #2066 (line in Coconut source)
        '-- generalised over.\n',  #2067 (line in Coconut source)
        'foo :: _a -> _\n',  #2068 (line in Coconut source)
        'foo x = let v = not x\n',  #2069 (line in Coconut source)
        '            g :: _a -> _a\n',  #2070 (line in Coconut source)
        '            g x = x\n',  #2071 (line in Coconut source)
        "        in (g 'x')\n",  #2072 (line in Coconut source)
        '\n',  #2073 (line in Coconut source)
        'showTwo :: Show _a => _a -> String\n',  #2074 (line in Coconut source)
        'showTwo x = show x\n',  #2075 (line in Coconut source)
        '\n',  #2076 (line in Coconut source)
        '\n',  #2077 (line in Coconut source)
        'bar :: _ -> Bool\n',  #2078 (line in Coconut source)
        'bar _ = True\n',  #2079 (line in Coconut source)
        '\n',  #2080 (line in Coconut source)
        '\n',  #2081 (line in Coconut source)
        'data GenParser tok st a = GenParser tok st a\n',  #2082 (line in Coconut source)
        '\n',  #2083 (line in Coconut source)
        "skipMany' :: GenParser tok st a -> GenParser tok st ()\n",  #2084 (line in Coconut source)
        "skipMany' = undefined\n",  #2085 (line in Coconut source)
        '\n',  #2086 (line in Coconut source)
        'skipMany :: _ -> _ ()\n',  #2087 (line in Coconut source)
        "skipMany = skipMany'\n",  #2088 (line in Coconut source)
        '\n',  #2089 (line in Coconut source)
        'somethingShowable :: Show _x => _x -> _\n',  #2090 (line in Coconut source)
        'somethingShowable x = show (not x)\n',  #2091 (line in Coconut source)
        '-- Inferred type: Bool -> String\n',  #2092 (line in Coconut source)
        '\n',  #2093 (line in Coconut source)
        '\n',  #2094 (line in Coconut source)
        'data I a = I a\n',  #2095 (line in Coconut source)
        'instance Functor I where\n',  #2096 (line in Coconut source)
        '    fmap f (I a) = I (f a)\n',  #2097 (line in Coconut source)
        '\n',  #2098 (line in Coconut source)
        'newtype B t a = B a\n',  #2099 (line in Coconut source)
        'instance Functor (B t) where\n',  #2100 (line in Coconut source)
        '    fmap f (B a) = B (f a)\n',  #2101 (line in Coconut source)
        '\n',  #2102 (line in Coconut source)
        'newtype H f = H (f ())\n',  #2103 (line in Coconut source)
        '\n',  #2104 (line in Coconut source)
        'h1 :: _ => _\n',  #2105 (line in Coconut source)
        '-- h :: Functor m => (a -> b) -> m a -> H m\n',  #2106 (line in Coconut source)
        'h1 f b = (H . fmap (const ())) (fmap f b)\n',  #2107 (line in Coconut source)
        '\n',  #2108 (line in Coconut source)
        'h2 :: _\n',  #2109 (line in Coconut source)
        '-- h2 :: Functor m => (a -> b) -> m a -> H m\n',  #2110 (line in Coconut source)
        'h2 f b = (H . fmap (const ())) (fmap f b)\n',  #2111 (line in Coconut source)
        '\n',  #2112 (line in Coconut source)
        'app1 :: H (B t)\n',  #2113 (line in Coconut source)
        'app1 = h1 (H . I) (B ())\n',  #2114 (line in Coconut source)
        '\n',  #2115 (line in Coconut source)
        'app2 :: H (B t)\n',  #2116 (line in Coconut source)
        'app2 = h2 (H . I) (B ())\n',  #2117 (line in Coconut source)
        '\n',  #2118 (line in Coconut source)
        '\n',  #2119 (line in Coconut source)
        'foo f = g\n',  #2120 (line in Coconut source)
        '  where g r = x\n',  #2121 (line in Coconut source)
        '          where x :: _\n',  #2122 (line in Coconut source)
        '                x = r\n',  #2123 (line in Coconut source)
        '\n',  #2124 (line in Coconut source)
        '\n',  #2125 (line in Coconut source)
        'unc :: (_ -> _ -> _) -> (_, _) -> _\n',  #2126 (line in Coconut source)
        'unc = uncurry\n',  #2127 (line in Coconut source)
        '\n',  #2128 (line in Coconut source)
        'unc :: (_a -> _b -> _c) -> (_a, _b) -> _c\n',  #2129 (line in Coconut source)
        'unc = uncurry\n',  #2130 (line in Coconut source)
        '\n',  #2131 (line in Coconut source)
        '\n',  #2132 (line in Coconut source)
        'foo :: (Show _a, _) => _a -> _\n',  #2133 (line in Coconut source)
        'foo x = show (succ x)\n',  #2134 (line in Coconut source)
        '\n',  #2135 (line in Coconut source)
        'bar :: _ -> _ -> _\n',  #2136 (line in Coconut source)
        'bar x y = y x\n']),  #2137 (line in Coconut source)
    "PatSynFix.hs": r'''{-# LANGUAGE PatternSynonyms #-}
pattern A <- (True, True) where A = (not $ False && True, True)
exp = not $ False && True
''',  #2142 (line in Coconut source)
    "PatternSplice.hs": r'''{-# LANGUAGE TemplateHaskell #-}
module PatternSpliceTest where

foo :: Int -> Bool
foo $( [p| 42 |] ) = True
foo _              = False
''',  #2149 (line in Coconut source)
    "PatternSynonymImport.hs": r'''{-# LANGUAGE PatternSynonyms #-}

module Main (pattern Foo, pattern (:>)) where

import Foo (pattern Foo, pattern (:>))
''',  #2155 (line in Coconut source)
    "PatternSynonymSignatures.hs": r'''{-# LANGUAGE PatternSynonyms #-}


pattern Syn :: Typ

pattern Syn :: () => () => Typ

pattern Syn :: Show a => Show b => Typ

pattern Syn :: Show b => Typ

pattern Syn :: Show b => () => Typ

pattern Syn :: () => Show b => Typ

''',  #2171 (line in Coconut source)
    "PatternSynonyms.hs": r'''{-# LANGUAGE PatternSynonyms #-}

pattern A = Nothing

pattern B a = Just a

pattern a :+: b = (a,b)

pattern Tuple a b = (a,b)

pattern    A = Nothing

pattern B a    = Just a

pattern a :+: b =     (a,b)

''',  #2188 (line in Coconut source)
    "PatternSynonyms2.hs": r'''{-# LANGUAGE PatternSynonyms, ScopedTypeVariables, KindSignatures  #-}
module Foo (pattern Single) where



pattern Single x <- [x]
  where Single 4 = [x]
        Single 5 = [x]

pattern Double x = [x]





single :: [a] -> Maybe a
single (Single x) = Just x
single _ = Nothing
''',  #2207 (line in Coconut source)
    "PatternSynonyms3.hs": r'''{-# LANGUAGE PatternSynonyms, BangPatterns, PolyKinds, DataKinds, GADTs,
 FlexibleContexts, ViewPatterns #-}
{-# LANGUAGE ExplicitForAll #-}

pattern Single x <- [x]


single :: [a] -> Maybe a
single (Single x) = Just x
single _ = Nothing

pattern Single :: a -> [a]
pattern Single x = [x]


pattern Single :: () => (Show a) => a -> [a]
pattern Single x = [x]

f :: (Show a) => [a] -> a
f (Single x) = x

pattern SinglePair :: (a, a) -> [(a, a)]
pattern SinglePair x = [x]

f :: (Show a) => [(a, a)] -> String
f (SinglePair x) = show x

pattern Q = D

pattern C :: a -> X Maybe (Maybe a)
pattern C x = Y (Just x)


pattern Syn :: forall a b c    . () => () => Int

pattern C :: (Show (a, Bool)) => a -> X Maybe (Maybe (a, Bool))
pattern C x = Y (Just (x, True))

pattern P :: T Bool b
pattern P <- MkT True

pattern D :: a -> T (Maybe a) Bool
pattern D x = MkT (Just x)


pattern P a b = Just (a, b)

pattern Single x = [x]

pattern a :+: b = (a, b)


pattern P x <- MkT 42 x


pattern P x y <- MkT x y

pattern P x <- MkT (f -> True) x

data T where
    MkT :: b -> (b -> Bool) -> T

pattern P x f <- MkT x f

pattern Single x <- [x]

pattern P <- Just True

pattern P = 42


pattern P = ()


pattern Single x <- [x]

''',  #2284 (line in Coconut source)
    "PolyKindSigs.hs": r'''{-# LANGUAGE GADTs          #-}
--{-# LANGUAGE KindSignatures #-}
{-# LANGUAGE PolyKinds      #-}

module Test where

data Foo :: * -> * where
  Foo :: Foo a
''',  #2293 (line in Coconut source)
    "PolyKinds.hs": r'''{-# LANGUAGE PolyKinds #-}
data Proxy t = Proxy

class Typeable t where
  typeOf :: Proxy t -> TypeRep

instance Typeable Int  where typeOf _ = TypeRep
instance Typeable []   where typeOf _ = TypeRep
''',  #2302 (line in Coconut source)
    "Ppr048.hs": r'''module Ppr048 where

{-# SCc foo #-}
foo :: Int -> Int
foo       x = x

{-# SCc foo2 "label" #-}
foo2 :: ()
foo2 = ()

''',  #2313 (line in Coconut source)
    "PrimitiveIntHexLiteral.hs": r'''{-# LANGUAGE MagicHash #-}
minInt = I# (0x8000000000000000#)
''',  #2316 (line in Coconut source)
    "PromotedSpace.hs": r'''{-# LANGUAGE DataKinds #-}
module PromotedSpace where

-- Promoted list containing promoted constructor with quote
type PL1 = '[ 'True ]

-- Promoted list containing promoted list
type PL2 = '[ '[Int] ]

-- Promoted list containing promoted tuple
type PL3 = '[ '(Int, Bool) ]

-- Promoted tuple containing promoted constructor with quote
type PT1 = '( 'True, False )

-- Promoted tuple containing promoted list
type PT2 = '( '[Int], Bool )

-- Promoted tuple containing promoted tuple
type PT3 = '( '(Int, Bool), Char )
''',  #2337 (line in Coconut source)
    "QQType.hs": r'''{-# LANGUAGE FlexibleInstances, TemplateHaskell, QuasiQuotes #-}
module QQType where

import Language.Haskell.TH

x :: DecsQ
x = [d| instance Show $(conT (mkName "Int")) |]
''',  #2345 (line in Coconut source)
    "QualifiedDot.hs": r'''module QualifiedDot where

twoDots = (Prelude..)
''',  #2349 (line in Coconut source)
    "QualifiedQQuote.hs": r'''{-# LANGUAGE QuasiQuotes #-}
import qualified Language.Haskell.TH as T

x :: T.DecsQ
x = [T.d|id|]

''',  #2356 (line in Coconut source)
    "QualifiedRecordfieldPuns.hs": r'''{-# LANGUAGE NamedFieldPuns #-}
f (C {M.a}) = a

''',  #2360 (line in Coconut source)
    "QuantifiedConstraints.hs": r'''{-# LANGUAGE ExplicitForAll #-}
{-# LANGUAGE QuantifiedConstraints #-}

class (forall a. Eq (f a)) => C f
''',  #2365 (line in Coconut source)
    "QuasiQuoteLines.hs": ''.join([  #2366 (line in Coconut source)
        '{-# LANGUAGE QuasiQuotes #-}\n',  #2367 (line in Coconut source)
        '\n',  #2368 (line in Coconut source)
        'import Here\n',  #2369 (line in Coconut source)
        '\n',  #2370 (line in Coconut source)
        'str :: String\n',  #2371 (line in Coconut source)
        'str = [here|test \n',  #2372 (line in Coconut source)
        'test \n',  #2373 (line in Coconut source)
        'test test |]\n',  #2374 (line in Coconut source)
        '\n',  #2375 (line in Coconut source)
        '\n',  #2376 (line in Coconut source)
        'main :: IO()\n',  #2377 (line in Coconut source)
        'main = do putStrLn str\n']),  #2378 (line in Coconut source)
    "QuasiQuoteOld.hs": ''.join([  #2380 (line in Coconut source)
        '{-# LANGUAGE QuasiQuotes #-}\n',  #2381 (line in Coconut source)
        '\n',  #2382 (line in Coconut source)
        'import Here\n',  #2383 (line in Coconut source)
        '\n',  #2384 (line in Coconut source)
        'str :: String\n',  #2385 (line in Coconut source)
        'str = [$here|test \n',  #2386 (line in Coconut source)
        'test \n',  #2387 (line in Coconut source)
        'test test |]\n',  #2388 (line in Coconut source)
        '\n',  #2389 (line in Coconut source)
        '\n',  #2390 (line in Coconut source)
        'main :: IO()\n',  #2391 (line in Coconut source)
        'main = do putStrLn str\n']),  #2392 (line in Coconut source)
    "QuasiQuoteQual2.hs": r'''{-# LANGUAGE QuasiQuotes #-}
f [True] = 1
f _ = 0

''',  #2398 (line in Coconut source)
    "QuasiQuoteSplice.hs": r'''{-# LANGUAGE TemplateHaskell, RankNTypes #-}
{-# OPTIONS_GHC -F -pgmFtrhsx #-}
import Language.Haskell.TH

data PageFunction m a = PF

main = let a = mkName "a" in
       runQ [t| forall m. PageFunction m $(conT (mkName "a")) |] >>= print

''',  #2408 (line in Coconut source)
    "QuasiQuoteToplevel.hs": r'''{-# LANGUAGE QuasiQuotes #-}

[undefined|
this quasiquote is acceptable to ghc's
parser. Previously hse would reject this
because -XTemplateHaskell is not enabled
to allow "expressions" at top-level
|]
''',  #2417 (line in Coconut source)
    "QuasiQuoteUnit.hs": r'''{-# LANGUAGE QuasiQuotes #-}
{-# LANGUAGE TemplateHaskell #-}

unNest n = conP '()

''',  #2423 (line in Coconut source)
    "RCategory.hs": r'''{-# LANGUAGE TypeFamilies, ConstraintKinds, MultiParamTypeClasses #-}
module Control.RCategory where


import qualified Prelude

import GHC.Prim

infixr 9 .
infixr 1 >>>, <<<

-- | A class for categories.
--   id and (.) must form a monoid.
class RCategory cat where
  type RCategoryCtxt cat a b :: Constraint

  -- | the identity morphism
  id :: RCategoryCtxt cat a a
     => cat a a

  -- | morphism composition
  (.) :: (RCategoryCtxt cat b c, RCategoryCtxt cat a b, RCategoryCtxt cat a c)
      => cat b c -> cat a b -> cat a c

{-# RULES
"identity/left" forall p .
                id . p = p
"identity/right"        forall p .
                p . id = p
 #-}

instance RCategory (->) where
  type RCategoryCtxt (->) a a = ()
  id = Prelude.id
  (.) = (Prelude..)

-- | Right-to-left composition
(<<<) :: (RCategoryCtxt cat a c, RCategoryCtxt cat a b, RCategoryCtxt cat b c, RCategory cat)
      => cat b c -> cat a b -> cat a c
(<<<) = (.)

-- | Left-to-right composition
(>>>) :: (RCategoryCtxt cat a c, RCategoryCtxt cat a b, RCategoryCtxt cat b c, RCategory cat)
      => cat a b -> cat b c -> cat a c
f >>> g = g . f
''',  #2469 (line in Coconut source)
    "RCategory2.hs": r'''{-# LANGUAGE TypeFamilies, ConstraintKinds #-}

import GHC.Prim

class RCategory cat where
  type RCategoryCtxt cat a b :: Constraint
''',  #2476 (line in Coconut source)
    "RCategory3.hs": r'''{-# LANGUAGE TypeFamilies, ConstraintKinds #-}

instance RCategory (->) where
  type RCategoryCtxt (->) a a = ()

''',  #2482 (line in Coconut source)
    "ReadP.hs": r'''{-# LANGUAGE TypeOperators #-}
newtype ReadP a = R (forall b . (a -> P b) -> P b)
''',  #2485 (line in Coconut source)
    "RecordInfixSelector.hs": r'''data RecordWithInfixSelector = Cons { (<>) :: Int -> Int }

idRecord = Cons { (<>) = id }
''',  #2489 (line in Coconut source)
    "RecordPatternSynonyms.hs": r'''{-# LANGUAGE PatternSynonyms #-}
module ShouldCompile where

pattern Single{x} = [x]

pattern Double{y,z} = (y,z)

pattern More{x} <- (x,_) where
  More x = (x, Nothing)

-- Selector
selector :: Int
selector = x [5]

update :: [String]
update = ["String"] { x = "updated" }
''',  #2506 (line in Coconut source)
    "RecordPuns.hs": r'''{-# LANGUAGE NamedFieldPuns #-}
module RecordPuns where

cotile = tile {Kind.ospeedup}
''',  #2511 (line in Coconut source)
    "RecordWildcard.hs": r'''{-# LANGUAGE RecordWildCards #-}
-- Should fail.
f A { .., b = v, .. } = v

''',  #2516 (line in Coconut source)
    "RecordWildcardError.hs": r'''foo Record{..} = xs
''',  #2518 (line in Coconut source)
    "RecursiveDo.hs": r'''{-# LANGUAGE RecursiveDo #-}
justOnes = do
    rec xs <- Just (1:xs)
    return (map negate xs)

''',  #2524 (line in Coconut source)
    "RegularPatterns.hs": r'''{-# OPTIONS_GHC -F -pgmFhsx2hs #-}
{-# LANGUAGE RegularPatterns #-}
module RegularPatterns where

f :: [Int] -> [[Int]]
f [ 0+!, b+, 1?, (| 2,3 |) ] = [b]
f [ 1+, (| x | x `mod` 2 == 0 |) ] = [[x]]
f [ 2, a@(| b@:_, _ |)* ] = b:a
f _ = []
''',  #2534 (line in Coconut source)
    "RelaxedDo.hs": r'''{-# LANGUAGE NondecreasingIndentation #-}
module Main where

import Control.Monad

main :: IO ()
main = do
  when ( 2 > 1) $ do
  putStrLn "a"
  putStrLn "b"

nestedDoBlocks = getChar >>= (\c1 -> do
                 getChar >>= (\c2 -> do
                 getChar >>= (\c3 -> return [c1,c2,c3])))
''',  #2549 (line in Coconut source)
    "RoleAnnotations.hs": r'''{-# LANGUAGE RoleAnnotations, PolyKinds, KindSignatures #-}

module Roles where

data T1 a = K1 a
data T2 a = K2 a

data T5 a = K5 a
data T6 a = K6
data T7 a b = K7 b

type role T1 nominal
type role T2 representational
type role T3 phantom
type role T4 nominal _
type role T5   _
''',  #2566 (line in Coconut source)
    "RoleAnnotations2.hs": r'''{-# LANGUAGE RoleAnnotations #-}

data Foo a = Foo a
type role Foo representational

main = print $ foo 1

foo :: Int -> Int
foo role = 42
''',  #2576 (line in Coconut source)
    "Rules.hs": r'''{-# RULES "head/build" forall (g::forall b.(a->b->b)->b->b) . head (build g) = g (\x _ -> x) badHead #-}
''',  #2578 (line in Coconut source)
    "SCCPragmas.hs": r'''module SCCPragmas where

x = {-# SCC "wibble" #-} 3
''',  #2582 (line in Coconut source)
    "SafeImports1.hs": r'''{-# LANGUAGE SafeImports #-}
import safe Prelude as P
''',  #2585 (line in Coconut source)
    "SafeImports2.hs": r'''{-# LANGUAGE Safe #-}
import safe Prelude as P
''',  #2588 (line in Coconut source)
    "SafeImports3.hs": r'''{-# LANGUAGE Trustworthy #-}
import safe Prelude as P
''',  #2591 (line in Coconut source)
    "ScopedTypeVariables.hs": r'''{-# LANGUAGE ScopedTypeVariables #-}

test :: IO Char
test = do
    x :: Char <- getChar
    return x


value :: String = "Hello"

forallTest :: forall x . Eq x => x -> x
forallTest x = if x == x then (undefined :: x) else x
''',  #2604 (line in Coconut source)
    "SimpleDeriving.hs": r'''data T = T deriving Eq
''',  #2606 (line in Coconut source)
    "SingleClassAsst.hs": r'''module Test where

foo :: (Eq a) => a -> a
foo x = x
''',  #2611 (line in Coconut source)
    "SpecializeInstance.hs": r'''instance Sized a => Sized (Digit a) where
       {-# SPECIALIZE instance Sized (Digit (Elem a)) #-}
       {-# SPECIALIZE instance Sized (Digit (Node a)) #-}
       size xs = foldl (\ i x -> i + size x) 0 xs
''',  #2616 (line in Coconut source)
    "SpecializePhaseControl.hs": r'''{-# SPECIALISE [1] x ::
        Integer -> Integer -> Integer,
        Integer -> Int -> Integer,
        Int -> Int -> Int #-}
{-# INLINABLE [1] x #-}
x :: (Num a, Integral b) => a -> b -> a
x = undefined

{-# SPECIALISE INLINE [999] y ::
        Integer -> Integer -> Integer,
        Integer -> Int -> Integer,
        Int -> Int -> Int #-}
{-# INLINABLE [1] y #-}
y :: (Num a, Integral b) => a -> b -> a
y = undefined
''',  #2632 (line in Coconut source)
    "StarInType.hs": r'''{-# language TypeOperators, KindSignatures #-}
data B = B
data a * b = Foo
type A = B * B
main = print 1
''',  #2638 (line in Coconut source)
    "T11727.hs": r'''{-# LANGUAGE PatternSynonyms #-}

module T11727 where

pattern A,B :: Int
pattern A = 5
pattern B = 5

''',  #2647 (line in Coconut source)
    "T13050.hs": r'''module HolesInfix where

f, g, q :: Int -> Int -> Int
f x y = _ x y
g x y = x `_` y
q x y = x `_a` y

''',  #2655 (line in Coconut source)
    "T326.hs": r'''{-# LANGUAGE TypeApplications #-}
module T326 where

(@:) a b = a
''',  #2660 (line in Coconut source)
    "THTSplices.hs": r'''{-# LANGUAGE TemplateHaskell #-}
import Language.Haskell.TH
main = undefined :: $(undefined)
''',  #2664 (line in Coconut source)
    "THTypedSplices.hs": r'''{-# LANGUAGE TemplateHaskell #-}
import Language.Haskell.TH

import THTypedSplices.Defs

main = $$justTH ($$([e|| 2 ||]))
''',  #2671 (line in Coconut source)
    "THTypes.hs": r'''{-# LANGUAGE FlexibleInstances #-}
{-# LANGUAGE TemplateHaskell #-}
{-# LANGUAGE QuasiQuotes #-}
module THTypes where

import Language.Haskell.TH

x :: DecsQ
x = [d| instance Show $(conT (mkName "Int")) |]

unit x = [t| $x |]
''',  #2683 (line in Coconut source)
    "TabWhitespace.hs": ''.join([  #2684 (line in Coconut source)
        '\t-- hi\n',]),  #2685 (line in Coconut source)
    "TemplateHaskellQuotedNames.hs": r'''{-# LANGUAGE TemplateHaskell #-}
f = g 'Constructor 'function
h = g '() '[]
''',  #2690 (line in Coconut source)
    "TensorTests.hs": r'''{-# LANGUAGE ConstraintKinds, FlexibleContexts, DataKinds, NoImplicitPrelude,
             RebindableSyntax, ScopedTypeVariables, TypeFamilies, TypeOperators,
             UndecidableInstances #-}

module TensorTests (tensorTests) where

type TMRParams = ( '(,) <$> Tensors) <*> MRCombos
tmrParams :: Proxy TMRParams
tmrParams = Proxy

--type ExtParams = ( '(,) <$> Tensors) <*> MRExtCombos
type TrEmParams = ( '(,) <$> Tensors) <*> MM'RCombos
tremParams :: Proxy TrEmParams
tremParams = Proxy

type NormParams = ( '(,) <$> '[RT]) <*> (Filter Liftable MRCombos)

--data Liftable :: TyFun (Factored, *) Bool -> *
type instance Apply Liftable '(m,zq) = Int64 :== (LiftOf zq)

''',  #2711 (line in Coconut source)
    "Testing.hs": r'''{-# LINE 5 "templates\GenericTemplate.hs" #-}
main = return ()
''',  #2714 (line in Coconut source)
    "TrailingWhere.hs": r'''fail = x
    where
    broken = 24
        where
    x = 413
''',  #2720 (line in Coconut source)
    "TrailingWhere2.hs": r'''data Baz = Baz

instance Show Baz where
  show _ = ""
    where
  show _ = ""
''',  #2727 (line in Coconut source)
    "TrailingWhere3.hs": r'''main = f where
    f = g where
    g = putStrLn "hello world"
''',  #2731 (line in Coconut source)
    "TupleSections.hs": r'''{-# LANGUAGE TupleSections #-}

foo x = (1,,) x 3
''',  #2735 (line in Coconut source)
    "TyQuasiQuote.hs": r'''{-# LANGUAGE QuasiQuotes, TemplateHaskell #-}
f :: [qq| something in here |]
f = ()
''',  #2739 (line in Coconut source)
    "TySplice.hs": r'''{-# LANGUAGE TemplateHaskell #-}

[| f :: $ty |]
[| f :: $(fun ty) |]
''',  #2744 (line in Coconut source)
    "TySplice2.hs": r'''{-# LANGUAGE TemplateHaskell #-}
t1 :: $( [t|Int|] )
t1 = 1

''',  #2749 (line in Coconut source)
    "TySplice3.hs": r'''{-# LANGUAGE QuasiQuotes #-}
[qq| abc |]
''',  #2752 (line in Coconut source)
    "TySplice4.hs": r'''{-# LANGUAGE TemplateHaskell #-}
x = [d| f :: a -> Int
        f x = 1 |]

y = [d| f2 :: a -> Int; f2 x = 1 |]
''',  #2758 (line in Coconut source)
    "TypeEqualityParen.hs": r'''{-# LANGUAGE TypeFamilies #-}
f :: ( Eq a, (a ~ Int) ) => a -> Int
f _ = 3
''',  #2762 (line in Coconut source)
    "TypeErrorMessage.hs": r'''newtype PoC = PoC (forall b . b)
''',  #2764 (line in Coconut source)
    "TypeFunctions.hs": r'''{-# LANGUAGE TypeFamilies, KindSignatures #-}

data Id = Id

type family Rep (f :: * -> *) x :: *

type instance Rep Id x = x
''',  #2772 (line in Coconut source)
    "TypeInstances.hs": r'''{-# LANGUAGE TypeFamilies #-}

class MapType v where
  type Key v :: *
  type instance Key v = TileKey v

  type Source v :: *
''',  #2780 (line in Coconut source)
    "TypeListCons.hs": r'''{-# LANGUAGE DataKinds, TypeOperators #-}

module TypeListCons where

type List1 a = a ': '[]
type List2 a b = a ': '[]
type List3 a b c = a ': b ': c ': '[]
''',  #2788 (line in Coconut source)
    "TypeOperatorAsVariable.hs": r'''{-# LANGUAGE TypeOperators #-}

type T (~>) = ()

type Foo = ()
''',  #2794 (line in Coconut source)
    "TypeOperatorsTest.hs": r'''{-# LANGUAGE TypeOperators, FlexibleContexts, FlexibleInstances #-}

f :: ArrowXml (~>) => a ~> a
f = undefined
''',  #2799 (line in Coconut source)
    "UnboxedSingleton.hs": r'''{-# LANGUAGE UnboxedTuples #-}
-- See e.g. GHC.Prim.indexArray#
foo a = (# a #)
''',  #2803 (line in Coconut source)
    "UnboxedTuples.hs": r'''{-# LANGUAGE UnboxedTuples #-}

foo :: (a, b) -> (# b , a #)
foo (a, b) =
  case (# b, a #) of
    (# b, a #) -> (# , #) b a
''',  #2810 (line in Coconut source)
    "Unicode.hs": ''.join([  #2811 (line in Coconut source)
        '{-# LANGUAGE UnicodeSyntax #-}\n',  #2812 (line in Coconut source)
        'module Main where\n',  #2813 (line in Coconut source)
        '\n',  #2814 (line in Coconut source)
        'import System.Environment\n',  #2815 (line in Coconut source)
        '\n',  #2816 (line in Coconut source)
        'main :: IO ()\n',  #2817 (line in Coconut source)
        'main = do\n',  #2818 (line in Coconut source)
        '  as \u2190 getArgs\n',  #2819 (line in Coconut source)
        '  print $ as\n',  #2820 (line in Coconut source)
        '  print $ test                0\n',  #2821 (line in Coconut source)
        '  print $ test2               0\n',  #2822 (line in Coconut source)
        '  print $ testRewrite         0\n',  #2823 (line in Coconut source)
        '  print $ testRewriteReverse  0\n',  #2824 (line in Coconut source)
        '  print $ testRewrite2        0\n',  #2825 (line in Coconut source)
        '  print $ testRewriteReverse2 0\n',  #2826 (line in Coconut source)
        '\n',  #2827 (line in Coconut source)
        'test :: a \u2192 Bool\n',  #2828 (line in Coconut source)
        'test x = pi\n',  #2829 (line in Coconut source)
        '  where\n',  #2830 (line in Coconut source)
        '    f  = replicate 2000 x\n',  #2831 (line in Coconut source)
        '    i  = repeat         x\n',  #2832 (line in Coconut source)
        '    pf = f |> 300\n',  #2833 (line in Coconut source)
        '    pi = i |> 300\n',  #2834 (line in Coconut source)
        '\n',  #2835 (line in Coconut source)
        'test2 :: a \u2192 (Bool,Bool)\n',  #2836 (line in Coconut source)
        'test2 x = (pf,pi)\n',  #2837 (line in Coconut source)
        '  where\n',  #2838 (line in Coconut source)
        '    f  = replicate 2000 x\n',  #2839 (line in Coconut source)
        '    i  = repeat         x\n',  #2840 (line in Coconut source)
        '    pf = f |> 300\n',  #2841 (line in Coconut source)
        '    pi = i |> 300\n',  #2842 (line in Coconut source)
        '\n',  #2843 (line in Coconut source)
        'testRewrite :: a \u2192 Bool\n',  #2844 (line in Coconut source)
        'testRewrite x = pi\n',  #2845 (line in Coconut source)
        '  where\n',  #2846 (line in Coconut source)
        '    f  = replicate 2000 x\n',  #2847 (line in Coconut source)
        '    i  = repeat         x\n',  #2848 (line in Coconut source)
        '    lf = length f\n',  #2849 (line in Coconut source)
        '    li = length i\n',  #2850 (line in Coconut source)
        '    pf = lf > 300\n',  #2851 (line in Coconut source)
        '    pi = li > 300\n',  #2852 (line in Coconut source)
        '\n',  #2853 (line in Coconut source)
        'testRewriteReverse :: a \u2192 Bool\n',  #2854 (line in Coconut source)
        'testRewriteReverse x = pi\n',  #2855 (line in Coconut source)
        '  where\n',  #2856 (line in Coconut source)
        '    f  = replicate 2000 x\n',  #2857 (line in Coconut source)
        '    i  = repeat         x\n',  #2858 (line in Coconut source)
        '    lf = length f\n',  #2859 (line in Coconut source)
        '    li = length i\n',  #2860 (line in Coconut source)
        '    pf = 300 \u2264 lf\n',  #2861 (line in Coconut source)
        '    pi = 300 \u2264 li\n',  #2862 (line in Coconut source)
        '\n',  #2863 (line in Coconut source)
        'testRewrite2 :: a \u2192 (Bool,Bool)\n',  #2864 (line in Coconut source)
        'testRewrite2 x = (length i > 300,300 > length i)\n',  #2865 (line in Coconut source)
        '  where\n',  #2866 (line in Coconut source)
        '--    f  = replicate 2000 x\n',  #2867 (line in Coconut source)
        '    i  = repeat         x\n',  #2868 (line in Coconut source)
        '--    lf = length f\n',  #2869 (line in Coconut source)
        '--    li = length i\n',  #2870 (line in Coconut source)
        '--    pf = lf > 300\n',  #2871 (line in Coconut source)
        '--    pi = li > 300\n',  #2872 (line in Coconut source)
        '\n',  #2873 (line in Coconut source)
        'testRewriteReverse2 :: a \u2192 (Bool,Bool)\n',  #2874 (line in Coconut source)
        'testRewriteReverse2 x = (2000 < length i,length i > 20)\n',  #2875 (line in Coconut source)
        '  where\n',  #2876 (line in Coconut source)
        '    f  = replicate 2000 x\n',  #2877 (line in Coconut source)
        '    i  = repeat         x\n',  #2878 (line in Coconut source)
        '    lf = length f\n',  #2879 (line in Coconut source)
        '    li = length i\n',  #2880 (line in Coconut source)
        '    pf = 2000 == lf\n',  #2881 (line in Coconut source)
        '    pi = lf \u2265 li\n',  #2882 (line in Coconut source)
        '\n',  #2883 (line in Coconut source)
        '\n',  #2884 (line in Coconut source)
        'lengthOP :: (Num a, Ord a) \u21d2 Bool \u2192 (a \u2192 a \u2192 Bool) \u2192 [b] \u2192 a \u2192 Bool\n',  #2885 (line in Coconut source)
        'lengthOP v (\u229c) []  n = 0 \u229c n\n',  #2886 (line in Coconut source)
        'lengthOP v (\u229c) xxs n = co xxs 0\n',  #2887 (line in Coconut source)
        '  where\n',  #2888 (line in Coconut source)
        '    co (_:xs) c | n > c     = co xs (c+1)\n',  #2889 (line in Coconut source)
        '                | otherwise = v\n',  #2890 (line in Coconut source)
        '    co []     c = c \u229c n\n',  #2891 (line in Coconut source)
        '\n',  #2892 (line in Coconut source)
        '(\u2263) = (==)\n',  #2893 (line in Coconut source)
        '(\u2264) = (<=)\n',  #2894 (line in Coconut source)
        '(\u2265) = (>=)\n',  #2895 (line in Coconut source)
        '\n',  #2896 (line in Coconut source)
        '(|\u2263)  = lengthOP False (\u2263)\n',  #2897 (line in Coconut source)
        '(|<)  = lengthOP False (<)\n',  #2898 (line in Coconut source)
        '(|\u2264)  = lengthOP False (\u2264)\n',  #2899 (line in Coconut source)
        '(|>)  = lengthOP True  (>)\n',  #2900 (line in Coconut source)
        '(|\u2265)  = lengthOP True  (\u2265)\n',  #2901 (line in Coconut source)
        '\n',  #2902 (line in Coconut source)
        '(|=)  = lengthOP False (==)\n',  #2903 (line in Coconut source)
        '(|==) = lengthOP False (==)\n',  #2904 (line in Coconut source)
        '(|<=) = lengthOP False (<=)\n',  #2905 (line in Coconut source)
        '(|>=) = lengthOP False (>=)\n',  #2906 (line in Coconut source)
        '\n',  #2907 (line in Coconut source)
        '\n',  #2908 (line in Coconut source)
        '-- \u2263\u2264\u2265\n',  #2909 (line in Coconut source)
        '(\u2263|) = flip (|\u2263)\n',  #2910 (line in Coconut source)
        '(<|) = flip (|\u2265)\n',  #2911 (line in Coconut source)
        '(\u2264|) = flip (|>)\n',  #2912 (line in Coconut source)
        '(>|) = flip (|\u2264)\n',  #2913 (line in Coconut source)
        '(\u2265|) = flip (|<)\n',  #2914 (line in Coconut source)
        '\n',  #2915 (line in Coconut source)
        '{-# RULES\n',  #2916 (line in Coconut source)
        '-- length\n',  #2917 (line in Coconut source)
        '"xs |\u2263 n" forall xs n.  (length xs) == n = xs |\u2263 n\n',  #2918 (line in Coconut source)
        '"xs |< n" forall xs n.  (length xs) <  n = xs |< n\n',  #2919 (line in Coconut source)
        '"xs |\u2264 n" forall xs n.  (length xs) <= n = xs |\u2264 n\n',  #2920 (line in Coconut source)
        '"xs |> n" forall xs n.  (length xs) >  n = xs |> n\n',  #2921 (line in Coconut source)
        '"xs |\u2265 n" forall xs n.  (length xs) >= n = xs |\u2265 n\n',  #2922 (line in Coconut source)
        '\n',  #2923 (line in Coconut source)
        '"n \u2263| xs" forall xs n.  n == (length xs) = xs |\u2263 n\n',  #2924 (line in Coconut source)
        '"n <| xs" forall xs n.  n <  (length xs) = xs |\u2265 n\n',  #2925 (line in Coconut source)
        '"n \u2264| xs" forall xs n.  n <= (length xs) = xs |> n\n',  #2926 (line in Coconut source)
        '"n >| xs" forall xs n.  n >  (length xs) = xs |\u2264 n\n',  #2927 (line in Coconut source)
        '"n \u2265| xs" forall xs n.  n >= (length xs) = xs |< n\n',  #2928 (line in Coconut source)
        '  #-}\n']),  #2929 (line in Coconut source)
    "Unicode2.hs": ''.join([  #2931 (line in Coconut source)
        '{-# LANGUAGE UnicodeSyntax #-}\n',  #2932 (line in Coconut source)
        '\n',  #2933 (line in Coconut source)
        'lengthOP n (\u229c) = 0 \u229c n\n']),  #2934 (line in Coconut source)
    "UnicodeArrow.hs": ''.join([  #2936 (line in Coconut source)
        '{-# LANGUAGE UnicodeSyntax #-}\n',  #2937 (line in Coconut source)
        '\n',  #2938 (line in Coconut source)
        'arrowTest \u2237 String \u2192   String\n',  #2939 (line in Coconut source)
        'arrowTest input =\n',  #2940 (line in Coconut source)
        '    case input of\n',  #2941 (line in Coconut source)
        '      "hello" \u2192 "world"\n',  #2942 (line in Coconut source)
        '      "world" \u2192 "hello"\n',  #2943 (line in Coconut source)
        '      otherwise \u2192 "unknow"\n']),  #2944 (line in Coconut source)
    "UnicodeIdents.hs": ''.join([  #2946 (line in Coconut source)
        '\u732b = ()\n',  #2947 (line in Coconut source)
        '\u81ea\u4e57 x = x * x\n']),  #2948 (line in Coconut source)
    "UnicodeRelation.hs": ''.join([  #2950 (line in Coconut source)
        '{-# LANGUAGE UnicodeSyntax #-}\n',  #2951 (line in Coconut source)
        '\n',  #2952 (line in Coconut source)
        'import Prelude.Unicode\n',  #2953 (line in Coconut source)
        '\n',  #2954 (line in Coconut source)
        'testAnd \u2237 Int \u2192 Int \u2192 Bool\n',  #2955 (line in Coconut source)
        'testAnd a b =\n',  #2956 (line in Coconut source)
        '    let b\u2081 = a \u2264 3\n',  #2957 (line in Coconut source)
        '        b\u2082 = b \u2265 5\n',  #2958 (line in Coconut source)
        '    in b\u2081 \u2227 b\u2082\n',  #2959 (line in Coconut source)
        '\n',  #2960 (line in Coconut source)
        'testOr \u2237 Int \u2192 Int \u2192 Int \u2192 Int \u2192 Int \u2192 Bool\n',  #2961 (line in Coconut source)
        'testOr a b c d e =\n',  #2962 (line in Coconut source)
        '    let b\u2081 = a \u2264 3\n',  #2963 (line in Coconut source)
        '        b\u2082 = b \u2262 5\n',  #2964 (line in Coconut source)
        '        b\u2083 = c \u226e 5\n',  #2965 (line in Coconut source)
        '        b\u2084 = d \u226f 6\n',  #2966 (line in Coconut source)
        '        b\u2085 = e \u2208 [1,2,3,4]\n',  #2967 (line in Coconut source)
        '        b\u2086 = e \u2209 [5,6,7,8]\n',  #2968 (line in Coconut source)
        '    in b\u2081 \u2228 b\u2082 \u2228 b\u2083 \u2228 b\u2084 \u2228 b\u2085 \u2228 b\u2086\n']),  #2969 (line in Coconut source)
    "UnicodeSubscript.hs": ''.join([  #2971 (line in Coconut source)
        '{-# LANGUAGE UnicodeSyntax #-}\n',  #2972 (line in Coconut source)
        'module Main where\n',  #2973 (line in Coconut source)
        '\n',  #2974 (line in Coconut source)
        'data Point = Point\n',  #2975 (line in Coconut source)
        '    { pointX, pointY \u2237 Double\n',  #2976 (line in Coconut source)
        '    , name           \u2237 String\n',  #2977 (line in Coconut source)
        '    } deriving (Show)\n',  #2978 (line in Coconut source)
        '\n',  #2979 (line in Coconut source)
        'distance \u2237 Point \u2192 Point \u2192 Double\n',  #2980 (line in Coconut source)
        'distance x y =\n',  #2981 (line in Coconut source)
        '    let t\u2081 = (pointX x - pointX y)^2\n',  #2982 (line in Coconut source)
        '        t\u2082 = (pointY x - pointY y)^2\n',  #2983 (line in Coconut source)
        '    in sqrt $ t\u2081 + t\u2082\n']),  #2984 (line in Coconut source)
    "UnicodeSuperscript.hs": ''.join([  #2986 (line in Coconut source)
        '{-# LANGUAGE UnicodeSyntax #-}\n',  #2987 (line in Coconut source)
        '\n',  #2988 (line in Coconut source)
        'dumy \u2237 Double \u2192 Double \u2192 Double\n',  #2989 (line in Coconut source)
        'dumy a b =\n',  #2990 (line in Coconut source)
        '    let a\xb2 = a \u2605 a\n',  #2991 (line in Coconut source)
        '        b\xb2 = b \u2605 b\n',  #2992 (line in Coconut source)
        '    in sqrt $ a\xb2 + b\xb2\n']),  #2993 (line in Coconut source)
    "UnicodeSyntax.hs": ''.join([  #2995 (line in Coconut source)
        '{-# LANGUAGE UnicodeSyntax, ExplicitForAll #-}\n',  #2996 (line in Coconut source)
        'module UnicodeSyntax where\n',  #2997 (line in Coconut source)
        '\n',  #2998 (line in Coconut source)
        'import System.Environment (getArgs)\n',  #2999 (line in Coconut source)
        '\n',  #3000 (line in Coconut source)
        'main \u2237 IO ()\n',  #3001 (line in Coconut source)
        'main = do\n',  #3002 (line in Coconut source)
        '  as \u2190 getArgs\n',  #3003 (line in Coconut source)
        '  print $ test 0\n',  #3004 (line in Coconut source)
        '\n',  #3005 (line in Coconut source)
        'test \u2237 Int \u2192 Bool\n',  #3006 (line in Coconut source)
        'test x = x*5 == x+8\n',  #3007 (line in Coconut source)
        '\n',  #3008 (line in Coconut source)
        'id1 \u2237 \u2200 a . a \u2192 a\n',  #3009 (line in Coconut source)
        'id1 x = x\n']),  #3010 (line in Coconut source)
    "UnindentedPragmaClose.hs": r'''{-# LANGUAGE MultiParamTypeClasses
#-}
f :: Int
f = 4
''',  #3016 (line in Coconut source)
    "Unpack.hs": r'''{-# LANGUAGE GADTs #-}

data CmmNode e x where
        CmmEntry :: {-# UNPACK #-} !Int -> CmmNode e x

data UI = UI {-# UNPACK #-} !Int
''',  #3023 (line in Coconut source)
    "ViewPatterns.hs": r'''{-# LANGUAGE ViewPatterns #-}
f (id -> Just _) "" = ""

g (id -> True) = False

''',  #3029 (line in Coconut source)
    "Vta1.hs": r'''{-# LANGUAGE TypeApplications, ScopedTypeVariables, PolyKinds,
             TypeFamilies, RankNTypes,
             FlexibleContexts #-}
-- tests about visible type application

module Vta1 where

quad :: a -> b -> c -> d -> (a, b, c, d)
quad = (,,,)

silly = quad @_ @Bool @Char @_ 5 True 'a' "Hello"

pairup_nosig x y = (x, y)

pairup_sig :: a -> b -> (a,b)
pairup_sig u w = (u, w)

answer_sig = pairup_sig @Bool @Int False 7 --
-- (False, 7) :: (Bool, Int)

answer_read = show (read @Int "3") -- "3" :: String
answer_show = show @Integer (read "5") -- "5" :: String
answer_showread = show @Int (read @Int "7") -- "7" :: String

intcons a = (:) @Int a

intpair x y = pairup_sig @Int x y

answer_pairup = pairup_sig @Int 5 True -- (5, True) :: (Int, Bool)
answer_intpair = intpair 1 "hello" -- (1, "hello") :: (Int, String)
answer_intcons = intcons 7 []      -- [7] :: [Int]

type family F a
type instance F Char = Bool

g :: F a -> a
g _ = undefined

f :: Char
f = g True

answer = g @Char False

mapSame :: forall b. (forall a. a -> a) -> [b] -> [b]
mapSame _ [] = []
mapSame fun (x:xs) = fun @b x : (mapSame @b fun xs)

pair :: forall a. a-> (forall b. b -> (a, b))
pair x y = (x, y)

b = pair @Int 3 @Bool True
c = mapSame id [1,2,3]
d = pair 3 @Bool True

pairnum :: forall a. Num a => forall b. b -> (a, b)
pairnum = pair 3

e = (pair 3 :: forall a. Num a => forall b. b -> (a, b)) @Int @Bool True
h = pairnum @Int @Bool True

data First (a :: * -> *) = F
data Proxy (a :: k) = P -- This expands to P (kind variable) (type variable)
data Three (a :: * -> k -> *) = T

foo :: Proxy a -> Int
foo _ = 0

first :: First a -> Int
first _ = 0

fTest = first F
fMaybe = first @Maybe F

test = foo P
bar = foo @Bool P -- should work

too :: Three a -> Int
too _ = 3

threeBase = too T
threeOk = too @Either T

blah = Nothing @Int

newtype N = MkN { unMkN :: forall a. Show a => a -> String }

n = MkN show

boo = unMkN n @Bool

boo2 :: forall (a :: * -> *) . Proxy a -> Bool
boo2 _ = False

base = boo2 P
bar'= boo2 @Maybe P -- should work
''',  #3125 (line in Coconut source)
    "Vta2.hs": r'''{-# LANGUAGE RankNTypes, TypeApplications #-}


module Vta2 where

checkIf :: Bool -> (forall a. a -> a) -> (Bool, Int)
checkIf _ = if True
            then \f -> (f True, f 5)
            else \f -> (f False, f @Int 3)

checkCase :: Bool -> (forall a. a -> a) -> (Bool, Int)
checkCase _ = case True of
                True -> \f -> (f True, f 5)
                False -> \f -> (f False, f @Int 3)
''',  #3140 (line in Coconut source)
    "WhereBlock.hs": r'''hash ptr len = f len
 where f h = return h
       f p = (p `advancePtr` 1)
''',  #3144 (line in Coconut source)
    "WildcardTyFam.hs": r'''{-# LANGUAGE TypeFamilies #-}

type family Foo a where
  Foo _ = Int
''',  #3149 (line in Coconut source)
    "brackets.hs": ''.join([  #3150 (line in Coconut source)
        '{-# LANGUAGE Arrows          #-}\n',  #3151 (line in Coconut source)
        '{-# LANGUAGE TemplateHaskell #-}\n',  #3152 (line in Coconut source)
        '{-# LANGUAGE UnicodeSyntax   #-}\n',  #3153 (line in Coconut source)
        '\n',  #3154 (line in Coconut source)
        '-- See Trac #10162 and #11743 for details\n',  #3155 (line in Coconut source)
        '\n',  #3156 (line in Coconut source)
        'module ShouldCompile where\n',  #3157 (line in Coconut source)
        '\n',  #3158 (line in Coconut source)
        'import Control.Arrow\n',  #3159 (line in Coconut source)
        'import Language.Haskell.TH\n',  #3160 (line in Coconut source)
        '\n',  #3161 (line in Coconut source)
        'handle :: ArrowPlus a => a (b,s) c -> a (b,(String,s)) c -> a (b,s) c\n',  #3162 (line in Coconut source)
        'handle f h = proc (b,s) -> (f -< (b,s)) <+> (h -< (b,("FAIL",s)))\n',  #3163 (line in Coconut source)
        '\n',  #3164 (line in Coconut source)
        'f :: ArrowPlus a => a (Int,Int) String\n',  #3165 (line in Coconut source)
        'f = proc (x,y) ->\n',  #3166 (line in Coconut source)
        '  \u2987handle\n',  #3167 (line in Coconut source)
        '    (returnA -< show y)\n',  #3168 (line in Coconut source)
        '    (\\s -> returnA -< s ++ show x)\n',  #3169 (line in Coconut source)
        '  \u2988\n',  #3170 (line in Coconut source)
        '\n',  #3171 (line in Coconut source)
        'g :: ArrowPlus a => a (Int,Int) String\n',  #3172 (line in Coconut source)
        'g = proc (x,y) ->\n',  #3173 (line in Coconut source)
        '  \u2987handle\n',  #3174 (line in Coconut source)
        '    (\\msg -> returnA -< msg ++ show y)\n',  #3175 (line in Coconut source)
        '    (\\s msg -> returnA -< s ++ show x)\n',  #3176 (line in Coconut source)
        '  \u2988 ("hello " ++ show x)\n',  #3177 (line in Coconut source)
        '\n',  #3178 (line in Coconut source)
        'h :: ArrowPlus a => a (Int,Int) Int\n',  #3179 (line in Coconut source)
        'h = proc (x,y) ->\n',  #3180 (line in Coconut source)
        '  (\n',  #3181 (line in Coconut source)
        '    (\\z -> returnA -< x + z)\n',  #3182 (line in Coconut source)
        '    <+>\n',  #3183 (line in Coconut source)
        '    (\\z -> returnA -< y + z)\n',  #3184 (line in Coconut source)
        '  ) (x*y)\n',  #3185 (line in Coconut source)
        '\n',  #3186 (line in Coconut source)
        '\n',  #3187 (line in Coconut source)
        'matches :: PatQ -> ExpQ\n',  #3188 (line in Coconut source)
        'matches pat = \u27e6\\x ->\n',  #3189 (line in Coconut source)
        '  case x of\n',  #3190 (line in Coconut source)
        '    $pat -> True\n',  #3191 (line in Coconut source)
        '    _    -> False\n',  #3192 (line in Coconut source)
        '  \u27e7\n',  #3193 (line in Coconut source)
        '\n']),  #3194 (line in Coconut source)
    "completesig01.hs": r'''{-# LANGUAGE PatternSynonyms #-}
{-# LANGUAGE NoImplicitPrelude #-}
{-# OPTIONS_GHC -Wall #-}
module Simple where

pattern Foo :: ()
pattern Foo = ()

a :: () -> ()
a Foo = ()

data A = B | C | D

{-# COMPLETE Foo #-}
{-# COMPLETE B,C #-}
{-# COMPLETE B #-}

b :: A -> A
b B = B
b C = C

{-# COMPLETE Foo :: () #-}

''',  #3219 (line in Coconut source)
    "t403.hs": r'''{-# LANGUAGE PatternSynonyms #-}
{-# LANGUAGE RankNTypes #-}
{-# LANGUAGE ViewPatterns #-}
{-# LANGUAGE TypeOperators #-}
{-# LANGUAGE DataKinds #-}
module T403 where

pattern (:&&:) :: () => forall k. ((k :+ 1) ~ n) => a -> HoHeList k a -> HoHeList n a
pattern (:&&:) x rest <- (matchNext -> Right (x, Refl, rest))
''',  #3229 (line in Coconut source)
    "t412.hs": r'''{-# LANGUAGE TypeInType #-}

module Typeintype
       ( App ) where

import Data.Kind

data App (f :: k -> *)
'''}  #3238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #10 (line in Coconut source)


#: Of the tree that's shown, without its spaces and parentheses, and of what's
#:  printed, each as the package's golden files have it.
HASHES: T.Dict[str, (_coconut.typing.Tuple[str, str])] = {  #3244 (line in Coconut source)
    "AmbiguousFixities.hs": ("91e203643a1b", "d2f3f94710e4"),  #3245 (line in Coconut source)
    "ArityMismatch.hs": ("1afcd735a53a", "7bb19f93738b"),  #3246 (line in Coconut source)
    "ArrowBrackets.hs": ("a61316411b3a", "422c40a5da32"),  #3247 (line in Coconut source)
    "ArrowLayout.hs": ("2730f3f7ef58", "a77a262eb87f"),  #3248 (line in Coconut source)
    "AtOperator.hs": ("0e6a0be6ada1", "b1495060c2a3"),  #3249 (line in Coconut source)
    "AtSign.hs": ("cebe49a514f0", "36e1de3b804c"),  #3250 (line in Coconut source)
    "BadStringLineBreak.hs": ("ab4023e9e2b8", "e1936ec92f95"),  #3251 (line in Coconut source)
    "BangPatterns.hs": ("4d37bf05ec23", "5c2b25bf210e"),  #3252 (line in Coconut source)
    "BangViewPat.hs": ("c20b088a5909", "d0f2d82c2a7d"),  #3253 (line in Coconut source)
    "BinaryLiteralsBad.hs": ("16a939d37576", "15df9d8f635a"),  #3254 (line in Coconut source)
    "BinaryLiteralsGood.hs": ("9a67332f8ac0", "3c368b253d20"),  #3255 (line in Coconut source)
    "BlockArguments.hs": ("8e7975ef1385", "a375aadec6f3"),  #3256 (line in Coconut source)
    "BracketInstanceHead.hs": ("710584eefa38", "15fbe6861690"),  #3257 (line in Coconut source)
    "Bug.hs": ("0905a18028a7", "703a0224a27c"),  #3258 (line in Coconut source)
    "Bundles.hs": ("e5a1c43ae582", "2529f4ed091b"),  #3259 (line in Coconut source)
    "CApiFFI.hs": ("ec15952c6639", "63916e0b07a9"),  #3260 (line in Coconut source)
    "CStyleLinePragmas.hs": ("056bc3de83b5", "c99d39111128"),  #3261 (line in Coconut source)
    "ClassContext.hs": ("310b2d6bfd49", "6a9c3c625f5b"),  #3262 (line in Coconut source)
    "ClassDeclSrcSpan.hs": ("a28cb3a5c948", "c9960e903987"),  #3263 (line in Coconut source)
    "ClassInstType.hs": ("60b986698f90", "b3dbb1a8236c"),  #3264 (line in Coconut source)
    "ClosedTypeFamily.hs": ("84c423ca8336", "7c5d7959ff01"),  #3265 (line in Coconut source)
    "Completesig03A.hs": ("003faf43e99d", "3e8ac7fd2c01"),  #3266 (line in Coconut source)
    "ConstraintKinds.hs": ("dd628271396a", "d79e3d7aa74f"),  #3267 (line in Coconut source)
    "ConstraintKinds2.hs": ("6504f9114798", "34705db8d730"),  #3268 (line in Coconut source)
    "ConstraintKinds3.hs": ("da9a27d73236", "e1c3046310c7"),  #3269 (line in Coconut source)
    "ConstructorAndClassOperators.hs": ("9ed13f23eed4", "eb69b753bc03"),  #3270 (line in Coconut source)
    "ContextOrdering.hs": ("1abb4d9e4ce4", "b0804ecf23ba"),  #3271 (line in Coconut source)
    "CxtWhitespace.hs": ("9d02e228693b", "f38d140edd75"),  #3272 (line in Coconut source)
    "DataHeadParen.hs": ("c1c24200344d", "acb14fb1a1aa"),  #3273 (line in Coconut source)
    "DataKinds.hs": ("95737ede7b08", "c93f94c52fe9"),  #3274 (line in Coconut source)
    "DataKinds2.hs": ("864c3f791c5b", "acaca7c6cbe7"),  #3275 (line in Coconut source)
    "DefaultSignatures.hs": ("3f3da27aa944", "8df8d0027cd9"),  #3276 (line in Coconut source)
    "DeriveGeneric.hs": ("c7dafcc1066e", "f82af51b8bf9"),  #3277 (line in Coconut source)
    "DerivingParen.hs": ("10265aa70c9d", "664b87827f13"),  #3278 (line in Coconut source)
    "DerivingStrategies.hs": ("4bc056c86e64", "99249338df49"),  #3279 (line in Coconut source)
    "DerivingVia.hs": ("c528e1d4dc71", "e48f6f65418b"),  #3280 (line in Coconut source)
    "DerivingVia2.hs": ("867452caa555", "70e65668202d"),  #3281 (line in Coconut source)
    "DerivingViaStealing.hs": ("20072977bc45", "b51bc6e27cdc"),  #3282 (line in Coconut source)
    "DoRec.hs": ("ae8efe8cf311", "a037c637f494"),  #3283 (line in Coconut source)
    "DoubleHashOp.hs": ("b98b6ff13d11", "74715ffaf9da"),  #3284 (line in Coconut source)
    "DsStrictData.hs": ("8b0987ea309e", "4da5e0507786"),  #3285 (line in Coconut source)
    "EmptyAnn.hs": ("bd79a42dcd1c", "132a48731bab"),  #3286 (line in Coconut source)
    "EmptyCase.hs": ("a0d62b6ae03a", "e03c4826774e"),  #3287 (line in Coconut source)
    "EmptyContext.hs": ("a4c485f5616b", "a96b345d5056"),  #3288 (line in Coconut source)
    "EmptyFunDepPremise.hs": ("2ce2c1bdf4ed", "5363e4778efb"),  #3289 (line in Coconut source)
    "EmptyInstance.hs": ("d4ecf8305b03", "7479d016e6e1"),  #3290 (line in Coconut source)
    "EmptyList.hs": ("06a03522900a", "8b09091d354a"),  #3291 (line in Coconut source)
    "EmptyWhere.hs": ("e98f54e60fa9", "f5b443090cfe"),  #3292 (line in Coconut source)
    "EqualityConstraints1.hs": ("1571c10a20bb", "0c05c6900cf3"),  #3293 (line in Coconut source)
    "EqualityConstraints2.hs": ("271fc749e2ff", "613977a98bb2"),  #3294 (line in Coconut source)
    "ExplicitNamespaces1.hs": ("1c1157ae13dd", "2895e40b94d1"),  #3295 (line in Coconut source)
    "ExplicitNamespaces2.hs": ("143aeee083b0", "e03b048ed935"),  #3296 (line in Coconut source)
    "ExplicitNamespaces3.hs": ("7d6b9a288e0e", "021cd85e50b1"),  #3297 (line in Coconut source)
    "ExplicitNamespaces4.hs": ("4b72d5823ac6", "8993c70e2ddc"),  #3298 (line in Coconut source)
    "ExprHole.hs": ("fd6e15497362", "6cf30a8e623f"),  #3299 (line in Coconut source)
    "ExtraEndBrace.hs": ("77857f8a7f3d", "ce7d550665f6"),  #3300 (line in Coconut source)
    "ExtraPrettyParentheses.hs": ("76853eb19d40", "078ba7a3ade4"),  #3301 (line in Coconut source)
    "FFIExtensions.hs": ("21ea5af36125", "f6256b193b1c"),  #3302 (line in Coconut source)
    "FFIInterruptible.hs": ("cd012a306501", "a3881f26a609"),  #3303 (line in Coconut source)
    "FamilyKindSig.hs": ("47edfaaad944", "a240fd628c2c"),  #3304 (line in Coconut source)
    "FamilyVarid.hs": ("e4df0675748a", "bea127a7f312"),  #3305 (line in Coconut source)
    "Fixity2.hs": ("c10aef881484", "f3d0c9316411"),  #3306 (line in Coconut source)
    "Fixity3.hs": ("43666f27a7ca", "d552c6ba56a5"),  #3307 (line in Coconut source)
    "FixityTests.hs": ("1ff4351a3d77", "36a8a729d8e8"),  #3308 (line in Coconut source)
    "FlexibleContextsWithoutVars.hs": ("b17546eeec18", "2355b277554b"),  #3309 (line in Coconut source)
    "ForallInInstance.hs": ("2d594b3fe06b", "4d090ed941bb"),  #3310 (line in Coconut source)
    "ForeignImport.hs": ("26629437692e", "0f833811c75f"),  #3311 (line in Coconut source)
    "ForeignImportJavascript.hs": ("6d359c15d3ce", "ec1b4ba6bb1f"),  #3312 (line in Coconut source)
    "GADTRecord.hs": ("405a120198a8", "7d8c0955b3d8"),  #3313 (line in Coconut source)
    "GADTRecord2.hs": ("0073465c7c04", "49788e43f6b5"),  #3314 (line in Coconut source)
    "GadtDeriving.hs": ("4fbb51b8e468", "2993af580265"),  #3315 (line in Coconut source)
    "GadtRecordFields.hs": ("1bd9b9c7c04e", "9486ce21e674"),  #3316 (line in Coconut source)
    "GadtStrictness.hs": ("119ff793fcbb", "974293c50125"),  #3317 (line in Coconut source)
    "GenericTree.hs": ("80444a6a4bde", "c4db4cc6ccd4"),  #3318 (line in Coconut source)
    "GhcDeriving.hs": ("7ff3b06c5c24", "e29df1cbb602"),  #3319 (line in Coconut source)
    "GroupKeyword.hs": ("1460a6edee21", "ac314f1d0823"),  #3320 (line in Coconut source)
    "HaddockComments.hs": ("eeb6191bcfba", "d9300b43367a"),  #3321 (line in Coconut source)
    "HappyDoAction.hs": ("c7dbbd1b71c9", "afaac3ee9049"),  #3322 (line in Coconut source)
    "HashOperator.hs": ("c9155aa7ca43", "ef9dd5814f63"),  #3323 (line in Coconut source)
    "HaskellParser.hs": ("ea76312736fe", "2ae9148096e1"),  #3324 (line in Coconut source)
    "HexPrec.hs": ("456347ca5e0b", "28d9956b757d"),  #3325 (line in Coconut source)
    "IfThenElseLayout.hs": ("505d442b8646", "ac330ea2911b"),  #3326 (line in Coconut source)
    "IllDataTypeDecl.hs": ("07c6cd7112bd", "c4c1cd73a5d6"),  #3327 (line in Coconut source)
    "ImplicitWhereBlocks.hs": ("9b619bff3132", "e29125f2672f"),  #3328 (line in Coconut source)
    "ImportQualifiedPost.hs": ("451197ea6bf2", "f320eeafcd4a"),  #3329 (line in Coconut source)
    "IndentedModule1.hs": ("fb304e621f4e", "41117f21d710"),  #3330 (line in Coconut source)
    "IndentedModule2.hs": ("ad0ffe7b0f86", "41117f21d710"),  #3331 (line in Coconut source)
    "IndentedTopLevelWhere.hs": ("cabc25a38185", "5eee7671d750"),  #3332 (line in Coconut source)
    "IndentedWhere.hs": ("25fbfe0ce4e3", "d2a3061a1780"),  #3333 (line in Coconut source)
    "IndentedWhereBlock.hs": ("af090c62de2b", "bd3f9440020b"),  #3334 (line in Coconut source)
    "InfixApp.hs": ("901f73ee1733", "a47fc78b528f"),  #3335 (line in Coconut source)
    "InfixBang.hs": ("d15f27c00546", "15eb0743345b"),  #3336 (line in Coconut source)
    "InfixFunBind.hs": ("192d239a2829", "9582cccec8a3"),  #3337 (line in Coconut source)
    "InfixParser.hs": ("4b9612711093", "189b9be44c5c"),  #3338 (line in Coconut source)
    "InfixTypeMinus.hs": ("21cb2ed1cf9f", "6b20a3506710"),  #3339 (line in Coconut source)
    "InjectiveTypeFamilies.hs": ("9b44e527a26d", "0c92685269b3"),  #3340 (line in Coconut source)
    "InlineConlike.hs": ("52cdc5f15f55", "4e28774c8f1e"),  #3341 (line in Coconut source)
    "InstanceSigs.hs": ("a9944c1112b3", "210e81836c30"),  #3342 (line in Coconut source)
    "LambdaCase.hs": ("0724e0b6451a", "51b467dbe104"),  #3343 (line in Coconut source)
    "LanguagePragma.hs": ("0c0bf6aeed06", "a64e20b9c824"),  #3344 (line in Coconut source)
    "Lib.hs": ("f76e90dc78d7", "11fed6ad30d6"),  #3345 (line in Coconut source)
    "LineOptionsPragma.hs": ("eb406e82df31", "5ee89f288a74"),  #3346 (line in Coconut source)
    "List2.hs": ("c8cfb2ae61a7", "d7cc7723db73"),  #3347 (line in Coconut source)
    "MagicHashN.hs": ("c811730aa379", "1b52a4170f0d"),  #3348 (line in Coconut source)
    "MagicHashUnboxedTuples.hs": ("66d6316173e2", "1f6841256021"),  #3349 (line in Coconut source)
    "MinimalPragma.hs": ("4c10f1cc7b2b", "983a28f196d8"),  #3350 (line in Coconut source)
    "MultiCtxt.hs": ("55d649e0ad88", "45940a94f260"),  #3351 (line in Coconut source)
    "MultiLinePragma.hs": ("4d6f4b77077f", "079efd818d8b"),  #3352 (line in Coconut source)
    "MultiParam.hs": ("e7735141a9aa", "4a1ef8eda4f3"),  #3353 (line in Coconut source)
    "MultiWayIf.hs": ("d03a41b9e379", "b291a89defb5"),  #3354 (line in Coconut source)
    "NPlusK.hs": ("fc7a5fc7edb0", "f92608969afe"),  #3355 (line in Coconut source)
    "NegPrimWordLiteral.hs": ("004079f5070f", "905cad0a10a3"),  #3356 (line in Coconut source)
    "NegativePatterns.hs": ("a675e7271b20", "5ad4bc6f1de3"),  #3357 (line in Coconut source)
    "NestedAsPat.hs": ("fbad7948b918", "3b73d98d0f1f"),  #3358 (line in Coconut source)
    "NoStartNumIdents.hs": ("c203a36450e1", "7c232340fd24"),  #3359 (line in Coconut source)
    "NonDecreasing.hs": ("a9d4b42eac30", "1e4317232744"),  #3360 (line in Coconut source)
    "Nounpack2.hs": ("2eeb9182cf6f", "8acbeac7696b"),  #3361 (line in Coconut source)
    "OptionsPragma.hs": ("629d7b4a4a36", "1155d505ac4e"),  #3362 (line in Coconut source)
    "Overlapable.hs": ("8b0e064d67bc", "7b95c2d40f36"),  #3363 (line in Coconut source)
    "Overlapping.hs": ("f349dbd551e1", "57c0eb1a405f"),  #3364 (line in Coconut source)
    "OverloadedLabels.hs": ("49ef45494317", "45ae5953c795"),  #3365 (line in Coconut source)
    "PackageImports.hs": ("bc89ae576ec3", "786b6b980df3"),  #3366 (line in Coconut source)
    "PackageImportsMissing.hs": ("a1f1e6001b5d", "a6b0b6fbb18e"),  #3367 (line in Coconut source)
    "ParallelArrays.hs": ("87f479d79ea5", "d21ebc5ad13a"),  #3368 (line in Coconut source)
    "ParallelArrays2.hs": ("c4ff55d36552", "0bcb2fa7058d"),  #3369 (line in Coconut source)
    "ParallelListComp.hs": ("faae46a2882a", "f0b91633d2f8"),  #3370 (line in Coconut source)
    "ParenFunBind.hs": ("4c683d8cb42e", "cdd9f9302ee8"),  #3371 (line in Coconut source)
    "PartialSignatures.hs": ("c1319d720a17", "da380c3325e7"),  #3372 (line in Coconut source)
    "PatSynFix.hs": ("4351fbc6ff78", "d4b3d4fc1691"),  #3373 (line in Coconut source)
    "PatternSplice.hs": ("9b3b9a43257d", "c1e838291b1f"),  #3374 (line in Coconut source)
    "PatternSynonymImport.hs": ("69daa4308934", "673d33c4c35d"),  #3375 (line in Coconut source)
    "PatternSynonymSignatures.hs": ("af5275a31fd9", "3c5865ac3b23"),  #3376 (line in Coconut source)
    "PatternSynonyms.hs": ("b6c26e5d97c8", "056259b298dc"),  #3377 (line in Coconut source)
    "PatternSynonyms2.hs": ("4990fe896845", "dd94439f1cc8"),  #3378 (line in Coconut source)
    "PatternSynonyms3.hs": ("5755096a6f07", "ac93c73df092"),  #3379 (line in Coconut source)
    "PolyKindSigs.hs": ("5dfa25e71f71", "e07e8b8497c2"),  #3380 (line in Coconut source)
    "PolyKinds.hs": ("427a6dd7ca60", "09aa477fc733"),  #3381 (line in Coconut source)
    "Ppr048.hs": ("c173e8bba5c1", "0385d381d17f"),  #3382 (line in Coconut source)
    "PrimitiveIntHexLiteral.hs": ("717204075f46", "4deef9940447"),  #3383 (line in Coconut source)
    "PromotedSpace.hs": ("15487bbf4f6e", "12c000b7cd1a"),  #3384 (line in Coconut source)
    "QQType.hs": ("4ad42ff051dc", "2a2b44d71ef6"),  #3385 (line in Coconut source)
    "QualifiedDot.hs": ("1f020d620dcc", "87b5eab6e8e5"),  #3386 (line in Coconut source)
    "QualifiedQQuote.hs": ("084189591117", "8b1d0405cf91"),  #3387 (line in Coconut source)
    "QualifiedRecordfieldPuns.hs": ("9d2f90c7307c", "98e3b71261ca"),  #3388 (line in Coconut source)
    "QuantifiedConstraints.hs": ("bdd467b3fec3", "a4e87570d606"),  #3389 (line in Coconut source)
    "QuasiQuoteLines.hs": ("74ab77659b54", "3510818dbe14"),  #3390 (line in Coconut source)
    "QuasiQuoteOld.hs": ("e7a4c5f0ec36", "3510818dbe14"),  #3391 (line in Coconut source)
    "QuasiQuoteQual2.hs": ("8c468d7643ba", "31da6c6e0f85"),  #3392 (line in Coconut source)
    "QuasiQuoteSplice.hs": ("219056848247", "facb94bd17dd"),  #3393 (line in Coconut source)
    "QuasiQuoteToplevel.hs": ("aed723b59c52", "622da1edd0c3"),  #3394 (line in Coconut source)
    "QuasiQuoteUnit.hs": ("f29828e72a02", "7d9d0bcccf66"),  #3395 (line in Coconut source)
    "RCategory.hs": ("2c75c99e8e39", "aa409a3ad1e6"),  #3396 (line in Coconut source)
    "RCategory2.hs": ("128c05203196", "25a77748d7d8"),  #3397 (line in Coconut source)
    "RCategory3.hs": ("8a43c3b5486e", "0d6818e9ba82"),  #3398 (line in Coconut source)
    "ReadP.hs": ("ce1347129001", "f53216869e35"),  #3399 (line in Coconut source)
    "RecordInfixSelector.hs": ("68708b57ad61", "a077a66aedcf"),  #3400 (line in Coconut source)
    "RecordPatternSynonyms.hs": ("600eaa60beb1", "9999656435b0"),  #3401 (line in Coconut source)
    "RecordPuns.hs": ("620433455dd9", "ed3595adfa67"),  #3402 (line in Coconut source)
    "RecordWildcard.hs": ("efa4c23745b1", "36f39dd621aa"),  #3403 (line in Coconut source)
    "RecordWildcardError.hs": ("4034b26f72fa", "0a57a3e587ab"),  #3404 (line in Coconut source)
    "RecursiveDo.hs": ("392c8de7a106", "e7c1c7ae609b"),  #3405 (line in Coconut source)
    "RegularPatterns.hs": ("468d4d32de98", "5c59158c0633"),  #3406 (line in Coconut source)
    "RelaxedDo.hs": ("8e00438f8b4f", "02b73f85192a"),  #3407 (line in Coconut source)
    "RoleAnnotations.hs": ("f50a6445262b", "b0bf2281f574"),  #3408 (line in Coconut source)
    "RoleAnnotations2.hs": ("08b485eda111", "ef6027c61e42"),  #3409 (line in Coconut source)
    "Rules.hs": ("acf245d2a4aa", "9ad0803fac10"),  #3410 (line in Coconut source)
    "SCCPragmas.hs": ("6493490ea2e5", "15c3af73c769"),  #3411 (line in Coconut source)
    "SafeImports1.hs": ("14614eedf139", "073817d317fb"),  #3412 (line in Coconut source)
    "SafeImports2.hs": ("28b6f91939eb", "715692302113"),  #3413 (line in Coconut source)
    "SafeImports3.hs": ("f44084ed5aa3", "d22de67f28b4"),  #3414 (line in Coconut source)
    "ScopedTypeVariables.hs": ("f04ca84f523e", "3e3f4a97fb2d"),  #3415 (line in Coconut source)
    "SimpleDeriving.hs": ("4d9480cba6ef", "a4c03c1be5d1"),  #3416 (line in Coconut source)
    "SingleClassAsst.hs": ("60d35c662339", "a17a347bd9fc"),  #3417 (line in Coconut source)
    "SpecializeInstance.hs": ("303eb92e7b67", "7bbb29285f34"),  #3418 (line in Coconut source)
    "SpecializePhaseControl.hs": ("5d6d1538329c", "8cca69d305fd"),  #3419 (line in Coconut source)
    "StarInType.hs": ("57a03ca8ba70", "5443d2f797b0"),  #3420 (line in Coconut source)
    "T11727.hs": ("91eb83d69821", "e790e0a598d3"),  #3421 (line in Coconut source)
    "T13050.hs": ("8602493192e7", "f3bd38dccded"),  #3422 (line in Coconut source)
    "T326.hs": ("0a6bca13cbf2", "2535e6a4d933"),  #3423 (line in Coconut source)
    "THTSplices.hs": ("7824b09fac7e", "40d9881c591e"),  #3424 (line in Coconut source)
    "THTypedSplices.hs": ("1ccb15938c95", "ac7e84ffca0d"),  #3425 (line in Coconut source)
    "THTypes.hs": ("00a95e18eb54", "072d0f1b076a"),  #3426 (line in Coconut source)
    "TabWhitespace.hs": ("55b8888448cc", "01ba4719c80b"),  #3427 (line in Coconut source)
    "TemplateHaskellQuotedNames.hs": ("affce6cca352", "418676323cee"),  #3428 (line in Coconut source)
    "TensorTests.hs": ("0b102a537b62", "5de62b086574"),  #3429 (line in Coconut source)
    "Testing.hs": ("b8d572af9576", "aedc0898fd48"),  #3430 (line in Coconut source)
    "TrailingWhere.hs": ("d94b119ddd14", "b5ef2b6a98bf"),  #3431 (line in Coconut source)
    "TrailingWhere2.hs": ("cdfc7de2189f", "103b9d4f8922"),  #3432 (line in Coconut source)
    "TrailingWhere3.hs": ("ea9e3f168ad9", "d719b8d08a14"),  #3433 (line in Coconut source)
    "TupleSections.hs": ("3bed761c4c72", "51ce9d175614"),  #3434 (line in Coconut source)
    "TyQuasiQuote.hs": ("0844b562942a", "46c41c20acbe"),  #3435 (line in Coconut source)
    "TySplice.hs": ("5cd1afe9ab0e", "d74390b7a363"),  #3436 (line in Coconut source)
    "TySplice2.hs": ("7984c261455e", "353602b7cf4a"),  #3437 (line in Coconut source)
    "TySplice3.hs": ("fa1a1ab1270e", "03a706def599"),  #3438 (line in Coconut source)
    "TySplice4.hs": ("aa2f87c8b1b0", "fb0a57aefbc2"),  #3439 (line in Coconut source)
    "TypeEqualityParen.hs": ("5f5e070dc0cc", "be2167e493d8"),  #3440 (line in Coconut source)
    "TypeErrorMessage.hs": ("a96631556972", "a638e1f26531"),  #3441 (line in Coconut source)
    "TypeFunctions.hs": ("dcc88753ca31", "587059670479"),  #3442 (line in Coconut source)
    "TypeInstances.hs": ("01bf193ab9c3", "080f4ddd657b"),  #3443 (line in Coconut source)
    "TypeListCons.hs": ("a6d71220cf30", "b1f294086521"),  #3444 (line in Coconut source)
    "TypeOperatorAsVariable.hs": ("a959e2df7137", "284edfda4852"),  #3445 (line in Coconut source)
    "TypeOperatorsTest.hs": ("cb4fd392dc4a", "4bc91397f685"),  #3446 (line in Coconut source)
    "UnboxedSingleton.hs": ("8d6d4ea8ffe2", "5a7cc6f2fae1"),  #3447 (line in Coconut source)
    "UnboxedTuples.hs": ("3c5e04b5c609", "a2de743d277d"),  #3448 (line in Coconut source)
    "Unicode.hs": ("2294d18dc946", "49617591a22c"),  #3449 (line in Coconut source)
    "Unicode2.hs": ("507d75ffe685", "420e0595c739"),  #3450 (line in Coconut source)
    "UnicodeArrow.hs": ("40f251527760", "7324c62f0a6a"),  #3451 (line in Coconut source)
    "UnicodeIdents.hs": ("84fee4c55db1", "e65acdfce62d"),  #3452 (line in Coconut source)
    "UnicodeRelation.hs": ("fa707db284d4", "eacb6d27bb01"),  #3453 (line in Coconut source)
    "UnicodeSubscript.hs": ("d9fac13ff86e", "fc50dab5da85"),  #3454 (line in Coconut source)
    "UnicodeSuperscript.hs": ("91a939a76383", "dbe13f68c1f4"),  #3455 (line in Coconut source)
    "UnicodeSyntax.hs": ("d393ec78064a", "9476cff85586"),  #3456 (line in Coconut source)
    "UnindentedPragmaClose.hs": ("519b7555e638", "5a040673e205"),  #3457 (line in Coconut source)
    "Unpack.hs": ("1002c59dc867", "c8e822e16cb0"),  #3458 (line in Coconut source)
    "ViewPatterns.hs": ("588f72e6c23d", "4da8bdf90218"),  #3459 (line in Coconut source)
    "Vta1.hs": ("2d468b5289ef", "0902806e7940"),  #3460 (line in Coconut source)
    "Vta2.hs": ("b26f0aa2b14b", "ce089bdb6c6c"),  #3461 (line in Coconut source)
    "WhereBlock.hs": ("d8f0b9a9f208", "090a35dcc305"),  #3462 (line in Coconut source)
    "WildcardTyFam.hs": ("a9c47c93ef75", "470e477bb14f"),  #3463 (line in Coconut source)
    "brackets.hs": ("e0af2d3609b5", "d5eee613d046"),  #3464 (line in Coconut source)
    "completesig01.hs": ("d8e1fcdaeedb", "b74c4d641b4f"),  #3465 (line in Coconut source)
    "t403.hs": ("bd5bad48d0bd", "6aa2a106c76d"),  #3466 (line in Coconut source)
    "t412.hs": ("7e37c23d8293", "f8b89d5ed1b9")}  #3467 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #3244 (line in Coconut source)
