#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8966474e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Streaming/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Streaming (the streaming package): sequences of steps with actions in
between, which can be split, joined, and grouped without collecting them.

A Stream[Of[A, T.Any], R] yields As, and then results in an R; it's what
Streaming.Prelude is about, which is meant to be imported qualified:

    import prelude.Streaming.Prelude as S

    S.each(range(10)) |> S.filter$(even) |> S.map$(.*2) |> S.sum_  # 40

    # the sum of each three
    S.each(range(10)) |> chunksOf$(3) |> mapped$(S.sum) |> S.print

In general, a stream's steps can be any functor, and in particular another
stream: chunksOf(100, stream) is a stream of streams, which nothing has to
hold in memory. The functions here are those that work for any of them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.base.classes import lift  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.classes import join  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.classes import liftA2  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.classes import liftIO  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Monad.Morph import embed  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Control.Applicative import liftA3  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Control.Monad import liftM  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Control.Monad import void  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Bifunctor import first  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Bifunctor import second  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Functor.Of import Of  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Data.Functor.Sum import InL  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Data.Functor.Sum import InR  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Data.Functor.Sum import Sum  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Streaming.Internal import Stream  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import chunksOf  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import concats  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import cutoff  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import cycles  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import decompose  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import delays  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import destroy  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import distribute  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import effect  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import expand  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import expandPost  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import groups  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import hoistUnexposed  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import inspect  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import interleaves  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import intercalates  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import iterT  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import iterTM  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import mapped  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import mappedPost  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import maps  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import mapsM  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import mapsMPost  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import mapsM_  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import mapsPost  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import never  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import repeats  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import repeatsM  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import replicates  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import run  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import separate  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import splitsAt  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import streamBuild  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import streamFold  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import takes  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import unfold  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import unseparate  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import untilJust  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import unzips  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import wrap  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import yields  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import zips  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import zipsWith  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Internal import zipsWith_  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Streaming.Prelude import lazily  # NOQA (re-exported)  #76 (line in Coconut source)
from prelude.Streaming.Prelude import strictly  # NOQA (re-exported)  #76 (line in Coconut source)


__all__ = [  #79 (line in Coconut source)
    "join",  #80 (line in Coconut source)
    "liftA2",  #81 (line in Coconut source)
    "embed",  #82 (line in Coconut source)
    "runIdentity",  #83 (line in Coconut source)
    "liftA3",  #84 (line in Coconut source)
    "liftM",  #85 (line in Coconut source)
    "void",  #86 (line in Coconut source)
    "bimap",  #87 (line in Coconut source)
    "first",  #88 (line in Coconut source)
    "second",  #89 (line in Coconut source)
    "Stream",  #90 (line in Coconut source)
    "chunksOf",  #91 (line in Coconut source)
    "concats",  #92 (line in Coconut source)
    "cutoff",  #93 (line in Coconut source)
    "cycles",  #94 (line in Coconut source)
    "decompose",  #95 (line in Coconut source)
    "delays",  #96 (line in Coconut source)
    "destroy",  #97 (line in Coconut source)
    "distribute",  #98 (line in Coconut source)
    "effect",  #99 (line in Coconut source)
    "expand",  #100 (line in Coconut source)
    "expandPost",  #101 (line in Coconut source)
    "groups",  #102 (line in Coconut source)
    "hoistUnexposed",  #103 (line in Coconut source)
    "inspect",  #104 (line in Coconut source)
    "interleaves",  #105 (line in Coconut source)
    "intercalates",  #106 (line in Coconut source)
    "iterT",  #107 (line in Coconut source)
    "iterTM",  #108 (line in Coconut source)
    "mapped",  #109 (line in Coconut source)
    "mappedPost",  #110 (line in Coconut source)
    "maps",  #111 (line in Coconut source)
    "mapsM",  #112 (line in Coconut source)
    "mapsMPost",  #113 (line in Coconut source)
    "mapsM_",  #114 (line in Coconut source)
    "mapsPost",  #115 (line in Coconut source)
    "never",  #116 (line in Coconut source)
    "repeats",  #117 (line in Coconut source)
    "repeatsM",  #118 (line in Coconut source)
    "replicates",  #119 (line in Coconut source)
    "run",  #120 (line in Coconut source)
    "separate",  #121 (line in Coconut source)
    "splitsAt",  #122 (line in Coconut source)
    "streamBuild",  #123 (line in Coconut source)
    "streamFold",  #124 (line in Coconut source)
    "takes",  #125 (line in Coconut source)
    "unfold",  #126 (line in Coconut source)
    "unseparate",  #127 (line in Coconut source)
    "untilJust",  #128 (line in Coconut source)
    "unzips",  #129 (line in Coconut source)
    "wrap",  #130 (line in Coconut source)
    "yields",  #131 (line in Coconut source)
    "zips",  #132 (line in Coconut source)
    "zipsWith",  #133 (line in Coconut source)
    "zipsWith_",  #134 (line in Coconut source)
    "Of",  #135 (line in Coconut source)
    "lazily",  #136 (line in Coconut source)
    "strictly",  #137 (line in Coconut source)
    "hoist",  #138 (line in Coconut source)
    "lift",  #139 (line in Coconut source)
    "liftIO",  #140 (line in Coconut source)
    "Compose",  #141 (line in Coconut source)
    "Sum",  #142 (line in Coconut source)
    "InL",  #143 (line in Coconut source)
    "InR",  #144 (line in Coconut source)
    "Identity"]  #145 (line in Coconut source)
