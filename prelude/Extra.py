#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd6cb6f8f

# Compiled with Coconut version 3.4.0-post_dev13
# This file was compiled from ../prelude-source/Extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Extra (the extra package): everything that the extra package adds, from all of its
modules (Control.Monad.Extra, Data.List.Extra, System.IO.Extra, ...).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev13', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



from prelude.Control.Concurrent.Extra import withNumCapabilities  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import once  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import onceFork  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import Lock  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import newLock  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import withLock  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import withLockTry  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import Var  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import newVar  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import readVar  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import writeVar  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import writeVar_  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import modifyVar  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import modifyVar_  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import withVar  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import Barrier  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import newBarrier  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import signalBarrier  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import waitBarrier  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Concurrent.Extra import waitBarrierMaybe  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Control.Exception.Extra import retry  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import retryBool  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import errorWithoutStackTrace  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import showException  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import stringException  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import errorIO  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import assertIO  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import ignore  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import catch_  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import handle_  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import try_  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import catchJust_  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import handleJust_  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import tryJust_  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import catchBool  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import handleBool  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Exception.Extra import tryBool  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Control.Monad.Extra import whenJust  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import whenJustM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import pureIf  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import whenMaybe  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import whenMaybeM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import unit  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import maybeM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import fromMaybeM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import eitherM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import guarded  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import guardedA  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import loop  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import loopM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import whileM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import whileJustM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import untilJustM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import partitionM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import concatMapM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import concatForM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import mconcatMapM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import mapMaybeM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import findM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import firstJustM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import fold1M  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import fold1M_  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import whenM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import unlessM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import ifM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import notM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import orM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import andM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import anyM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import allM  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import _coconut_op_U7c_U7c_U5e  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Control.Monad.Extra import _coconut_op_U26_U26_U5e  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Data.Either.Extra import fromLeft  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Data.Either.Extra import fromRight  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Data.Either.Extra import fromEither  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Data.Either.Extra import fromLeft_  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Data.Either.Extra import fromRight_  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Data.Either.Extra import eitherToMaybe  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Data.Either.Extra import maybeToEither  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Data.Either.Extra import mapLeft  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Data.Either.Extra import mapRight  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Data.Foldable.Extra import notNull  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.Foldable.Extra import sum_  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.Foldable.Extra import product_  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.Foldable.Extra import sumOn_  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.Foldable.Extra import productOn_  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.Foldable.Extra import compareLength  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.IORef.Extra import writeIORef_  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Data.IORef.Extra import atomicWriteIORef_  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Data.IORef.Extra import atomicModifyIORef_  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Data.List.Extra import lower  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import upper  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import trim  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import trimStart  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import trimEnd  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import word1  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import line1  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import escapeHTML  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import escapeJSON  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import unescapeHTML  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import unescapeJSON  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import dropEnd  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import takeEnd  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import splitAtEnd  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import breakEnd  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import spanEnd  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import dropWhileEnd_  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import takeWhileEnd  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import stripSuffix  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import stripInfix  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import stripInfixEnd  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import dropPrefix  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import dropSuffix  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import wordsBy  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import linesBy  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import breakOn  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import breakOnEnd  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import splitOn  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import split  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import chunksOf  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import headDef  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import lastDef  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import list_  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import unsnoc  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import cons  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import snoc  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import drop1  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import dropEnd1  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import mconcatMap  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import comparingLength  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import enumerate  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import groupSort  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import groupSortOn  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import groupSortBy  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import nubOrd  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import nubOrdBy  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import nubOrdOn  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import nubOn  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import groupOn  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import groupOnKey  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import nubSort  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import nubSortBy  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import nubSortOn  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import maximumOn  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import minimumOn  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import disjoint  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import disjointOrd  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import disjointOrdBy  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import allSame  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import anySame  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import repeatedly  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import repeatedlyNE  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import firstJust  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import concatUnzip  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import concatUnzip3  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import zipFrom  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import zipWithFrom  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import zipWithLongest  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import replace  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import merge  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import mergeBy  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.List.Extra import _coconut_op_U21_U3f  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Data.Monoid.Extra import mwhen  # NOQA (re-exported)  #182 (line in Coconut source)
from prelude.Data.Tuple.Extra import first  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import second  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import dupe  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import both  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import firstM  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import secondM  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import fst3  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import snd3  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import thd3  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import first3  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import second3  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import third3  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import curry3  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import uncurry3  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import _coconut_op_U2a_U2a_U2a  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Tuple.Extra import _coconut_op_U26_U26_U26  # NOQA (re-exported)  #185 (line in Coconut source)
from prelude.Data.Version.Extra import readVersion  # NOQA (re-exported)  #203 (line in Coconut source)
from prelude.Numeric.Extra import showDP  # NOQA (re-exported)  #206 (line in Coconut source)
from prelude.Numeric.Extra import intToDouble  # NOQA (re-exported)  #206 (line in Coconut source)
from prelude.Numeric.Extra import intToFloat  # NOQA (re-exported)  #206 (line in Coconut source)
from prelude.Numeric.Extra import floatToDouble  # NOQA (re-exported)  #206 (line in Coconut source)
from prelude.Numeric.Extra import doubleToFloat  # NOQA (re-exported)  #206 (line in Coconut source)
from prelude.System.Directory.Extra import createDirectoryPrivate  # NOQA (re-exported)  #213 (line in Coconut source)
from prelude.System.Directory.Extra import listContents  # NOQA (re-exported)  #213 (line in Coconut source)
from prelude.System.Directory.Extra import listDirectories  # NOQA (re-exported)  #213 (line in Coconut source)
from prelude.System.Directory.Extra import listFiles  # NOQA (re-exported)  #213 (line in Coconut source)
from prelude.System.Directory.Extra import listFilesInside  # NOQA (re-exported)  #213 (line in Coconut source)
from prelude.System.Directory.Extra import listFilesRecursive  # NOQA (re-exported)  #213 (line in Coconut source)
from prelude.System.IO.Extra import captureOutput  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import withBuffering  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import readFileEncoding  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import readFileUTF8  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import readFileBinary  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import readFile_  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import readFileEncoding_  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import readFileUTF8_  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import readFileBinary_  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import writeFileEncoding  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import writeFileUTF8  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import writeFileBinary  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import withTempFile  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import withTempDir  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import newTempFile  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import newTempDir  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import newTempFileWithin  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import newTempDirWithin  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.IO.Extra import fileEq  # NOQA (re-exported)  #221 (line in Coconut source)
from prelude.System.Info.Extra import isWindows  # NOQA (re-exported)  #242 (line in Coconut source)
from prelude.System.Info.Extra import isMac  # NOQA (re-exported)  #242 (line in Coconut source)
from prelude.System.Process.Extra import system_  # NOQA (re-exported)  #246 (line in Coconut source)
from prelude.System.Process.Extra import systemOutput  # NOQA (re-exported)  #246 (line in Coconut source)
from prelude.System.Process.Extra import systemOutput_  # NOQA (re-exported)  #246 (line in Coconut source)
from prelude.System.Time.Extra import Seconds  # NOQA (re-exported)  #251 (line in Coconut source)
from prelude.System.Time.Extra import sleep  # NOQA (re-exported)  #251 (line in Coconut source)
from prelude.System.Time.Extra import timeout  # NOQA (re-exported)  #251 (line in Coconut source)
from prelude.System.Time.Extra import showDuration  # NOQA (re-exported)  #251 (line in Coconut source)
from prelude.System.Time.Extra import offsetTime  # NOQA (re-exported)  #251 (line in Coconut source)
from prelude.System.Time.Extra import offsetTimeIncrease  # NOQA (re-exported)  #251 (line in Coconut source)
from prelude.System.Time.Extra import duration  # NOQA (re-exported)  #251 (line in Coconut source)
from prelude.Data.List.NonEmpty.Extra import appendl  # NOQA (re-exported)  #260 (line in Coconut source)
from prelude.Data.List.NonEmpty.Extra import appendr  # NOQA (re-exported)  #260 (line in Coconut source)
from prelude.Data.List.NonEmpty.Extra import maximum1  # NOQA (re-exported)  #260 (line in Coconut source)
from prelude.Data.List.NonEmpty.Extra import minimum1  # NOQA (re-exported)  #260 (line in Coconut source)
from prelude.Data.List.NonEmpty.Extra import maximumBy1  # NOQA (re-exported)  #260 (line in Coconut source)
from prelude.Data.List.NonEmpty.Extra import minimumBy1  # NOQA (re-exported)  #260 (line in Coconut source)
from prelude.Data.List.NonEmpty.Extra import maximumOn1  # NOQA (re-exported)  #260 (line in Coconut source)
from prelude.Data.List.NonEmpty.Extra import minimumOn1  # NOQA (re-exported)  #260 (line in Coconut source)


__all__ = ["withNumCapabilities", "once", "onceFork", "Lock", "newLock", "withLock", "withLockTry", "Var", "newVar", "readVar", "writeVar", "writeVar_", "modifyVar", "modifyVar_", "withVar", "Barrier", "newBarrier", "signalBarrier", "waitBarrier", "waitBarrierMaybe", "retry", "retryBool", "errorWithoutStackTrace", "showException", "stringException", "errorIO", "assertIO", "ignore", "catch_", "handle_", "try_", "catchJust_", "handleJust_", "tryJust_", "catchBool", "handleBool", "tryBool", "whenJust", "whenJustM", "pureIf", "whenMaybe", "whenMaybeM", "unit", "maybeM", "fromMaybeM", "eitherM", "guarded", "guardedA", "loop", "loopM", "whileM", "whileJustM", "untilJustM", "partitionM", "concatMapM", "concatForM", "mconcatMapM", "mapMaybeM", "findM", "firstJustM", "fold1M", "fold1M_", "whenM", "unlessM", "ifM", "notM", "orM", "andM", "anyM", "allM", "fromLeft", "fromRight", "fromEither", "fromLeft_", "fromRight_", "eitherToMaybe", "maybeToEither", "mapLeft", "mapRight", "notNull", "sum_", "product_", "sumOn_", "productOn_", "compareLength", "writeIORef_", "atomicWriteIORef_", "atomicModifyIORef_", "lower", "upper", "trim", "trimStart", "trimEnd", "word1", "line1", "escapeHTML", "escapeJSON", "unescapeHTML", "unescapeJSON", "dropEnd", "takeEnd", "splitAtEnd", "breakEnd", "spanEnd", "dropWhileEnd_", "takeWhileEnd", "stripSuffix", "stripInfix", "stripInfixEnd", "dropPrefix", "dropSuffix", "wordsBy", "linesBy", "breakOn", "breakOnEnd", "splitOn", "split", "chunksOf", "headDef", "lastDef", "list_", "unsnoc", "cons", "snoc", "drop1", "dropEnd1", "mconcatMap", "comparingLength", "enumerate", "groupSort", "groupSortOn", "groupSortBy", "nubOrd", "nubOrdBy", "nubOrdOn", "nubOn", "groupOn", "groupOnKey", "nubSort", "nubSortBy", "nubSortOn", "maximumOn", "minimumOn", "disjoint", "disjointOrd", "disjointOrdBy", "allSame", "anySame", "repeatedly", "repeatedlyNE", "firstJust", "concatUnzip", "concatUnzip3", "zipFrom", "zipWithFrom", "zipWithLongest", "replace", "merge", "mergeBy", "mwhen", "first", "second", "dupe", "both", "firstM", "secondM", "fst3", "snd3", "thd3", "first3", "second3", "third3", "curry3", "uncurry3", "readVersion", "showDP", "intToDouble", "intToFloat", "floatToDouble", "doubleToFloat", "createDirectoryPrivate", "listContents", "listDirectories", "listFiles", "listFilesInside", "listFilesRecursive", "captureOutput", "withBuffering", "readFileEncoding", "readFileUTF8", "readFileBinary", "readFile_", "readFileEncoding_", "readFileUTF8_", "readFileBinary_", "writeFileEncoding", "writeFileUTF8", "writeFileBinary", "withTempFile", "withTempDir", "newTempFile", "newTempDir", "newTempFileWithin", "newTempDirWithin", "fileEq", "isWindows", "isMac", "system_", "systemOutput", "systemOutput_", "Seconds", "sleep", "timeout", "showDuration", "offsetTime", "offsetTimeIncrease", "duration", "appendl", "appendr", "maximum1", "minimum1", "maximumBy1", "minimumBy1", "maximumOn1", "minimumOn1", "_coconut_op_U7c_U7c_U5e", "_coconut_op_U26_U26_U5e", "_coconut_op_U2a_U2a_U2a", "_coconut_op_U26_U26_U26", "_coconut_op_U21_U3f"]  #272 (line in Coconut source)
