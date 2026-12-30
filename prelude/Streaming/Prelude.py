#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6d9c5bb

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../prelude-source/Streaming/Prelude.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Streaming.Prelude (from the streaming package): streams of elements,
Stream[Of[A, T.Any], R], which yield As and then result in an R. Most of the
names are also list functions, so import it qualified:

    import prelude.Streaming.Prelude as S

    S.each([1, 2, 3]) |> S.map$(.+1) |> S.toList_         # pure([2, 3, 4])
    S.stdinLn |> S.takeWhile$(.!="") |> S.length_         # an IO[int]

The folds run a stream, and result in both what they made of it and its own
result, as an Of, so that they can be used on the streams in a stream of
streams: S.each(xs) |> chunksOf$(2) |> mapped$(S.sum). The ones whose names
end in an underscore leave out the stream's result.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
    from __coconut__ import MYPY, _coconut_after_mypy
    if MYPY:
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

import prelude.base.inttree as _inttree  #19 (line in Coconut source)
from prelude.base.classes import ByType  #20 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import lift  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import liftIO  #20 (line in Coconut source)
from prelude.base.classes import mappend  #20 (line in Coconut source)
from prelude.base.classes import mempty  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.do_notation import do  #30 (line in Coconut source)
from prelude.base.enum import enumFrom as _enumFrom  #31 (line in Coconut source)
from prelude.base.enum import enumFromThen as _enumFromThen  #31 (line in Coconut source)
from prelude.base.foldable import toList as _items  #32 (line in Coconut source)
from prelude.base.io import IO  #33 (line in Coconut source)
from prelude.base.io import print as _print  #33 (line in Coconut source)
from prelude.base.io import putStrLn  #33 (line in Coconut source)
from prelude.base.show import show as _show  #34 (line in Coconut source)
from prelude.base.types import GT  #35 (line in Coconut source)
from prelude.base.types import Either  #35 (line in Coconut source)
from prelude.base.types import Just  #35 (line in Coconut source)
from prelude.base.types import Left  #35 (line in Coconut source)
from prelude.base.types import Maybe  #35 (line in Coconut source)
from prelude.base.types import Nothing  #35 (line in Coconut source)
from prelude.base.types import Ordering  #35 (line in Coconut source)
from prelude.base.types import Right  #35 (line in Coconut source)
from prelude.base.types import Unit  #35 (line in Coconut source)
from prelude.base.types import compare  #35 (line in Coconut source)
from prelude.base.types import nothing  #35 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #48 (line in Coconut source)
from prelude.Control.Exception import try_  #49 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #50 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #51 (line in Coconut source)
from prelude.Data.Functor.Of import Of  #52 (line in Coconut source)
from prelude.Data.Functor.Sum import InL  #53 (line in Coconut source)
from prelude.Data.Functor.Sum import InR  #53 (line in Coconut source)
from prelude.Data.Functor.Sum import Sum  #53 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import allocate  #54 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import release  #54 (line in Coconut source)
from prelude.Streaming.Internal import Delay  #55 (line in Coconut source)
from prelude.Streaming.Internal import Effect  #55 (line in Coconut source)
from prelude.Streaming.Internal import Return  #55 (line in Coconut source)
from prelude.Streaming.Internal import Step  #55 (line in Coconut source)
from prelude.Streaming.Internal import Stream  #55 (line in Coconut source)
from prelude.Streaming.Internal import _split_layers  #55 (line in Coconut source)
from prelude.Streaming.Internal import asStream  #55 (line in Coconut source)
from prelude.Streaming.Internal import cycles  #55 (line in Coconut source)
from prelude.Streaming.Internal import expose  #55 (line in Coconut source)
from prelude.Streaming.Internal import inspect  #55 (line in Coconut source)
from prelude.Streaming.Internal import mapped  #55 (line in Coconut source)
from prelude.Streaming.Internal import maps  #55 (line in Coconut source)
from prelude.Streaming.Internal import onwards  #55 (line in Coconut source)
from prelude.Streaming.Internal import repeats  #55 (line in Coconut source)
from prelude.Streaming.Internal import separate  #55 (line in Coconut source)
from prelude.Streaming.Internal import splitsAt  #55 (line in Coconut source)
from prelude.Streaming.Internal import takes  #55 (line in Coconut source)
from prelude.Streaming.Internal import through  #55 (line in Coconut source)
from prelude.Streaming.Internal import zipsWith_  #55 (line in Coconut source)
from prelude.Streaming.Internal import mappedPost  # NOQA (re-exported)  #76 (line in Coconut source)
from prelude.Streaming.Internal import mapsPost  # NOQA (re-exported)  #76 (line in Coconut source)
from prelude.Streaming.Internal import switch  # NOQA (re-exported)  #76 (line in Coconut source)
from prelude.Streaming.Internal import unseparate  # NOQA (re-exported)  #76 (line in Coconut source)
from prelude.System.IO import Handle  #86 (line in Coconut source)
from prelude.System.IO import ReadMode  #86 (line in Coconut source)
from prelude.System.IO import WriteMode  #86 (line in Coconut source)
from prelude.System.IO import hClose  #86 (line in Coconut source)
from prelude.System.IO import openFile  #86 (line in Coconut source)
from prelude.System.IO import hGetLine  #86 (line in Coconut source)
from prelude.System.IO import hIsEOF  #86 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #86 (line in Coconut source)
from prelude.System.IO import stdin  #86 (line in Coconut source)
from prelude.System.IO import stdout  #86 (line in Coconut source)
from prelude.System.IO import withFile  #86 (line in Coconut source)
from prelude.Text.Read import readMaybe  #99 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #101 (line in Coconut source)
if TYPE_CHECKING:  #101 (line in Coconut source)
    _Of = _coconut.TypeAliasType("_Of", 'Stream[Of[_coconut_typevar_A_0, T.Any], T.Any]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    _Of = _coconut_type_alias('_Of', 'Stream[Of[_coconut_typevar_A_0, T.Any], T.Any]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #101 (line in Coconut source)

if TYPE_CHECKING:  #102 (line in Coconut source)
    _Any = _coconut.TypeAliasType("_Any", 'Stream[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    _Any = _coconut_type_alias('_Any', 'Stream[T.Any, T.Any]', _coconut.globals())  #102 (line in Coconut source)



@_coconut_tco  #105 (line in Coconut source)
def _step(x: T.Any, rest: T.Any) -> _Any:  #105 (line in Coconut source)
    return _coconut_tail_call_of(Step)(Of(x, rest))  #105 (line in Coconut source)


# Pairs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #105 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #111 (line in Coconut source)

def fst_(pair: Of[_coconut_typevar_A_1, T.Any]) -> _coconut_typevar_A_1:  #111 (line in Coconut source)
    """fst' :: Of a b -> a"""  #112 (line in Coconut source)
    return pair.elem  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fst_)  #111 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #116 (line in Coconut source)

def snd_(pair: Of[T.Any, _coconut_typevar_B_0]) -> _coconut_typevar_B_0:  #116 (line in Coconut source)
    """snd' :: Of a b -> b"""  #117 (line in Coconut source)
    return pair.rest  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snd_)  #116 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #121 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #121 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def mapOf(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1], pair: Of[_coconut_typevar_A_2, _coconut_typevar_R_0]) -> Of[_coconut_typevar_B_1, _coconut_typevar_R_0]:  #121 (line in Coconut source)
    """mapOf :: (a -> b) -> Of a r -> Of b r"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(Of)(func(pair.elem), pair.rest)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapOf)  #121 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _first(func: _coconut.typing.Callable[[T.Any], T.Any], pair: Of[T.Any, T.Any]) -> T.Any:  #126 (line in Coconut source)
    """
    _first :: Functor f => (a -> f a') -> Of a b -> f (Of a' b)
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(Of, {1: pair.rest}, 2, ()), func(pair.elem))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _second(func: _coconut.typing.Callable[[T.Any], T.Any], pair: Of[T.Any, T.Any]) -> T.Any:  #133 (line in Coconut source)
    """
    _second :: Functor f => (b -> f b') -> Of a b -> f (Of a b')
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(Of, pair.elem), func(pair.rest))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_second)  #133 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #140 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #140 (line in Coconut source)

def lazily(pair: Of[_coconut_typevar_A_3, _coconut_typevar_B_2]) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_B_2]):  #140 (line in Coconut source)
    """lazily :: Of a b -> (a, b)"""  #141 (line in Coconut source)
    return (pair.elem, pair.rest)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazily)  #140 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #145 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def strictly(pair: (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_3])) -> Of[_coconut_typevar_A_4, _coconut_typevar_B_3]:  #145 (line in Coconut source)
    """strictly :: (a, b) -> Of a b"""  #146 (line in Coconut source)
    return _coconut_tail_call_of(Of)(*pair)  #147 (line in Coconut source)


# Making streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strictly)  #145 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def yield_(x: _coconut_typevar_A_5) -> Stream[Of[_coconut_typevar_A_5, T.Any], Unit]:  #153 (line in Coconut source)
    """
    yield :: Monad m => a -> Stream (Of a) m ()
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_step)(x, Return(()))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yield_)  #153 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def each(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> Stream[Of[_coconut_typevar_A_6, T.Any], Unit]:  #160 (line in Coconut source)
    """
    each :: (Monad m, Foldable f) => f a -> Stream (Of a) m ()
    -- xs can be infinite, and is only iterated over as far as it's needed
    """  #164 (line in Coconut source)
    items: T.Any = _items(xs)  #165 (line in Coconut source)
    if iter(items) is items:  #166 (line in Coconut source)
        return _coconut_tail_call_of(_each)(items)  #166 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _each(iter(items)))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(each)  #160 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _each(it: T.Iterator[T.Any]) -> _Any:  #169 (line in Coconut source)
    # (what's been taken from an iterator is remembered, as long as there's a
    # stream that begins there)
    return _coconut_tail_call_of(Delay)(memoize()(lambda: _pull(it)))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #169 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _pull(it: T.Iterator[T.Any]) -> _Any:  #175 (line in Coconut source)
    _coconut_case_match_to_0 = tuple(_coconut_iter_getitem(it, _coconut.slice(None, 1)))  #176 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #177 (line in Coconut source)
    if TYPE_CHECKING:  #177 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #177 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #177 (line in Coconut source)
        x = _coconut_sentinel  #177 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #177 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #177 (line in Coconut source)
        _coconut_case_match_check_0 = True  #177 (line in Coconut source)
    if _coconut_case_match_check_0:  #177 (line in Coconut source)
        x = _coconut_match_set_name_x  #177 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #177 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (x,)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #177 (line in Coconut source)
        return _coconut_tail_call_of(_step)(x, _each(it))  #178 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #179 (line in Coconut source)
        return _coconut_tail_call_of(Return)(())  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull)  #175 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def cons(x: _coconut_typevar_A_7, stream: T.Any) -> _Of[_coconut_typevar_A_7]:  #183 (line in Coconut source)
    """
    cons :: Monad m => a -> Stream (Of a) m r -> Stream (Of a) m r
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(_step)(x, stream)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def fromHandle(handle: Handle) -> Stream[Of[str, T.Any], Unit]:  #190 (line in Coconut source)
    """
    fromHandle :: MonadIO m => Handle -> Stream (Of String) m ()
    -- the lines of a handle, without their newlines
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(untilLeft)(liftIO(_next_line(handle)))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromHandle)  #190 (line in Coconut source)


@do  #198 (line in Coconut source)
async def _next_line(handle: Handle) -> IO[Either[Unit, str]]:  #199 (line in Coconut source)
    if await hIsEOF(handle):  #200 (line in Coconut source)
        return pure(Left(()))  #201 (line in Coconut source)
    return (fmap)(Right, hGetLine(handle))  #202 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_line)  #198 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #208 (line in Coconut source)
def iterate(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_A_8], x: _coconut_typevar_A_8) -> _Of[_coconut_typevar_A_8]:  #205 (line in Coconut source)
    """
    iterate :: Monad m => (a -> a) -> a -> Stream (Of a) m r
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(_step)(x, Delay(lambda: iterate(func, func(x))))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterate)  #205 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def iterateM(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> _Any:  #212 (line in Coconut source)
    """
    iterateM :: Monad m => (a -> m a) -> m a -> Stream (Of a) m r
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(Effect)(fmap(lambda x: _step(x, Delay(lambda: iterateM(func, func(x)))), m))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateM)  #212 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def repeat(x: _coconut_typevar_A_9) -> _Of[_coconut_typevar_A_9]:  #219 (line in Coconut source)
    """
    repeat :: Monad m => a -> Stream (Of a) m r
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(repeats)(Of(x, ()))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #219 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def repeatM(m: T.Any) -> _Any:  #226 (line in Coconut source)
    """
    repeatM :: Monad m => m a -> Stream (Of a) m r
    -- runs an action again and again, yielding its results
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(Effect)(fmap(lambda x: _step(x, Delay(lambda: repeatM(m))), m))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatM)  #226 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #234 (line in Coconut source)

@_coconut_tco  #237 (line in Coconut source)
def replicate(n: int, x: _coconut_typevar_A_10) -> Stream[Of[_coconut_typevar_A_10, T.Any], Unit]:  #234 (line in Coconut source)
    """
    replicate :: Monad m => Int -> a -> Stream (Of a) m ()
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(takes)(n, repeat(x))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def replicateM(n: int, m: T.Any) -> _Any:  #241 (line in Coconut source)
    """
    replicateM :: Monad m => Int -> m a -> Stream (Of a) m ()
    """  #244 (line in Coconut source)
    if n > 0:  #245 (line in Coconut source)
        return _coconut_tail_call_of(takes)(n, repeatM(m))  #245 (line in Coconut source)
    return _coconut_tail_call_of(Return)(())  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def untilLeft(m: T.Any) -> _Any:  #248 (line in Coconut source)
    """
    untilLeft :: Monad m => m (Either r a) -> Stream (Of a) m r
    -- yields what an action gives in a Right, until it gives a Left
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(unfoldr)(lambda _: fmap(_coconut_lambda_partial(fmap, lambda x: (x, ())), m), ())  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilLeft)  #248 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def untilRight(m: T.Any) -> _Any:  #256 (line in Coconut source)
    """
    untilRight :: Monad m => m (Either a r) -> Stream (Of a) m r
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(untilLeft)(fmap(_flipped, m))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilRight)  #256 (line in Coconut source)


if TYPE_CHECKING:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    def _flipped(result: Either[T.Any, T.Any]) -> Either[T.Any, T.Any]:  #263 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #263 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #263 (line in Coconut source)
                pass  #263 (line in Coconut source)
            else:  #263 (line in Coconut source)
                _coconut.match_must_be_total(result)  #263 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #265 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #265 (line in Coconut source)
            return Right(_coconut_case_x_0)  #265 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #266 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #266 (line in Coconut source)
            return Left(_coconut_case_x_1)  #266 (line in Coconut source)


        raise _coconut.NotImplementedError  #263 (line in Coconut source)
else:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[T.Any, T.Any]', "return": 'Either[T.Any, T.Any]'})  #263 (line in Coconut source)
    def _flipped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #263 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #263 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
        if not _coconut_match_check_0:  #265 (line in Coconut source)
            if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left):  #265 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #265 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_0 = True  #265 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #265 (line in Coconut source)
                        _coconut_match_check_0 = None  #265 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #265 (line in Coconut source)
            if _coconut_match_check_0:  #265 (line in Coconut source)
                x = _coconut_match_set_name_x  #265 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #265 (line in Coconut source)

        if not _coconut_match_check_0:  #266 (line in Coconut source)
            if _coconut_match_args_len == 1:  #266 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right):  #266 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #266 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_0 = True  #266 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #266 (line in Coconut source)
                        _coconut_match_check_0 = None  #266 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #266 (line in Coconut source)
            if _coconut_match_check_0:  #266 (line in Coconut source)
                x = _coconut_match_set_name_x  #266 (line in Coconut source)

                return _coconut_tail_call_of(Left)(x)  #266 (line in Coconut source)



        if not _coconut_match_check_0:  #263 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flipped', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #263 (line in Coconut source)




@_coconut_tco  #269 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> _Any:  #269 (line in Coconut source)
    """
    unfoldr :: Monad m => (s -> m (Either r (a, s))) -> s -> Stream (Of a) m r
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: Effect(fmap(_coconut_partial(_unfolded, func), func(seed))))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #269 (line in Coconut source)


if TYPE_CHECKING:  #276 (line in Coconut source)
    @_coconut_tco  #276 (line in Coconut source)
    def _unfolded(func: _coconut.typing.Callable[[T.Any], T.Any], result: Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]) -> _Any:  #276 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #276 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #276 (line in Coconut source)
                pass  #276 (line in Coconut source)
            elif _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #276 (line in Coconut source)
                _coconut.match_unhandled(result)  #276 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #276 (line in Coconut source)
                    pass  #276 (line in Coconut source)
                else:  #276 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #276 (line in Coconut source)
            else:  #276 (line in Coconut source)
                _coconut.match_must_be_total(result)  #276 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #278 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #278 (line in Coconut source)
            return Return(r)  #278 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #279 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #279 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #279 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #279 (line in Coconut source)
            x = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #279 (line in Coconut source)
            seed = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #279 (line in Coconut source)
            return _step(x, unfoldr(func, seed))  #279 (line in Coconut source)


        raise _coconut.NotImplementedError  #276 (line in Coconut source)
else:  #276 (line in Coconut source)
    @_coconut_tco  #276 (line in Coconut source)
    @_coconut_match_params('2 func, result', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]', "return": '_Any'})  #276 (line in Coconut source)
    def _unfolded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #276 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #276 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #276 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #276 (line in Coconut source)
        if not _coconut_match_check_1:  #278 (line in Coconut source)
            if _coconut_match_args_len == 2:  #278 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Left):  #278 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #278 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_5[0]  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_1 = True  #278 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #278 (line in Coconut source)
                        _coconut_match_check_1 = None  #278 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Left, 'Left', 1, ())  #278 (line in Coconut source)
            if _coconut_match_check_1:  #278 (line in Coconut source)
                r = _coconut_match_set_name_r  #278 (line in Coconut source)

                return _coconut_tail_call_of(Return)(r)  #278 (line in Coconut source)

        if not _coconut_match_check_1:  #279 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #279 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #279 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Right):  #279 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #279 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #279 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #279 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #279 (line in Coconut source)
                            _coconut_match_set_name_seed = _coconut_match_temp_8[1]  #279 (line in Coconut source)
                            if not _coconut_match_kwargs:  #279 (line in Coconut source)
                                _coconut_match_check_1 = True  #279 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #279 (line in Coconut source)
                        _coconut_match_check_1 = None  #279 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Right, 'Right', 1, ())  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)
                func = _coconut_match_set_name_func  #279 (line in Coconut source)
                x = _coconut_match_set_name_x  #279 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #279 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #279 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, Right((x, seed)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #279 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, unfoldr(func, seed))  #279 (line in Coconut source)



        if not _coconut_match_check_1:  #276 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unfolded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #276 (line in Coconut source)




@_coconut_tco  #282 (line in Coconut source)
def reread(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> _Any:  #282 (line in Coconut source)
    """
    reread :: Monad m => (s -> m (Maybe a)) -> s -> Stream (Of a) m ()
    -- yields what func(x) gives, such as by reading from x, until it's Nothing
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(unfoldr)(lambda _: fmap(_reread, func(x)), ())  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reread)  #282 (line in Coconut source)


if TYPE_CHECKING:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    def _reread(found: Maybe[T.Any]) -> Either[T.Any, T.Any]:  #290 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #290 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #290 (line in Coconut source)
                pass  #290 (line in Coconut source)
            else:  #290 (line in Coconut source)
                _coconut.match_must_be_total(found)  #290 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #293 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #292 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #292 (line in Coconut source)
            return Right((x, ()))  #292 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #293 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_0):  #293 (line in Coconut source)
            return Left(())  #293 (line in Coconut source)


        #: cycle :: (Monad m, Functor f) => Stream f m r -> Stream f m s
        raise _coconut.NotImplementedError  #290 (line in Coconut source)
else:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Maybe[T.Any]', "return": 'Either[T.Any, T.Any]'})  #290 (line in Coconut source)
    def _reread(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #290 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
        if not _coconut_match_check_2:  #292 (line in Coconut source)
            if _coconut_match_args_len == 1:  #292 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #292 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just):  #292 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #292 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_2 = True  #292 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #292 (line in Coconut source)
                        _coconut_match_check_2 = None  #292 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #292 (line in Coconut source)
            if _coconut_match_check_2:  #292 (line in Coconut source)
                x = _coconut_match_set_name_x  #292 (line in Coconut source)

                return _coconut_tail_call_of(Right)((x, ()))  #292 (line in Coconut source)

        if not _coconut_match_check_2:  #293 (line in Coconut source)
            if _coconut_match_args_len == 1:  #293 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #293 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Nothing):  #293 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #293 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #293 (line in Coconut source)
                        if not _coconut_match_kwargs:  #293 (line in Coconut source)
                            _coconut_match_check_2 = True  #293 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #293 (line in Coconut source)
                        _coconut_match_check_2 = None  #293 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_11, Nothing, 'Nothing', 0, ())  #293 (line in Coconut source)
            if _coconut_match_check_2:  #293 (line in Coconut source)

                return _coconut_tail_call_of(Left)(())  #293 (line in Coconut source)




        if not _coconut_match_check_2:  #290 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reread', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #290 (line in Coconut source)




cycle = cycles  #297 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def enumFrom(x: _coconut_typevar_A_11) -> _Of[_coconut_typevar_A_11]:  #300 (line in Coconut source)
    """
    enumFrom :: (Monad m, Enum n) => n -> Stream (Of n) m r
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(each)(_enumFrom(x))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFrom)  #300 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #307 (line in Coconut source)

@_coconut_tco  #310 (line in Coconut source)
def enumFromThen(x: _coconut_typevar_A_12, y: _coconut_typevar_A_12) -> _Of[_coconut_typevar_A_12]:  #307 (line in Coconut source)
    """
    enumFromThen :: (Monad m, Enum a) => a -> a -> Stream (Of a) m r
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(each)(_enumFromThen(x, y))  #311 (line in Coconut source)


#: stdinLn :: MonadIO m => Stream (Of String) m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromThen)  #307 (line in Coconut source)


stdinLn: Stream[Of[str, T.Any], Unit] = fromHandle(stdin)  #315 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #315 (line in Coconut source)


#: readLn :: (MonadIO m, Read a) => Stream (Of a) m ()
#: -- the values on each line of stdin, skipping any that can't be read
readLn: _Any = Delay(lambda: read(stdinLn))  #320 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #320 (line in Coconut source)


# Running streams:


@_coconut_tco  #326 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #326 (line in Coconut source)
    """
    mapM_ :: Monad m => (a -> m x) -> Stream (Of a) m r -> m r
    -- runs an action on each element
    """  #330 (line in Coconut source)
    _coconut_case_match_to_1 = expose(stream)  #331 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #332 (line in Coconut source)
    if TYPE_CHECKING:  #332 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #332 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #332 (line in Coconut source)
        r = _coconut_sentinel  #332 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Return):  #332 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, Return, 'Return', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #332 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_13[0]  #332 (line in Coconut source)
            _coconut_case_match_check_1 = True  #332 (line in Coconut source)
    if _coconut_case_match_check_1:  #332 (line in Coconut source)
        r = _coconut_match_set_name_r  #332 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #332 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #333 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #334 (line in Coconut source)
        if TYPE_CHECKING:  #334 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #334 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #334 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #334 (line in Coconut source)
            x = _coconut_sentinel  #334 (line in Coconut source)
            rest = _coconut_sentinel  #334 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Step):  #334 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Step, 'Step', 1)  # type: _coconut_matched_fields  #334 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #334 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_temp_14[0]  #334 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Of):  #334 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Of, 'Of', 2)  # type: _coconut_matched_fields  #334 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #334 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #334 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #334 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #334 (line in Coconut source)
        if _coconut_case_match_check_1:  #334 (line in Coconut source)
            x = _coconut_match_set_name_x  #334 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #334 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #334 (line in Coconut source)
            return _coconut_tail_call_of((bind))(func(x), (lambda _: mapM_(func, rest)))  #335 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #336 (line in Coconut source)
        if TYPE_CHECKING:  #336 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #336 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #336 (line in Coconut source)
            m = _coconut_sentinel  #336 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Effect):  #336 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_1, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #336 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #336 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_17[0]  #336 (line in Coconut source)
                _coconut_case_match_check_1 = True  #336 (line in Coconut source)
        if _coconut_case_match_check_1:  #336 (line in Coconut source)
            m = _coconut_match_set_name_m  #336 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #336 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, _coconut_partial(mapM_, func))  #337 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #331 (line in Coconut source)
        if TYPE_CHECKING:  #331 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #331 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #331 (line in Coconut source)
                _coconut.match_already_handled()  #331 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #331 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #331 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_1))[0]  #331 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #331 (line in Coconut source)
                    _coconut.match_already_handled()  #331 (line in Coconut source)
                else:  #331 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #331 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #331 (line in Coconut source)
            else:  #331 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #331 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #326 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def effects(stream: T.Any) -> T.Any:  #340 (line in Coconut source)
    """
    effects :: Monad m => Stream (Of a) m r -> m r
    -- runs the actions in a stream, ignoring its elements
    """  #344 (line in Coconut source)
    while True:  #340 (line in Coconut source)
        _coconut_case_match_to_2 = expose(stream)  #344 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #346 (line in Coconut source)
        if TYPE_CHECKING:  #346 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #346 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #346 (line in Coconut source)
            r = _coconut_sentinel  #346 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Return):  #346 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_2, Return, 'Return', 1)  # type: _coconut_matched_fields  #346 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #346 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_18[0]  #346 (line in Coconut source)
                _coconut_case_match_check_2 = True  #346 (line in Coconut source)
        if _coconut_case_match_check_2:  #346 (line in Coconut source)
            r = _coconut_match_set_name_r  #346 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #346 (line in Coconut source)
            return _coconut_tail_call_of(pure)(r)  #347 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #348 (line in Coconut source)
            if TYPE_CHECKING:  #348 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #348 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #348 (line in Coconut source)
                rest = _coconut_sentinel  #348 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Step):  #348 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_2, Step, 'Step', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #348 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19[0]  #348 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Of):  #348 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Of, 'Of', 2)  # type: _coconut_matched_fields  #348 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #348 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_21[1]  #348 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #348 (line in Coconut source)
            if _coconut_case_match_check_2:  #348 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #348 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #348 (line in Coconut source)
                try:  #349 (line in Coconut source)
                    _coconut_tre_check_0 = effects is _coconut_recursive_func_0  #349 (line in Coconut source)
                except _coconut.NameError:  #349 (line in Coconut source)
                    _coconut_tre_check_0 = False  #349 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #349 (line in Coconut source)
                    (stream,) = (rest,)  #349 (line in Coconut source)
                    continue  #349 (line in Coconut source)
                else:  #349 (line in Coconut source)
                    return _coconut_tail_call_of(effects)(rest)  #349 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #350 (line in Coconut source)
            if TYPE_CHECKING:  #350 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #350 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #350 (line in Coconut source)
                m = _coconut_sentinel  #350 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Effect):  #350 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_2, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #350 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_22[0]  #350 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #350 (line in Coconut source)
            if _coconut_case_match_check_2:  #350 (line in Coconut source)
                m = _coconut_match_set_name_m  #350 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #350 (line in Coconut source)
                return _coconut_tail_call_of(onwards)(m, effects)  #351 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #345 (line in Coconut source)
            if TYPE_CHECKING:  #345 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #345 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #345 (line in Coconut source)
                    _coconut.match_already_handled()  #345 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #345 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #345 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_2))[0]  #345 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #345 (line in Coconut source)
                        _coconut.match_already_handled()  #345 (line in Coconut source)
                    else:  #345 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #345 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #345 (line in Coconut source)
                else:  #345 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #345 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #345 (line in Coconut source)
        return None  #340 (line in Coconut source)
_coconut_recursive_func_0 = effects  #340 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(effects)  #340 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def erase(stream: T.Any) -> _Any:  #354 (line in Coconut source)
    """
    erase :: Monad m => Stream (Of a) m r -> Stream Identity m r
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(maps)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.rest) if TYPE_CHECKING else _coconut.operator.attrgetter("rest")), (Identity, 0, False)), stream)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(erase)  #354 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def drained(m: T.Any) -> T.Any:  #361 (line in Coconut source)
    """
    drained :: (Monad m, Monad (t m), MonadTrans t) => t m (Stream (Of a) m r) -> t m r
    -- runs the rest of a stream, after something like take:
    --  S.break_(even, xs) |> S.toList |> S.drained
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (_coconut_base_compose(effects, (lift, 0, False))))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drained)  #361 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def toHandle(handle: Handle, stream: T.Any) -> T.Any:  #370 (line in Coconut source)
    """
    toHandle :: MonadIO m => Handle -> Stream (Of String) m r -> m r
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(lambda line: liftIO(hPutStrLn(handle, line)), stream)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHandle)  #370 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def stdoutLn(stream: T.Any) -> T.Any:  #377 (line in Coconut source)
    """
    stdoutLn :: MonadIO m => Stream (Of String) m () -> m ()
    -- writes each element on a line, until there's nobody to read them
    """  #381 (line in Coconut source)
    _coconut_case_match_to_3 = expose(stream)  #382 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #383 (line in Coconut source)
    if TYPE_CHECKING:  #383 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #383 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Return):  #383 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_3, Return, 'Return', 1)  # type: _coconut_matched_fields  #383 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #383 (line in Coconut source)
            _coconut_case_match_check_3 = True  #383 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #383 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #384 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #385 (line in Coconut source)
        if TYPE_CHECKING:  #385 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #385 (line in Coconut source)
            _coconut_match_set_name_line = _coconut_sentinel  #385 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #385 (line in Coconut source)
            line = _coconut_sentinel  #385 (line in Coconut source)
            rest = _coconut_sentinel  #385 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Step):  #385 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_3, Step, 'Step', 1)  # type: _coconut_matched_fields  #385 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #385 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_temp_24[0]  #385 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Of):  #385 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Of, 'Of', 2)  # type: _coconut_matched_fields  #385 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #385 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_26[0]  #385 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_26[1]  #385 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #385 (line in Coconut source)
        if _coconut_case_match_check_3:  #385 (line in Coconut source)
            line = _coconut_match_set_name_line  #385 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #385 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #385 (line in Coconut source)
            return _coconut_tail_call_of((bind))(liftIO(try_(putStrLn(line), BrokenPipeError)),  #386 (line in Coconut source)
                (lambda wrote: stdoutLn(rest) if (isinstance)(wrote, Right) else pure(())))  #387 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #389 (line in Coconut source)
        if TYPE_CHECKING:  #389 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #389 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #389 (line in Coconut source)
            m = _coconut_sentinel  #389 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Effect):  #389 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_3, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #389 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #389 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_27[0]  #389 (line in Coconut source)
                _coconut_case_match_check_3 = True  #389 (line in Coconut source)
        if _coconut_case_match_check_3:  #389 (line in Coconut source)
            m = _coconut_match_set_name_m  #389 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #389 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, stdoutLn)  #390 (line in Coconut source)


    #: stdoutLn' :: MonadIO m => Stream (Of String) m r -> m r
    if _coconut_case_match_check_3 is False:  #382 (line in Coconut source)
        if TYPE_CHECKING:  #382 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #382 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #382 (line in Coconut source)
                _coconut.match_already_handled()  #382 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #382 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #382 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_3))[0]  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #382 (line in Coconut source)
                    _coconut.match_already_handled()  #382 (line in Coconut source)
                else:  #382 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #382 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #382 (line in Coconut source)
            else:  #382 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #382 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #382 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stdoutLn)  #377 (line in Coconut source)


stdoutLn_ = _coconut_partial(toHandle, stdout)  #394 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def print(stream: T.Any) -> T.Any:  #397 (line in Coconut source)
    """
    print :: (MonadIO m, Show a) => Stream (Of a) m r -> m r
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(_coconut_base_compose(_print, (liftIO, 0, False)), stream)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(print)  #397 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def readFile(path: str, use: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> IO[T.Any]:  #404 (line in Coconut source)
    """
    readFile :: FilePath -> (Stream (Of String) IO () -> IO a) -> IO a
    -- the file is only open while use is being run
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(withFile)(path, ReadMode(), _coconut_base_compose(fromHandle, (use, 0, False)))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #404 (line in Coconut source)


if TYPE_CHECKING:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    def _write_at(path: str, stream: T.Any, example: T.Any) -> T.Any:  #412 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, IO, 'IO', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
        if _coconut.isinstance(example, IO):  #414 (line in Coconut source)
            return withFile(path, WriteMode(), _coconut_complex_partial(toHandle, {1: stream}, 2, ()))  #414 (line in Coconut source)
        return (bind)(allocate(openFile(path, WriteMode()), hClose), (lambda opened: ((bind)(  #416 (line in Coconut source)
            toHandle(opened[1], stream),  #417 (line in Coconut source)
            (lambda r: (bind)(release(opened[0]), const(pure(r))))))))  #418 (line in Coconut source)


else:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    @_coconut_match_params('3 path, stream, example', {"path": 'str', "stream": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #412 (line in Coconut source)
    def _write_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #412 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #412 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #412 (line in Coconut source)
        if not _coconut_match_check_3:  #414 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("path" not in _coconut_match_kwargs) and ("stream" not in _coconut_match_kwargs):  #414 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #414 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_match_args[1]  #414 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2]  #414 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, IO):  #414 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, IO, 'IO', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #414 (line in Coconut source)
                        if not _coconut_match_kwargs:  #414 (line in Coconut source)
                            _coconut_match_check_3 = True  #414 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #414 (line in Coconut source)
                        _coconut_match_check_3 = None  #414 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_28, IO, 'IO', 1, ())  #414 (line in Coconut source)
            if _coconut_match_check_3:  #414 (line in Coconut source)
                path = _coconut_match_set_name_path  #414 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #414 (line in Coconut source)

                return _coconut_tail_call_of(withFile)(path, WriteMode(), _coconut_complex_partial(toHandle, {1: stream}, 2, ()))  #414 (line in Coconut source)

        if not _coconut_match_check_3:  #415 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("path" not in _coconut_match_kwargs) and ("stream" not in _coconut_match_kwargs):  #415 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #415 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_match_args[1]  #415 (line in Coconut source)
                if not _coconut_match_kwargs:  #415 (line in Coconut source)
                    _coconut_match_check_3 = True  #415 (line in Coconut source)
            if _coconut_match_check_3:  #415 (line in Coconut source)
                path = _coconut_match_set_name_path  #415 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #415 (line in Coconut source)

                return _coconut_tail_call_of((bind))(  #418 (line in Coconut source)
                    allocate(openFile(path, WriteMode()), hClose), (lambda opened: ((bind)(  #416 (line in Coconut source)
                    toHandle(opened[1], stream),  #417 (line in Coconut source)
                    (lambda r: (bind)(release(opened[0]), const(pure(r))))))))  #418 (line in Coconut source)



        if not _coconut_match_check_3:  #412 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_at', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #412 (line in Coconut source)




@_coconut_tco  #422 (line in Coconut source)
def writeFile(path: str, stream: T.Any) -> T.Any:  #422 (line in Coconut source)
    """
    writeFile :: MonadResource m => FilePath -> Stream (Of String) m r -> m r
    -- in IO, or in any monad over a ResourceT, such as another stream:
    --  xs |> S.store$(S.writeFile$("a.txt")) |> S.writeFile$("b.txt") |> runResourceT
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("writeFile", _coconut_partial(_write_at, path, stream))  #428 (line in Coconut source)


# Changing streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #422 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def _elementwise(  #434 (line in Coconut source)
    on_step: _coconut.typing.Callable[[T.Any, T.Any], _Any],  #435 (line in Coconut source)
    rec: _coconut.typing.Callable[[T.Any], _Any],  #436 (line in Coconut source)
    stream: T.Any  #437 (line in Coconut source)
    ) -> _Any:  #438 (line in Coconut source)
    """through, for elements: on_step gets one, and the rest of the stream after rec."""  #439 (line in Coconut source)
    return _coconut_tail_call_of(through)(rec, lambda layer: on_step(layer.elem, layer.rest), stream)  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elementwise)  #434 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #443 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #443 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #443 (line in Coconut source)

@_coconut_tco  #449 (line in Coconut source)
def map(  #443 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_B_4],  #444 (line in Coconut source)
    stream: Stream[Of[_coconut_typevar_A_13, T.Any], _coconut_typevar_R_1]  #445 (line in Coconut source)
    ) -> Stream[Of[_coconut_typevar_B_4, T.Any], _coconut_typevar_R_1]:  #446 (line in Coconut source)
    """
    map :: Monad m => (a -> b) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(maps)(_coconut_partial(mapOf, func), stream)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #443 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #453 (line in Coconut source)
    """
    mapM :: Monad m => (a -> m b) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #457 (line in Coconut source)
        lambda x, rest: Effect(fmap(_coconut_complex_partial(_step, {1: rest}, 2, ()), func(x))), _coconut_partial(mapM, func), stream)  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #453 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def sequence(stream: T.Any) -> _Any:  #462 (line in Coconut source)
    """
    sequence :: Monad m => Stream (Of (m a)) m r -> Stream (Of a) m r
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(ident, stream)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence)  #462 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def chain(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #469 (line in Coconut source)
    """
    chain :: Monad m => (a -> m y) -> Stream (Of a) m r -> Stream (Of a) m r
    -- runs an action on each element as it goes past
    """  #473 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(lambda x: fmap(const(x), func(x)), stream)  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chain)  #469 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def for_(stream: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _Any:  #477 (line in Coconut source)
    """
    for :: (Monad m, Functor f) => Stream (Of a) m r -> (a -> Stream f m x) -> Stream f m r
    -- replaces each element with a stream
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #482 (line in Coconut source)
        lambda x, rest: (bind)(asStream(func(x)), const(rest)), _coconut_complex_partial(for_, {1: func}, 2, ()), stream)  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_)  #477 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def with_(stream: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _Any:  #487 (line in Coconut source)
    """
    with :: (Monad m, Functor f) => Stream (Of a) m r -> (a -> f x) -> Stream f m r
    -- replaces each element with a step of another kind
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(maps)(lambda layer: fmap(const(layer.rest), func(layer.elem)), stream)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #487 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def subst(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #495 (line in Coconut source)
    """
    subst :: (Monad m, Functor f) => (a -> f x) -> Stream (Of a) m r -> Stream f m r
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(with_)(stream, func)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subst)  #495 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def copy(stream: T.Any) -> _Any:  #502 (line in Coconut source)
    """
    copy :: Monad m => Stream (Of a) m r -> Stream (Of a) (Stream (Of a) m) r
    -- a stream whose actions are in a copy of it, so that two folds can go
    --  through it at once: S.each(xs) |> S.copy |> S.sum |> S.length
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(lambda layer: Effect(_step(layer.elem, Return(Step(layer)))), stream)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copy)  #502 (line in Coconut source)


duplicate = copy  #511 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def store(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #514 (line in Coconut source)
    """
    store :: Monad m => (Stream (Of a) (Stream (Of a) m) r -> t) -> Stream (Of a) m r -> t
    -- folds a stream, leaving it to be used again:
    --  S.each(xs) |> S.store$(S.sum) |> S.store$(S.length) |> S.toList
    """  #519 (line in Coconut source)
    return _coconut_tail_call_of(func)(copy(stream))  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(store)  #514 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #523 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #523 (line in Coconut source)

@_coconut_tco  #529 (line in Coconut source)
def filter(  #523 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut_typevar_A_14], bool],  #524 (line in Coconut source)
    stream: Stream[Of[_coconut_typevar_A_14, T.Any], _coconut_typevar_R_2]  #525 (line in Coconut source)
    ) -> Stream[Of[_coconut_typevar_A_14, T.Any], _coconut_typevar_R_2]:  #526 (line in Coconut source)
    """
    filter :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m r
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #530 (line in Coconut source)
        lambda x, rest: _step(x, rest) if pred(x) else rest, _coconut_builtin_partial(filter, pred), stream)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #523 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def filterM(pred: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #535 (line in Coconut source)
    """
    filterM :: Monad m => (a -> m Bool) -> Stream (Of a) m r -> Stream (Of a) m r
    """  #538 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #539 (line in Coconut source)
        lambda x, rest: Effect(fmap(lambda keep: _step(x, rest) if keep else rest, pred(x))),  #540 (line in Coconut source)
        _coconut_partial(filterM, pred),  #541 (line in Coconut source)
        stream)  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #535 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], stream: T.Any) -> _Any:  #546 (line in Coconut source)
    """
    mapMaybe :: Monad m => (a -> Maybe b) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(lambda x, rest: _maybe_step(func(x), rest), _coconut_partial(mapMaybe, func), stream)  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #546 (line in Coconut source)


if TYPE_CHECKING:  #553 (line in Coconut source)
    @_coconut_tco  #553 (line in Coconut source)
    def _maybe_step(found: Maybe[T.Any], rest: T.Any) -> T.Any:  #553 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #553 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #553 (line in Coconut source)
                pass  #553 (line in Coconut source)
            else:  #553 (line in Coconut source)
                _coconut.match_must_be_total(found)  #553 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #555 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #556 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #555 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #555 (line in Coconut source)
            return _step(x, rest)  #555 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #556 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_1):  #556 (line in Coconut source)
            return rest  #556 (line in Coconut source)


        raise _coconut.NotImplementedError  #553 (line in Coconut source)
else:  #553 (line in Coconut source)
    @_coconut_tco  #553 (line in Coconut source)
    @_coconut_match_params('1 found, rest', {"found": 'Maybe[T.Any]', "rest": 'T.Any', "return": 'T.Any'})  #553 (line in Coconut source)
    def _maybe_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #553 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #553 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #553 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #553 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #553 (line in Coconut source)
        if not _coconut_match_check_4:  #555 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #555 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #555 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #555 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #555 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Just):  #555 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut_matched_fields  #555 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_31  #555 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #555 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32[0]  #555 (line in Coconut source)
                        if not _coconut_match_kwargs:  #555 (line in Coconut source)
                            _coconut_match_check_4 = True  #555 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #555 (line in Coconut source)
                        _coconut_match_check_4 = None  #555 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_30, Just, 'Just', 1, ())  #555 (line in Coconut source)
            if _coconut_match_check_4:  #555 (line in Coconut source)
                x = _coconut_match_set_name_x  #555 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #555 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, rest)  #555 (line in Coconut source)

        if not _coconut_match_check_4:  #556 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #556 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #556 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #556 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #556 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Nothing):  #556 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #556 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_34  #556 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #556 (line in Coconut source)
                        if not _coconut_match_kwargs:  #556 (line in Coconut source)
                            _coconut_match_check_4 = True  #556 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #556 (line in Coconut source)
                        _coconut_match_check_4 = None  #556 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_33, Nothing, 'Nothing', 0, ())  #556 (line in Coconut source)
            if _coconut_match_check_4:  #556 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #556 (line in Coconut source)

                return rest  #556 (line in Coconut source)



        if not _coconut_match_check_4:  #553 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maybe_step', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #553 (line in Coconut source)




@_coconut_tco  #559 (line in Coconut source)
def mapMaybeM(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #559 (line in Coconut source)
    """
    mapMaybeM :: Monad m => (a -> m (Maybe b)) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #563 (line in Coconut source)
        lambda x, rest: Effect(fmap(_coconut_complex_partial(_maybe_step, {1: rest}, 2, ()), func(x))),  #564 (line in Coconut source)
        _coconut_partial(mapMaybeM, func),  #565 (line in Coconut source)
        stream)  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeM)  #559 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def catMaybes(stream: T.Any) -> _Any:  #570 (line in Coconut source)
    """
    catMaybes :: Monad m => Stream (Of (Maybe a)) m r -> Stream (Of a) m r
    """  #573 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(ident, stream)  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catMaybes)  #570 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def concat(stream: T.Any) -> _Any:  #577 (line in Coconut source)
    """
    concat :: (Monad m, Foldable f) => Stream (Of (f a)) m r -> Stream (Of a) m r
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(for_)(stream, each)  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #577 (line in Coconut source)


@_coconut_tco  #584 (line in Coconut source)
def delay(seconds: float, stream: T.Any) -> _Any:  #584 (line in Coconut source)
    """
    delay :: MonadIO m => Double -> Stream (Of a) m r -> Stream (Of a) m r
    -- waits after each element
    """  #588 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #589 (line in Coconut source)
        lambda x, rest: _step(  #590 (line in Coconut source)
            x, Effect(fmap(const(rest), liftIO(threadDelay(int(seconds * 10**6)))))),  #591 (line in Coconut source)
        _coconut_partial(delay, seconds),  #593 (line in Coconut source)
        stream)  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #584 (line in Coconut source)


@_coconut_tco  #598 (line in Coconut source)
def intersperse(x: T.Any, stream: T.Any) -> _Any:  #598 (line in Coconut source)
    """
    intersperse :: Monad m => a -> Stream (Of a) m r -> Stream (Of a) m r
    """  #601 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _intersperse(x, expose(stream)))  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #598 (line in Coconut source)


if TYPE_CHECKING:  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    def _intersperse(sep: T.Any, stream: _Any) -> _Any:  #605 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #607 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #607 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #608 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #607 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #607 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Of)  #607 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_1))[0]  #607 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_1))[1]  #607 (line in Coconut source)
            return _step(x, _prefixed(sep, rest))  #607 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #608 (line in Coconut source)
            m = _coconut_sentinel  #608 (line in Coconut source)
            return Effect(fmap(_coconut_partial(intersperse, sep), m))  #608 (line in Coconut source)
        done = _coconut_sentinel  #609 (line in Coconut source)
        return done  #609 (line in Coconut source)


else:  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    @_coconut_match_params('2 sep, stream', {"sep": 'T.Any', "stream": '_Any', "return": '_Any'})  #605 (line in Coconut source)
    def _intersperse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #605 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #605 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #605 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #605 (line in Coconut source)
        if not _coconut_match_check_5:  #607 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("sep" not in _coconut_match_kwargs):  #607 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_args[0]  #607 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #607 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Step):  #607 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Step, 'Step', 1)  # type: _coconut_matched_fields  #607 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #607 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_37[0]  #607 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_38, Of):  #607 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Of, 'Of', 2)  # type: _coconut_matched_fields  #607 (line in Coconut source)
                            if _coconut_match_temp_39 is not None:  #607 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_39[0]  #607 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_39[1]  #607 (line in Coconut source)
                                if not _coconut_match_kwargs:  #607 (line in Coconut source)
                                    _coconut_match_check_5 = True  #607 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #607 (line in Coconut source)
                                _coconut_match_check_5 = None  #607 (line in Coconut source)
                                _coconut_match_left_out_5 = (_coconut_match_temp_38, Of, 'Of', 2, ())  #607 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #607 (line in Coconut source)
                        _coconut_match_check_5 = None  #607 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_36, Step, 'Step', 1, ())  #607 (line in Coconut source)
            if _coconut_match_check_5:  #607 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #607 (line in Coconut source)
                x = _coconut_match_set_name_x  #607 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #607 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, _prefixed(sep, rest))  #607 (line in Coconut source)

        if not _coconut_match_check_5:  #608 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("sep" not in _coconut_match_kwargs):  #608 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_args[0]  #608 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #608 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Effect):  #608 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #608 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #608 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_41[0]  #608 (line in Coconut source)
                        if not _coconut_match_kwargs:  #608 (line in Coconut source)
                            _coconut_match_check_5 = True  #608 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #608 (line in Coconut source)
                        _coconut_match_check_5 = None  #608 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_40, Effect, 'Effect', 1, ())  #608 (line in Coconut source)
            if _coconut_match_check_5:  #608 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #608 (line in Coconut source)
                m = _coconut_match_set_name_m  #608 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_partial(intersperse, sep), m))  #608 (line in Coconut source)

        if not _coconut_match_check_5:  #609 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #609 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #609 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_42  #609 (line in Coconut source)
                if not _coconut_match_kwargs:  #609 (line in Coconut source)
                    _coconut_match_check_5 = True  #609 (line in Coconut source)
            if _coconut_match_check_5:  #609 (line in Coconut source)
                done = _coconut_match_set_name_done  #609 (line in Coconut source)

                return done  #609 (line in Coconut source)



        if not _coconut_match_check_5:  #605 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _intersperse', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #605 (line in Coconut source)




@_coconut_tco  #612 (line in Coconut source)
def _prefixed(sep: T.Any, stream: T.Any) -> _Any:  #612 (line in Coconut source)
    """A stream with sep before every element."""  #613 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(lambda x, rest: _step(sep, _step(x, rest)), _coconut_partial(_prefixed, sep), stream)  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefixed)  #612 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def show(stream: T.Any) -> Stream[Of[str, T.Any], T.Any]:  #617 (line in Coconut source)
    """
    show :: (Monad m, Show a) => Stream (Of a) m r -> Stream (Of String) m r
    """  #620 (line in Coconut source)
    return _coconut_tail_call_of(map)(_show, stream)  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show)  #617 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def read(stream: T.Any) -> _Any:  #624 (line in Coconut source)
    """
    read :: (Monad m, Read a) => Stream (Of String) m r -> Stream (Of a) m r
    -- skips what can't be read
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(readMaybe, stream)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #624 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def wrapEffect(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #632 (line in Coconut source)
    """
    wrapEffect :: (Monad m, Functor f) => m a -> (a -> m y) -> Stream f m r -> Stream f m r
    -- runs m before the actions that lead to each step, and func on its
    --  result after them
    """  #637 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: Effect((bind)(m, (lambda x: (bind)(inspect(stream), (lambda result:  #638 (line in Coconut source)
        ((bind)(func(x), (lambda _: pure(_wrapped(m, func, result)))))))))))  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapEffect)  #632 (line in Coconut source)


if TYPE_CHECKING:  #643 (line in Coconut source)
    @_coconut_tco  #643 (line in Coconut source)
    def _wrapped(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], result: Either[T.Any, T.Any]) -> _Any:  #643 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #643 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #643 (line in Coconut source)
                pass  #643 (line in Coconut source)
            else:  #643 (line in Coconut source)
                _coconut.match_must_be_total(result)  #643 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #645 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #646 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #645 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #645 (line in Coconut source)
            return Return(r)  #645 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #646 (line in Coconut source)
            layer = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #646 (line in Coconut source)
            return Step(fmap(_coconut_partial(wrapEffect, m, func), layer))  #646 (line in Coconut source)


        # Scans:


        raise _coconut.NotImplementedError  #643 (line in Coconut source)
else:  #643 (line in Coconut source)
    @_coconut_tco  #643 (line in Coconut source)
    @_coconut_match_params('3 m, func, result', {"m": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'Either[T.Any, T.Any]', "return": '_Any'})  #643 (line in Coconut source)
    def _wrapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #643 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #643 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #643 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #643 (line in Coconut source)
        if not _coconut_match_check_6:  #645 (line in Coconut source)
            if _coconut_match_args_len == 3:  #645 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2]  #645 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Left):  #645 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Left, 'Left', 1)  # type: _coconut_matched_fields  #645 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #645 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_44[0]  #645 (line in Coconut source)
                        if not _coconut_match_kwargs:  #645 (line in Coconut source)
                            _coconut_match_check_6 = True  #645 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #645 (line in Coconut source)
                        _coconut_match_check_6 = None  #645 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_43, Left, 'Left', 1, ())  #645 (line in Coconut source)
            if _coconut_match_check_6:  #645 (line in Coconut source)
                r = _coconut_match_set_name_r  #645 (line in Coconut source)

                return _coconut_tail_call_of(Return)(r)  #645 (line in Coconut source)

        if not _coconut_match_check_6:  #646 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs) and ("func" not in _coconut_match_kwargs):  #646 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #646 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #646 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2]  #646 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Right):  #646 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Right, 'Right', 1)  # type: _coconut_matched_fields  #646 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #646 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_46[0]  #646 (line in Coconut source)
                        if not _coconut_match_kwargs:  #646 (line in Coconut source)
                            _coconut_match_check_6 = True  #646 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #646 (line in Coconut source)
                        _coconut_match_check_6 = None  #646 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_45, Right, 'Right', 1, ())  #646 (line in Coconut source)
            if _coconut_match_check_6:  #646 (line in Coconut source)
                m = _coconut_match_set_name_m  #646 (line in Coconut source)
                func = _coconut_match_set_name_func  #646 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #646 (line in Coconut source)

                return _coconut_tail_call_of(Step)(fmap(_coconut_partial(wrapEffect, m, func), layer))  #646 (line in Coconut source)






        if not _coconut_match_check_6:  #643 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _wrapped', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #643 (line in Coconut source)




@_coconut_tco  #652 (line in Coconut source)
def scan(  #652 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #653 (line in Coconut source)
    begin: T.Any,  #654 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #655 (line in Coconut source)
    stream: T.Any  #656 (line in Coconut source)
    ) -> _Any:  #657 (line in Coconut source)
    """
    scan :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Stream (Of a) m r -> Stream (Of b) m r
    -- the results of a fold so far, beginning with that of nothing;
    --  Control.Foldl's purely turns a Fold into the arguments of this and fold
    """  #662 (line in Coconut source)
    return _coconut_tail_call_of(_step)(done(begin), _scanning(step, done, begin, stream))  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #652 (line in Coconut source)


@_coconut_tco  #666 (line in Coconut source)
def _scanning(  #666 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #667 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #668 (line in Coconut source)
    acc: T.Any,  #669 (line in Coconut source)
    stream: T.Any  #670 (line in Coconut source)
    ) -> _Any:  #671 (line in Coconut source)
    # (what's after an element depends on it, so that's left for _scanned)
    return _coconut_tail_call_of(Delay)(lambda: _scanned(step, done, acc, expose(stream)))  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scanning)  #666 (line in Coconut source)


if TYPE_CHECKING:  #676 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    def _scanned(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any], acc: T.Any, stream: _Any) -> _Any:  #676 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #683 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #683 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #686 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #683 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #683 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Of)  #683 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_2))[0]  #683 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_2))[1]  #683 (line in Coconut source)
            after = step(acc, x)  #684 (line in Coconut source)
            return _step(done(after), _scanning(step, done, after, rest))  #685 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #686 (line in Coconut source)
            m = _coconut_sentinel  #686 (line in Coconut source)
            return Effect(fmap(_coconut_partial(_scanning, step, done, acc), m))  #686 (line in Coconut source)
        finished = _coconut_sentinel  #687 (line in Coconut source)
        return finished  #687 (line in Coconut source)


else:  #676 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    @_coconut_match_params('4 step, done, acc, stream', {"step": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "done": '_coconut.typing.Callable[[T.Any], T.Any]', "acc": 'T.Any', "stream": '_Any', "return": '_Any'})  #676 (line in Coconut source)
    def _scanned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #676 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #676 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #676 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #676 (line in Coconut source)
        if not _coconut_match_check_7:  #683 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("step" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs):  #683 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #683 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #683 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[2]  #683 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[3]  #683 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Step):  #683 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Step, 'Step', 1)  # type: _coconut_matched_fields  #683 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #683 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48[0]  #683 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_49, Of):  #683 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Of, 'Of', 2)  # type: _coconut_matched_fields  #683 (line in Coconut source)
                            if _coconut_match_temp_50 is not None:  #683 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_50[0]  #683 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_50[1]  #683 (line in Coconut source)
                                if not _coconut_match_kwargs:  #683 (line in Coconut source)
                                    _coconut_match_check_7 = True  #683 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #683 (line in Coconut source)
                                _coconut_match_check_7 = None  #683 (line in Coconut source)
                                _coconut_match_left_out_7 = (_coconut_match_temp_49, Of, 'Of', 2, ())  #683 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #683 (line in Coconut source)
                        _coconut_match_check_7 = None  #683 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_47, Step, 'Step', 1, ())  #683 (line in Coconut source)
            if _coconut_match_check_7:  #683 (line in Coconut source)
                step = _coconut_match_set_name_step  #683 (line in Coconut source)
                done = _coconut_match_set_name_done  #683 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #683 (line in Coconut source)
                x = _coconut_match_set_name_x  #683 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #683 (line in Coconut source)

                after = step(acc, x)  #684 (line in Coconut source)
                return _coconut_tail_call_of(_step)(done(after), _scanning(step, done, after, rest))  #685 (line in Coconut source)

        if not _coconut_match_check_7:  #686 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("step" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs):  #686 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #686 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #686 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[2]  #686 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[3]  #686 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Effect):  #686 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #686 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #686 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_52[0]  #686 (line in Coconut source)
                        if not _coconut_match_kwargs:  #686 (line in Coconut source)
                            _coconut_match_check_7 = True  #686 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #686 (line in Coconut source)
                        _coconut_match_check_7 = None  #686 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_51, Effect, 'Effect', 1, ())  #686 (line in Coconut source)
            if _coconut_match_check_7:  #686 (line in Coconut source)
                step = _coconut_match_set_name_step  #686 (line in Coconut source)
                done = _coconut_match_set_name_done  #686 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #686 (line in Coconut source)
                m = _coconut_match_set_name_m  #686 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_partial(_scanning, step, done, acc), m))  #686 (line in Coconut source)

        if not _coconut_match_check_7:  #687 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("finished" in _coconut_match_kwargs)):  #687 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("finished")  #687 (line in Coconut source)
                _coconut_match_set_name_finished = _coconut_match_temp_53  #687 (line in Coconut source)
                if not _coconut_match_kwargs:  #687 (line in Coconut source)
                    _coconut_match_check_7 = True  #687 (line in Coconut source)
            if _coconut_match_check_7:  #687 (line in Coconut source)
                finished = _coconut_match_set_name_finished  #687 (line in Coconut source)

                return finished  #687 (line in Coconut source)



        if not _coconut_match_check_7:  #676 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scanned', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_7)  #676 (line in Coconut source)




@_coconut_tco  #690 (line in Coconut source)
def scanM(  #690 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #691 (line in Coconut source)
    begin: T.Any,  #692 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #693 (line in Coconut source)
    stream: T.Any  #694 (line in Coconut source)
    ) -> _Any:  #695 (line in Coconut source)
    """
    scanM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #698 (line in Coconut source)
    return _coconut_tail_call_of(Effect)((bind)(begin, _coconut_partial(_yield_scan, step, done, stream)))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanM)  #690 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def _yield_scan(  #702 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #703 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #704 (line in Coconut source)
    rest: T.Any,  #705 (line in Coconut source)
    acc: T.Any  #706 (line in Coconut source)
    ) -> T.Any:  #707 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_complex_partial(_step, {1: Delay(lambda: _scan_after(step, done, acc, expose(rest)))}, 2, ()), done(acc))  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_yield_scan)  #702 (line in Coconut source)


if TYPE_CHECKING:  #711 (line in Coconut source)
    @_coconut_tco  #711 (line in Coconut source)
    def _scan_after(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any], acc: T.Any, stream: _Any) -> _Any:  #711 (line in Coconut source)

        _coconut_case_fields_17 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #718 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #718 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #721 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #718 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #718 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Of)  #718 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_3))[0]  #718 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_3))[1]  #718 (line in Coconut source)
            return Effect(  #718 (line in Coconut source)
                (bind)(step(acc, x), _coconut_partial(_yield_scan, step, done, rest)))  #719 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #721 (line in Coconut source)
            m = _coconut_sentinel  #721 (line in Coconut source)
            return Effect(  #721 (line in Coconut source)
                fmap(lambda s: _scan_after(step, done, acc, expose(s)), m))  #722 (line in Coconut source)
        finished = _coconut_sentinel  #724 (line in Coconut source)
        return finished  #724 (line in Coconut source)


else:  #711 (line in Coconut source)
    @_coconut_tco  #711 (line in Coconut source)
    @_coconut_match_params('4 step, done, acc, stream', {"step": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "done": '_coconut.typing.Callable[[T.Any], T.Any]', "acc": 'T.Any', "stream": '_Any', "return": '_Any'})  #711 (line in Coconut source)
    def _scan_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #711 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #711 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #711 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #711 (line in Coconut source)
        if not _coconut_match_check_8:  #718 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("step" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs):  #718 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #718 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #718 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[2]  #718 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[3]  #718 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Step):  #718 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Step, 'Step', 1)  # type: _coconut_matched_fields  #718 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #718 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_55[0]  #718 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_56, Of):  #718 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, Of, 'Of', 2)  # type: _coconut_matched_fields  #718 (line in Coconut source)
                            if _coconut_match_temp_57 is not None:  #718 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_57[0]  #718 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_57[1]  #718 (line in Coconut source)
                                if not _coconut_match_kwargs:  #718 (line in Coconut source)
                                    _coconut_match_check_8 = True  #718 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #718 (line in Coconut source)
                                _coconut_match_check_8 = None  #718 (line in Coconut source)
                                _coconut_match_left_out_8 = (_coconut_match_temp_56, Of, 'Of', 2, ())  #718 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #718 (line in Coconut source)
                        _coconut_match_check_8 = None  #718 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_54, Step, 'Step', 1, ())  #718 (line in Coconut source)
            if _coconut_match_check_8:  #718 (line in Coconut source)
                step = _coconut_match_set_name_step  #718 (line in Coconut source)
                done = _coconut_match_set_name_done  #718 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #718 (line in Coconut source)
                x = _coconut_match_set_name_x  #718 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #718 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(  #718 (line in Coconut source)
                    (bind)  #719 (line in Coconut source)
                    (  #718 (line in Coconut source)
                    step(acc, x), _coconut_partial(_yield_scan, step, done, rest)))  #719 (line in Coconut source)

        if not _coconut_match_check_8:  #721 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("step" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs):  #721 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #721 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #721 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[2]  #721 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3]  #721 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, Effect):  #721 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #721 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #721 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_59[0]  #721 (line in Coconut source)
                        if not _coconut_match_kwargs:  #721 (line in Coconut source)
                            _coconut_match_check_8 = True  #721 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #721 (line in Coconut source)
                        _coconut_match_check_8 = None  #721 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_58, Effect, 'Effect', 1, ())  #721 (line in Coconut source)
            if _coconut_match_check_8:  #721 (line in Coconut source)
                step = _coconut_match_set_name_step  #721 (line in Coconut source)
                done = _coconut_match_set_name_done  #721 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #721 (line in Coconut source)
                m = _coconut_match_set_name_m  #721 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(  #721 (line in Coconut source)
                    fmap(lambda s: _scan_after(step, done, acc, expose(s)), m))  #722 (line in Coconut source)

        if not _coconut_match_check_8:  #724 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("finished" in _coconut_match_kwargs)):  #724 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("finished")  #724 (line in Coconut source)
                _coconut_match_set_name_finished = _coconut_match_temp_60  #724 (line in Coconut source)
                if not _coconut_match_kwargs:  #724 (line in Coconut source)
                    _coconut_match_check_8 = True  #724 (line in Coconut source)
            if _coconut_match_check_8:  #724 (line in Coconut source)
                finished = _coconut_match_set_name_finished  #724 (line in Coconut source)

                return finished  #724 (line in Coconut source)



        if not _coconut_match_check_8:  #711 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scan_after', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_8)  #711 (line in Coconut source)




@_coconut_tco  #727 (line in Coconut source)
def scanned(  #727 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #728 (line in Coconut source)
    begin: T.Any,  #729 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #730 (line in Coconut source)
    stream: T.Any  #731 (line in Coconut source)
    ) -> _Any:  #732 (line in Coconut source)
    """
    scanned :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Stream (Of a) m r -> Stream (Of (a, b)) m r
    -- each element, with the result of a fold up to it
    """  #736 (line in Coconut source)
    return _coconut_tail_call_of(_scanning)(  #737 (line in Coconut source)
        lambda before, x: (x, step(before[1], x)),  #738 (line in Coconut source)
        lambda now: (now[0], done(now[1])),  #739 (line in Coconut source)
        (None, begin),  #740 (line in Coconut source)
        stream)  #741 (line in Coconut source)


# Taking parts:

#: take :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanned)  #727 (line in Coconut source)


take = takes  #748 (line in Coconut source)

#: splitAt :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m (Stream f m r)
splitAt = splitsAt  #751 (line in Coconut source)


@_coconut_tco  #754 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #754 (line in Coconut source)
    """
    span :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m (Stream (Of a) m r)
    -- the first elements that pred is true of, resulting in the rest
    """  #758 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _span(pred, expose(stream)))  #759 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #754 (line in Coconut source)


if TYPE_CHECKING:  #762 (line in Coconut source)
    @_coconut_tco  #762 (line in Coconut source)
    def _span(pred: _coconut.typing.Callable[[T.Any], bool], stream: _Any) -> _Any:  #762 (line in Coconut source)

        _coconut_case_fields_20 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #764 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #764 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #765 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #764 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #764 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Of)  #764 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_4))[0]  #764 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_4))[1]  #764 (line in Coconut source)
            if pred(x):  #764 (line in Coconut source)
                return _step(x, span(pred, _coconut_case_rest_0))  #764 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #765 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(Effect)(stream))[0]  #765 (line in Coconut source)
            return Effect(fmap(_coconut_partial(span, pred), m))  #765 (line in Coconut source)
        _coconut_case_rest_1 = _coconut_sentinel  #766 (line in Coconut source)
        return Return(_coconut_case_rest_1)  #766 (line in Coconut source)


else:  #762 (line in Coconut source)
    @_coconut_tco  #762 (line in Coconut source)
    @_coconut_match_params('2 pred, stream', {"pred": '_coconut.typing.Callable[[T.Any], bool]', "stream": '_Any', "return": '_Any'})  #762 (line in Coconut source)
    def _span(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #762 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #762 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #762 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #762 (line in Coconut source)
        if not _coconut_match_check_9:  #764 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #764 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #764 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1]  #764 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, Step):  #764 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, Step, 'Step', 1)  # type: _coconut_matched_fields  #764 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #764 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_62[0]  #764 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_63, Of):  #764 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_63, Of, 'Of', 2)  # type: _coconut_matched_fields  #764 (line in Coconut source)
                            if _coconut_match_temp_64 is not None:  #764 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_64[0]  #764 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_64[1]  #764 (line in Coconut source)
                                if not _coconut_match_kwargs:  #764 (line in Coconut source)
                                    _coconut_match_check_9 = True  #764 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_64 is None:  #764 (line in Coconut source)
                                _coconut_match_check_9 = None  #764 (line in Coconut source)
                                _coconut_match_left_out_9 = (_coconut_match_temp_63, Of, 'Of', 2, ())  #764 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #764 (line in Coconut source)
                        _coconut_match_check_9 = None  #764 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_61, Step, 'Step', 1, ())  #764 (line in Coconut source)
            if _coconut_match_check_9:  #764 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #764 (line in Coconut source)
                x = _coconut_match_set_name_x  #764 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #764 (line in Coconut source)
                if pred(x):  #764 (line in Coconut source)

                    return _coconut_tail_call_of(_step)(x, span(pred, rest))  #764 (line in Coconut source)
                else:  #764 (line in Coconut source)
                    _coconut_match_check_9 = False  #764 (line in Coconut source)

        if not _coconut_match_check_9:  #765 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #765 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #765 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1]  #765 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Effect):  #765 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #765 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #765 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_66[0]  #765 (line in Coconut source)
                        if not _coconut_match_kwargs:  #765 (line in Coconut source)
                            _coconut_match_check_9 = True  #765 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_66 is None:  #765 (line in Coconut source)
                        _coconut_match_check_9 = None  #765 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_65, Effect, 'Effect', 1, ())  #765 (line in Coconut source)
            if _coconut_match_check_9:  #765 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #765 (line in Coconut source)
                m = _coconut_match_set_name_m  #765 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_partial(span, pred), m))  #765 (line in Coconut source)

        if not _coconut_match_check_9:  #766 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #766 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #766 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_67  #766 (line in Coconut source)
                if not _coconut_match_kwargs:  #766 (line in Coconut source)
                    _coconut_match_check_9 = True  #766 (line in Coconut source)
            if _coconut_match_check_9:  #766 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #766 (line in Coconut source)

                return _coconut_tail_call_of(Return)(rest)  #766 (line in Coconut source)



        if not _coconut_match_check_9:  #762 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _span', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_9)  #762 (line in Coconut source)




@_coconut_tco  #769 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #769 (line in Coconut source)
    """
    break :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m (Stream (Of a) m r)
    """  #772 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), stream)  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #769 (line in Coconut source)


@_coconut_tco  #776 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #776 (line in Coconut source)
    """
    takeWhile :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m ()
    """  #779 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(()), span(pred, stream))  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #776 (line in Coconut source)


@_coconut_tco  #783 (line in Coconut source)
def takeWhileM(pred: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #783 (line in Coconut source)
    """
    takeWhileM :: Monad m => (a -> m Bool) -> Stream (Of a) m r -> Stream (Of a) m ()
    """  #786 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(()), _elementwise(  #787 (line in Coconut source)
        lambda x, rest: Effect(  #788 (line in Coconut source)
            fmap(lambda keep: _step(x, rest) if keep else Return(()), pred(x))),  #789 (line in Coconut source)
        _coconut_partial(takeWhileM, pred),  #791 (line in Coconut source)
        stream))  #792 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileM)  #783 (line in Coconut source)


@_coconut_tco  #796 (line in Coconut source)
def drop(n: int, stream: T.Any) -> _Any:  #796 (line in Coconut source)
    """
    drop :: Monad m => Int -> Stream (Of a) m r -> Stream (Of a) m r
    """  #799 (line in Coconut source)
    if n <= 0:  #802 (line in Coconut source)
        return stream  #802 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(drop, n), lambda _, rest: drop(n - 1, rest), stream)  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #796 (line in Coconut source)


@_coconut_tco  #807 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #807 (line in Coconut source)
    """
    dropWhile :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m r
    """  #810 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(  #811 (line in Coconut source)
        dropWhile, pred),  #812 (line in Coconut source)
        lambda x, rest: dropWhile(pred, rest) if pred(x) else _step(x, rest),  #813 (line in Coconut source)
        stream)  #814 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #807 (line in Coconut source)


@_coconut_tco  #818 (line in Coconut source)
def _elementwise_rest(  #818 (line in Coconut source)
    rec: _coconut.typing.Callable[[T.Any], _Any],  #819 (line in Coconut source)
    on_step: _coconut.typing.Callable[[T.Any, T.Any], _Any],  #820 (line in Coconut source)
    stream: T.Any  #821 (line in Coconut source)
    ) -> _Any:  #822 (line in Coconut source)
    """_elementwise, but on_step gets the rest of the stream as it is."""  #823 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _with_rest(rec, on_step, expose(stream)))  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elementwise_rest)  #818 (line in Coconut source)


if TYPE_CHECKING:  #827 (line in Coconut source)
    @_coconut_tco  #827 (line in Coconut source)
    def _with_rest(rec: _coconut.typing.Callable[[T.Any], _Any], on_step: _coconut.typing.Callable[[T.Any, T.Any], _Any], stream: _Any) -> _Any:  #827 (line in Coconut source)

        _coconut_case_fields_23 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #829 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #829 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #830 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #829 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #829 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Of)  #829 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_5))[0]  #829 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_5))[1]  #829 (line in Coconut source)
            return on_step(x, rest)  #829 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #830 (line in Coconut source)
            m = _coconut_sentinel  #830 (line in Coconut source)
            return Effect(fmap(rec, m))  #830 (line in Coconut source)
        done = _coconut_sentinel  #831 (line in Coconut source)
        return done  #831 (line in Coconut source)


else:  #827 (line in Coconut source)
    @_coconut_tco  #827 (line in Coconut source)
    @_coconut_match_params('3 rec, on_step, stream', {"rec": '_coconut.typing.Callable[[T.Any], _Any]', "on_step": '_coconut.typing.Callable[[T.Any, T.Any], _Any]', "stream": '_Any', "return": '_Any'})  #827 (line in Coconut source)
    def _with_rest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #827 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #827 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #827 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #827 (line in Coconut source)
        if not _coconut_match_check_10:  #829 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_step" not in _coconut_match_kwargs):  #829 (line in Coconut source)
                _coconut_match_set_name_on_step = _coconut_match_args[1]  #829 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[2]  #829 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, Step):  #829 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, Step, 'Step', 1)  # type: _coconut_matched_fields  #829 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #829 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_temp_69[0]  #829 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_70, Of):  #829 (line in Coconut source)
                            _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, Of, 'Of', 2)  # type: _coconut_matched_fields  #829 (line in Coconut source)
                            if _coconut_match_temp_71 is not None:  #829 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_71[0]  #829 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_71[1]  #829 (line in Coconut source)
                                if not _coconut_match_kwargs:  #829 (line in Coconut source)
                                    _coconut_match_check_10 = True  #829 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_71 is None:  #829 (line in Coconut source)
                                _coconut_match_check_10 = None  #829 (line in Coconut source)
                                _coconut_match_left_out_10 = (_coconut_match_temp_70, Of, 'Of', 2, ())  #829 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_69 is None:  #829 (line in Coconut source)
                        _coconut_match_check_10 = None  #829 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_68, Step, 'Step', 1, ())  #829 (line in Coconut source)
            if _coconut_match_check_10:  #829 (line in Coconut source)
                on_step = _coconut_match_set_name_on_step  #829 (line in Coconut source)
                x = _coconut_match_set_name_x  #829 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #829 (line in Coconut source)

                return _coconut_tail_call_of(on_step)(x, rest)  #829 (line in Coconut source)

        if not _coconut_match_check_10:  #830 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("rec" not in _coconut_match_kwargs):  #830 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_args[0]  #830 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2]  #830 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, Effect):  #830 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #830 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #830 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_73[0]  #830 (line in Coconut source)
                        if not _coconut_match_kwargs:  #830 (line in Coconut source)
                            _coconut_match_check_10 = True  #830 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_73 is None:  #830 (line in Coconut source)
                        _coconut_match_check_10 = None  #830 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_72, Effect, 'Effect', 1, ())  #830 (line in Coconut source)
            if _coconut_match_check_10:  #830 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #830 (line in Coconut source)
                m = _coconut_match_set_name_m  #830 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(rec, m))  #830 (line in Coconut source)

        if not _coconut_match_check_10:  #831 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #831 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #831 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_74  #831 (line in Coconut source)
                if not _coconut_match_kwargs:  #831 (line in Coconut source)
                    _coconut_match_check_10 = True  #831 (line in Coconut source)
            if _coconut_match_check_10:  #831 (line in Coconut source)
                done = _coconut_match_set_name_done  #831 (line in Coconut source)

                return done  #831 (line in Coconut source)



        if not _coconut_match_check_10:  #827 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_rest', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_10)  #827 (line in Coconut source)




@_coconut_tco  #834 (line in Coconut source)
def next(stream: T.Any) -> T.Any:  #834 (line in Coconut source)
    """
    next :: Monad m => Stream (Of a) m r -> m (Either r (a, Stream (Of a) m r))
    -- the first element, and the rest, or the result if there aren't any
    """  #838 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(fmap, lazily), inspect(stream))  #839 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next)  #834 (line in Coconut source)


@_coconut_tco  #842 (line in Coconut source)
def uncons(stream: T.Any) -> T.Any:  #842 (line in Coconut source)
    """
    uncons :: Monad m => Stream (Of a) m r -> m (Maybe (a, Stream (Of a) m r))
    """  #845 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #846 (line in Coconut source)
        lambda result: Just(result.x) if (isinstance)(result, Right) else nothing, next(stream))  #847 (line in Coconut source)


# Streams of streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #842 (line in Coconut source)


@_coconut_tco  #854 (line in Coconut source)
def groupBy(equals: _coconut.typing.Callable[[T.Any, T.Any], bool], stream: T.Any) -> _Any:  #854 (line in Coconut source)
    """
    groupBy :: Monad m => (a -> a -> Bool) -> Stream (Of a) m r -> Stream (Stream (Of a) m) m r
    -- a stream for each group of consecutive elements that are equal
    """  #858 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(  #859 (line in Coconut source)
        groupBy, equals),  #860 (line in Coconut source)
        lambda x, rest: Step(fmap(_coconut_partial(groupBy, equals), _step(x, span(_coconut_partial(equals, x), rest)))),  #861 (line in Coconut source)
        stream)  #862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #854 (line in Coconut source)


@_coconut_tco  #866 (line in Coconut source)
def group(stream: T.Any) -> _Any:  #866 (line in Coconut source)
    """
    group :: (Monad m, Eq a) => Stream (Of a) m r -> Stream (Stream (Of a) m) m r
    """  #869 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), stream)  #870 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #866 (line in Coconut source)


@_coconut_tco  #873 (line in Coconut source)
def breaks(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #873 (line in Coconut source)
    """
    breaks :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Stream (Of a) m) m r
    -- the parts between the elements that pred is true of, without the empty ones
    """  #877 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(breaks, pred), lambda x, rest: (  #878 (line in Coconut source)
        breaks(pred, rest)  #879 (line in Coconut source)
        if pred(x)  #880 (line in Coconut source)
        else Step(fmap(_coconut_partial(breaks, pred), _step(x, break_(pred, rest)))))  #881 (line in Coconut source)
        , stream)  #882 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breaks)  #873 (line in Coconut source)


@_coconut_tco  #885 (line in Coconut source)
def split(x: T.Any, stream: T.Any) -> _Any:  #885 (line in Coconut source)
    """
    split :: (Eq a, Monad m) => a -> Stream (Of a) m r -> Stream (Stream (Of a) m) m r
    """  #888 (line in Coconut source)
    return _coconut_tail_call_of(breaks)(_coconut_partial((_coconut.operator.eq), x), stream)  #889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #885 (line in Coconut source)


@_coconut_tco  #892 (line in Coconut source)
def breakWhen(  #892 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #893 (line in Coconut source)
    begin: T.Any,  #894 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #895 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #896 (line in Coconut source)
    stream: T.Any  #897 (line in Coconut source)
    ) -> _Any:  #898 (line in Coconut source)
    """
    breakWhen :: Monad m => (x -> a -> x) -> x -> (x -> b) -> (b -> Bool) -> Stream (Of a) m r -> Stream (Of a) m (Stream (Of a) m r)
    -- the elements before pred is true of what a fold makes of them
    """  #902 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _break_when(step, begin, done, pred, expose(stream)))  #903 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakWhen)  #892 (line in Coconut source)


if TYPE_CHECKING:  #906 (line in Coconut source)
    @_coconut_tco  #906 (line in Coconut source)
    def _break_when(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], pred: _coconut.typing.Callable[[T.Any], bool], stream: _Any) -> _Any:  #906 (line in Coconut source)

        _coconut_case_fields_26 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #914 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #914 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #921 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #914 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #914 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Of)  #914 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_6))[0]  #914 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_6))[1]  #914 (line in Coconut source)
            _coconut_case_stream_0 = stream  #914 (line in Coconut source)
            after = step(acc, x)  #915 (line in Coconut source)
            return (  #916 (line in Coconut source)
                Return(_coconut_case_stream_0)  #917 (line in Coconut source)
                if pred(done(after))  #918 (line in Coconut source)
                else _step(x, breakWhen(step, after, done, pred, rest)))  #919 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #921 (line in Coconut source)
            m = _coconut_sentinel  #921 (line in Coconut source)
            return Effect(  #921 (line in Coconut source)
                fmap(_coconut_partial(breakWhen, step, acc, done, pred), m))  #922 (line in Coconut source)
        finished = _coconut_sentinel  #924 (line in Coconut source)
        return Return(finished)  #924 (line in Coconut source)


# Without duplicates:


else:  #906 (line in Coconut source)
    @_coconut_tco  #906 (line in Coconut source)
    @_coconut_match_params('0 step, acc, done, pred, stream', {"step": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "acc": 'T.Any', "done": '_coconut.typing.Callable[[T.Any], T.Any]', "pred": '_coconut.typing.Callable[[T.Any], bool]', "stream": '_Any', "return": '_Any'})  #906 (line in Coconut source)
    def _break_when(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #906 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #906 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #906 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #906 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #906 (line in Coconut source)
        if not _coconut_match_check_11:  #914 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #914 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("step" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("stream" in _coconut_match_kwargs)):  #914 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("step")  #914 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #914 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #914 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("pred")  #914 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("stream")  #914 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, Step):  #914 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_75  #914 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_76  #914 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_77  #914 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_78  #914 (line in Coconut source)
                    _coconut_match_set_name_stream = _coconut_match_temp_79  #914 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_79, Step, 'Step', 1)  # type: _coconut_matched_fields  #914 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #914 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_match_temp_80[0]  #914 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_81, Of):  #914 (line in Coconut source)
                            _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, Of, 'Of', 2)  # type: _coconut_matched_fields  #914 (line in Coconut source)
                            if _coconut_match_temp_82 is not None:  #914 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_82[0]  #914 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_82[1]  #914 (line in Coconut source)
                                if not _coconut_match_kwargs:  #914 (line in Coconut source)
                                    _coconut_match_check_11 = True  #914 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_82 is None:  #914 (line in Coconut source)
                                _coconut_match_check_11 = None  #914 (line in Coconut source)
                                _coconut_match_left_out_11 = (_coconut_match_temp_81, Of, 'Of', 2, ())  #914 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_80 is None:  #914 (line in Coconut source)
                        _coconut_match_check_11 = None  #914 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_79, Step, 'Step', 1, ())  #914 (line in Coconut source)
            if _coconut_match_check_11:  #914 (line in Coconut source)
                step = _coconut_match_set_name_step  #914 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #914 (line in Coconut source)
                done = _coconut_match_set_name_done  #914 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #914 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #914 (line in Coconut source)
                x = _coconut_match_set_name_x  #914 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #914 (line in Coconut source)

                after = step(acc, x)  #915 (line in Coconut source)
                if pred(done(after)):  #918 (line in Coconut source)
                    return _coconut_tail_call_of(Return)(stream)  #917 (line in Coconut source)
                return _coconut_tail_call_of(_step)(x, breakWhen(step, after, done, pred, rest))  #919 (line in Coconut source)

        if not _coconut_match_check_11:  #921 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #921 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("step" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("pred" not in _coconut_match_kwargs):  #921 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #921 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[1]  #921 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[2]  #921 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[3]  #921 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[4]  #921 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_83, Effect):  #921 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #921 (line in Coconut source)
                    if _coconut_match_temp_84 is not None:  #921 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_84[0]  #921 (line in Coconut source)
                        if not _coconut_match_kwargs:  #921 (line in Coconut source)
                            _coconut_match_check_11 = True  #921 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_84 is None:  #921 (line in Coconut source)
                        _coconut_match_check_11 = None  #921 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_83, Effect, 'Effect', 1, ())  #921 (line in Coconut source)
            if _coconut_match_check_11:  #921 (line in Coconut source)
                step = _coconut_match_set_name_step  #921 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #921 (line in Coconut source)
                done = _coconut_match_set_name_done  #921 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #921 (line in Coconut source)
                m = _coconut_match_set_name_m  #921 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(  #921 (line in Coconut source)
                    fmap(_coconut_partial(breakWhen, step, acc, done, pred), m))  #922 (line in Coconut source)

        if not _coconut_match_check_11:  #924 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #924 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 4) != ("finished" in _coconut_match_kwargs)):  #924 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("finished")  #924 (line in Coconut source)
                _coconut_match_set_name_finished = _coconut_match_temp_85  #924 (line in Coconut source)
                if not _coconut_match_kwargs:  #924 (line in Coconut source)
                    _coconut_match_check_11 = True  #924 (line in Coconut source)
            if _coconut_match_check_11:  #924 (line in Coconut source)
                finished = _coconut_match_set_name_finished  #924 (line in Coconut source)

                return _coconut_tail_call_of(Return)(finished)  #924 (line in Coconut source)






        if not _coconut_match_check_11:  #906 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _break_when', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_11 is None and _coconut_match_left_out_11)  #906 (line in Coconut source)




@_coconut_tco  #930 (line in Coconut source)
def nubOrdOn(key: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #930 (line in Coconut source)
    """
    nubOrdOn :: (Monad m, Ord b) => (a -> b) -> Stream (Of a) m r -> Stream (Of a) m r
    -- only the first element with each key, which are all remembered (they
    --  only have to be hashable here)
    """  #935 (line in Coconut source)
    return _coconut_tail_call_of(_nub)(key, None, stream)  #936 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrdOn)  #930 (line in Coconut source)


def _slot(k: T.Any) -> int:  #939 (line in Coconut source)
    return hash(k) % 2**40  #939 (line in Coconut source)


# (seen is a persistent map from hashes to the keys with them, since adding to
# a frozenset would copy all of it)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slot)  #939 (line in Coconut source)


@_coconut_tco  #944 (line in Coconut source)
def _nub(key: _coconut.typing.Callable[[T.Any], T.Any], seen: _inttree.Tree, stream: T.Any) -> _Any:  #944 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(  #945 (line in Coconut source)
        _nub, key, seen), lambda x, rest: _nub_seen(key, seen, x, key(x), rest), stream)  #946 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nub)  #944 (line in Coconut source)


@_coconut_tco  #950 (line in Coconut source)
def _nub_seen(  #950 (line in Coconut source)
    key: _coconut.typing.Callable[[T.Any], T.Any],  #951 (line in Coconut source)
    seen: _inttree.Tree,  #952 (line in Coconut source)
    x: T.Any,  #953 (line in Coconut source)
    k: T.Any,  #954 (line in Coconut source)
    rest: T.Any  #955 (line in Coconut source)
    ) -> _Any:  #956 (line in Coconut source)
    return _coconut_tail_call_of(_nub_step)(key, seen, x, k, _inttree.lookup(_slot(k), seen, ()), rest)  #957 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nub_seen)  #950 (line in Coconut source)


if TYPE_CHECKING:  #960 (line in Coconut source)
    @_coconut_tco  #960 (line in Coconut source)
    def _nub_step(key: _coconut.typing.Callable[[T.Any], T.Any], seen: _inttree.Tree, x: T.Any, k: T.Any, same_hash: T.Tuple[T.Any, ...], rest: T.Any) -> _Any:  #960 (line in Coconut source)

        _coconut_case_k_0 = k  #969 (line in Coconut source)
        _coconut_case_rest_2 = rest  #969 (line in Coconut source)
        if _coconut_case_k_0 in same_hash:  #969 (line in Coconut source)
            return _nub(key, seen, _coconut_case_rest_2)  #969 (line in Coconut source)
        return _step(x, _nub(key, _inttree.insert(_slot(k), (*same_hash, k), seen), rest))  #971 (line in Coconut source)


else:  #960 (line in Coconut source)
    @_coconut_tco  #960 (line in Coconut source)
    @_coconut_match_params('0 key, seen, x, k, same_hash, rest', {"key": '_coconut.typing.Callable[[T.Any], T.Any]', "seen": '_inttree.Tree', "x": 'T.Any', "k": 'T.Any', "same_hash": 'T.Tuple[T.Any, ...]', "rest": 'T.Any', "return": '_Any'})  #960 (line in Coconut source)
    def _nub_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #960 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #960 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #960 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #960 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #960 (line in Coconut source)
        if not _coconut_match_check_12:  #969 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #969 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 6) and ("key" not in _coconut_match_kwargs) and ("seen" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("same_hash" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("rest" in _coconut_match_kwargs)):  #969 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #969 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_args[1]  #969 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("k")  #969 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("same_hash")  #969 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("rest")  #969 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_86  #969 (line in Coconut source)
                _coconut_match_set_name_same_hash = _coconut_match_temp_87  #969 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_88  #969 (line in Coconut source)
                if not _coconut_match_kwargs:  #969 (line in Coconut source)
                    _coconut_match_check_12 = True  #969 (line in Coconut source)
            if _coconut_match_check_12:  #969 (line in Coconut source)
                key = _coconut_match_set_name_key  #969 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #969 (line in Coconut source)
                k = _coconut_match_set_name_k  #969 (line in Coconut source)
                same_hash = _coconut_match_set_name_same_hash  #969 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #969 (line in Coconut source)
                if k in same_hash:  #969 (line in Coconut source)

                    return _coconut_tail_call_of(_nub)(key, seen, rest)  #969 (line in Coconut source)
                else:  #969 (line in Coconut source)
                    _coconut_match_check_12 = False  #969 (line in Coconut source)

        if not _coconut_match_check_12:  #970 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #970 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len <= 6) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("seen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("same_hash" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("rest" in _coconut_match_kwargs)):  #970 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #970 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("seen")  #970 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #970 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("k")  #970 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("same_hash")  #970 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("rest")  #970 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_89  #970 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_90  #970 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_91  #970 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_92  #970 (line in Coconut source)
                _coconut_match_set_name_same_hash = _coconut_match_temp_93  #970 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_94  #970 (line in Coconut source)
                if not _coconut_match_kwargs:  #970 (line in Coconut source)
                    _coconut_match_check_12 = True  #970 (line in Coconut source)
            if _coconut_match_check_12:  #970 (line in Coconut source)
                key = _coconut_match_set_name_key  #970 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #970 (line in Coconut source)
                x = _coconut_match_set_name_x  #970 (line in Coconut source)
                k = _coconut_match_set_name_k  #970 (line in Coconut source)
                same_hash = _coconut_match_set_name_same_hash  #970 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #970 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, _nub(key, _inttree.insert(_slot(k), (*same_hash, k), seen), rest))  #971 (line in Coconut source)



        if _coconut_match_check_12 is False:  #960 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nub_step', _coconut_match_args, _coconut_match_kwargs)  #960 (line in Coconut source)




nubOrd = _coconut_partial(nubOrdOn, ident)  #974 (line in Coconut source)
nubIntOn = nubOrdOn  #975 (line in Coconut source)
nubInt = nubOrd  #976 (line in Coconut source)


# Windows:


@_coconut_tco  #982 (line in Coconut source)
def slidingWindow(n: int, stream: T.Any) -> _Any:  #982 (line in Coconut source)
    """
    slidingWindow :: Monad m => Int -> Stream (Of a) m b -> Stream (Of (Seq a)) m b
    -- each n consecutive elements, as a tuple (or, if there aren't n, all of them)
    """  #986 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _fill_window(max(1, n), (), stream))  #987 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindow)  #982 (line in Coconut source)


@_coconut_tco  #990 (line in Coconut source)
def _fill_window(n: int, window: T.Tuple[T.Any, ...], stream: T.Any) -> _Any:  #990 (line in Coconut source)
    return _coconut_tail_call_of(_window_step)(n, window, expose(stream))  #991 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill_window)  #990 (line in Coconut source)


if TYPE_CHECKING:  #994 (line in Coconut source)
    @_coconut_tco  #994 (line in Coconut source)
    def _window_step(n: int, window: T.Tuple[T.Any, ...], stream: _Any) -> _Any:  #994 (line in Coconut source)

        _coconut_case_fields_29 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #996 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #996 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #1001 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1001 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1002 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #999 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #999 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Of)  #999 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_7))[0]  #999 (line in Coconut source)
            _coconut_case_rest_3 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_7))[1]  #999 (line in Coconut source)
            if len(window) + 1 == n:  #999 (line in Coconut source)
                return _step((*window, _coconut_case_x_2), _slide((*window, _coconut_case_x_2), _coconut_case_rest_3))  #1000 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #1001 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #1001 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Of)  #1001 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_8))[0]  #1001 (line in Coconut source)
            _coconut_case_rest_4 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_8))[1]  #1001 (line in Coconut source)
            return _fill_window(n, (*window, _coconut_case_x_3), _coconut_case_rest_4)  #1001 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #1002 (line in Coconut source)
            m = _coconut_sentinel  #1002 (line in Coconut source)
            return Effect(  #1002 (line in Coconut source)
                fmap(lambda s: Delay(lambda: _fill_window(n, window, s)), m))  #1003 (line in Coconut source)
        done = _coconut_sentinel  #1005 (line in Coconut source)
        return _step(window, done)  #1005 (line in Coconut source)


else:  #994 (line in Coconut source)
    @_coconut_tco  #994 (line in Coconut source)
    @_coconut_match_params('3 n, window, stream', {"n": 'int', "window": 'T.Tuple[T.Any, ...]', "stream": '_Any', "return": '_Any'})  #994 (line in Coconut source)
    def _window_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #994 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #994 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #994 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #994 (line in Coconut source)
        if not _coconut_match_check_13:  #996 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("window" not in _coconut_match_kwargs):  #996 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #996 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_args[1]  #996 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[2]  #996 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, Step):  #996 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_fields(_coconut_match_temp_95, Step, 'Step', 1)  # type: _coconut_matched_fields  #996 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #996 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut_match_temp_96[0]  #996 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_97, Of):  #996 (line in Coconut source)
                            _coconut_match_temp_98 = _coconut_match_fields(_coconut_match_temp_97, Of, 'Of', 2)  # type: _coconut_matched_fields  #996 (line in Coconut source)
                            if _coconut_match_temp_98 is not None:  #996 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_98[0]  #996 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_98[1]  #996 (line in Coconut source)
                                if not _coconut_match_kwargs:  #996 (line in Coconut source)
                                    _coconut_match_check_13 = True  #996 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_98 is None:  #996 (line in Coconut source)
                                _coconut_match_check_13 = None  #996 (line in Coconut source)
                                _coconut_match_left_out_12 = (_coconut_match_temp_97, Of, 'Of', 2, ())  #996 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_96 is None:  #996 (line in Coconut source)
                        _coconut_match_check_13 = None  #996 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_95, Step, 'Step', 1, ())  #996 (line in Coconut source)
            if _coconut_match_check_13:  #996 (line in Coconut source)
                n = _coconut_match_set_name_n  #996 (line in Coconut source)
                window = _coconut_match_set_name_window  #996 (line in Coconut source)
                x = _coconut_match_set_name_x  #996 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #996 (line in Coconut source)
                if len(window) + 1 == n:  #999 (line in Coconut source)

                    return _coconut_tail_call_of(_step)((*window, x), _slide((*window, x), rest))  #1000 (line in Coconut source)
                else:  #999 (line in Coconut source)
                    _coconut_match_check_13 = False  #996 (line in Coconut source)

        if not _coconut_match_check_13:  #1001 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("window" not in _coconut_match_kwargs):  #1001 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #1001 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_args[1]  #1001 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[2]  #1001 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_99, Step):  #1001 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_fields(_coconut_match_temp_99, Step, 'Step', 1)  # type: _coconut_matched_fields  #1001 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #1001 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_match_temp_100[0]  #1001 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_101, Of):  #1001 (line in Coconut source)
                            _coconut_match_temp_102 = _coconut_match_fields(_coconut_match_temp_101, Of, 'Of', 2)  # type: _coconut_matched_fields  #1001 (line in Coconut source)
                            if _coconut_match_temp_102 is not None:  #1001 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_102[0]  #1001 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_102[1]  #1001 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1001 (line in Coconut source)
                                    _coconut_match_check_13 = True  #1001 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_102 is None:  #1001 (line in Coconut source)
                                _coconut_match_check_13 = None  #1001 (line in Coconut source)
                                _coconut_match_left_out_12 = (_coconut_match_temp_101, Of, 'Of', 2, ())  #1001 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_100 is None:  #1001 (line in Coconut source)
                        _coconut_match_check_13 = None  #1001 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_99, Step, 'Step', 1, ())  #1001 (line in Coconut source)
            if _coconut_match_check_13:  #1001 (line in Coconut source)
                n = _coconut_match_set_name_n  #1001 (line in Coconut source)
                window = _coconut_match_set_name_window  #1001 (line in Coconut source)
                x = _coconut_match_set_name_x  #1001 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1001 (line in Coconut source)

                return _coconut_tail_call_of(_fill_window)(n, (*window, x), rest)  #1001 (line in Coconut source)

        if not _coconut_match_check_13:  #1002 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("window" not in _coconut_match_kwargs):  #1002 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #1002 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_args[1]  #1002 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[2]  #1002 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_103, Effect):  #1002 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_fields(_coconut_match_temp_103, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1002 (line in Coconut source)
                    if _coconut_match_temp_104 is not None:  #1002 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_104[0]  #1002 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1002 (line in Coconut source)
                            _coconut_match_check_13 = True  #1002 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_104 is None:  #1002 (line in Coconut source)
                        _coconut_match_check_13 = None  #1002 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_103, Effect, 'Effect', 1, ())  #1002 (line in Coconut source)
            if _coconut_match_check_13:  #1002 (line in Coconut source)
                n = _coconut_match_set_name_n  #1002 (line in Coconut source)
                window = _coconut_match_set_name_window  #1002 (line in Coconut source)
                m = _coconut_match_set_name_m  #1002 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(  #1002 (line in Coconut source)
                    fmap(lambda s: Delay(lambda: _fill_window(n, window, s)), m))  #1003 (line in Coconut source)

        if not _coconut_match_check_13:  #1005 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("window" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #1005 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("window")  #1005 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #1005 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_temp_105  #1005 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_106  #1005 (line in Coconut source)
                if not _coconut_match_kwargs:  #1005 (line in Coconut source)
                    _coconut_match_check_13 = True  #1005 (line in Coconut source)
            if _coconut_match_check_13:  #1005 (line in Coconut source)
                window = _coconut_match_set_name_window  #1005 (line in Coconut source)
                done = _coconut_match_set_name_done  #1005 (line in Coconut source)

                return _coconut_tail_call_of(_step)(window, done)  #1005 (line in Coconut source)



        if not _coconut_match_check_13:  #994 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _window_step', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_13 is None and _coconut_match_left_out_12)  #994 (line in Coconut source)




@_coconut_tco  #1008 (line in Coconut source)
def _slide(window: T.Tuple[T.Any, ...], stream: T.Any) -> _Any:  #1008 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(  #1008 (line in Coconut source)
        _slide, window),  #1009 (line in Coconut source)
        lambda x, rest: _step((*window[1:], x), _slide((*window[1:], x), rest)),  #1010 (line in Coconut source)
        stream)  #1011 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slide)  #1008 (line in Coconut source)


@_coconut_tco  #1015 (line in Coconut source)
def _best_of_window(better: _coconut.typing.Callable[[T.Any, T.Any], bool], n: int, stream: T.Any) -> _Any:  #1015 (line in Coconut source)
    """Of each window, the element that nothing after it is better than."""  #1016 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(  #1017 (line in Coconut source)
        lambda window: Just(  #1018 (line in Coconut source)
            reduce(lambda x, y: y if better(y, x) else x, window)  #1019 (line in Coconut source)
        ) if window else nothing,  #1020 (line in Coconut source)
        slidingWindow(n, stream))  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_of_window)  #1015 (line in Coconut source)


@_coconut_tco  #1025 (line in Coconut source)
def slidingWindowMinBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], n: int, stream: T.Any) -> _Any:  #1025 (line in Coconut source)
    """
    slidingWindowMinBy :: Monad m => (a -> a -> Ordering) -> Int -> Stream (Of a) m b -> Stream (Of a) m b
    """  #1028 (line in Coconut source)
    return _coconut_tail_call_of(_best_of_window)(lambda new, old: cmp(old, new) == GT(), n, stream)  #1029 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMinBy)  #1025 (line in Coconut source)


@_coconut_tco  #1032 (line in Coconut source)
def slidingWindowMaxBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], n: int, stream: T.Any) -> _Any:  #1032 (line in Coconut source)
    """
    slidingWindowMaxBy :: Monad m => (a -> a -> Ordering) -> Int -> Stream (Of a) m b -> Stream (Of a) m b
    -- the last of them, if several are the greatest
    """  #1036 (line in Coconut source)
    return _coconut_tail_call_of(_best_of_window)(lambda new, old: cmp(old, new) != GT(), n, stream)  #1037 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMaxBy)  #1032 (line in Coconut source)


@_coconut_tco  #1040 (line in Coconut source)
def slidingWindowMinOn(key: _coconut.typing.Callable[[T.Any], T.Any], n: int, stream: T.Any) -> _Any:  #1040 (line in Coconut source)
    """
    slidingWindowMinOn :: (Monad m, Ord p) => (a -> p) -> Int -> Stream (Of a) m b -> Stream (Of a) m b
    """  #1043 (line in Coconut source)
    return _coconut_tail_call_of(slidingWindowMinBy)(lambda x, y: compare(key(x), key(y)), n, stream)  #1044 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMinOn)  #1040 (line in Coconut source)


@_coconut_tco  #1047 (line in Coconut source)
def slidingWindowMaxOn(key: _coconut.typing.Callable[[T.Any], T.Any], n: int, stream: T.Any) -> _Any:  #1047 (line in Coconut source)
    """
    slidingWindowMaxOn :: (Monad m, Ord p) => (a -> p) -> Int -> Stream (Of a) m b -> Stream (Of a) m b
    """  #1050 (line in Coconut source)
    return _coconut_tail_call_of(slidingWindowMaxBy)(lambda x, y: compare(key(x), key(y)), n, stream)  #1051 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMaxOn)  #1047 (line in Coconut source)


@_coconut_tco  #1054 (line in Coconut source)
def slidingWindowMin(n: int, stream: T.Any) -> _Any:  #1054 (line in Coconut source)
    """
    slidingWindowMin :: (Monad m, Ord a) => Int -> Stream (Of a) m b -> Stream (Of a) m b
    -- the least of each n consecutive elements
    """  #1058 (line in Coconut source)
    return _coconut_tail_call_of(slidingWindowMinBy)(compare, n, stream)  #1059 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMin)  #1054 (line in Coconut source)


@_coconut_tco  #1062 (line in Coconut source)
def slidingWindowMax(n: int, stream: T.Any) -> _Any:  #1062 (line in Coconut source)
    """
    slidingWindowMax :: (Monad m, Ord a) => Int -> Stream (Of a) m b -> Stream (Of a) m b
    """  #1065 (line in Coconut source)
    return _coconut_tail_call_of(slidingWindowMaxBy)(compare, n, stream)  #1066 (line in Coconut source)


# Two kinds of elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMax)  #1062 (line in Coconut source)


if TYPE_CHECKING:  #1072 (line in Coconut source)
    @_coconut_tco  #1072 (line in Coconut source)
    def _side(is_right: bool, x: T.Any) -> Sum:  #1072 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #1072 (line in Coconut source)
            if is_right is True or is_right is False:  #1072 (line in Coconut source)
                pass  #1072 (line in Coconut source)
            else:  #1072 (line in Coconut source)
                _coconut.match_must_be_total(is_right)  #1072 (line in Coconut source)
        if _coconut.isinstance(is_right, _coconut.bool) and is_right is True:  #1074 (line in Coconut source)
            return InR(x)  #1074 (line in Coconut source)
        if _coconut.isinstance(is_right, _coconut.bool) and is_right is False:  #1075 (line in Coconut source)
            return InL(x)  #1075 (line in Coconut source)


        raise _coconut.NotImplementedError  #1072 (line in Coconut source)
else:  #1072 (line in Coconut source)
    @_coconut_tco  #1072 (line in Coconut source)
    @_coconut_match_params('1 is_right, x', {"is_right": 'bool', "x": 'T.Any', "return": 'Sum'})  #1072 (line in Coconut source)
    def _side(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1072 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #1072 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1072 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1072 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1072 (line in Coconut source)
        if not _coconut_match_check_14:  #1074 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1074 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #1074 (line in Coconut source)
                if _coconut_match_args[0] is True:  #1074 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #1074 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_107  #1074 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1074 (line in Coconut source)
                        _coconut_match_check_14 = True  #1074 (line in Coconut source)
            if _coconut_match_check_14:  #1074 (line in Coconut source)
                x = _coconut_match_set_name_x  #1074 (line in Coconut source)

                return _coconut_tail_call_of(InR)(x)  #1074 (line in Coconut source)

        if not _coconut_match_check_14:  #1075 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1075 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #1075 (line in Coconut source)
                if _coconut_match_args[0] is False:  #1075 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #1075 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_108  #1075 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1075 (line in Coconut source)
                        _coconut_match_check_14 = True  #1075 (line in Coconut source)
            if _coconut_match_check_14:  #1075 (line in Coconut source)
                x = _coconut_match_set_name_x  #1075 (line in Coconut source)

                return _coconut_tail_call_of(InL)(x)  #1075 (line in Coconut source)



        if _coconut_match_check_14 is False:  #1072 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _side', _coconut_match_args, _coconut_match_kwargs)  #1072 (line in Coconut source)




@_coconut_tco  #1078 (line in Coconut source)
def distinguish(pred: _coconut.typing.Callable[[T.Any], bool], pair: Of[T.Any, T.Any]) -> Sum:  #1078 (line in Coconut source)
    """
    distinguish :: (a -> Bool) -> Of a r -> Sum (Of a) (Of a) r
    -- for use with maps, and then separate or groups
    """  #1082 (line in Coconut source)
    return _coconut_tail_call_of(_side)(bool(pred(pair.elem)), pair)  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinguish)  #1078 (line in Coconut source)


if TYPE_CHECKING:  #1086 (line in Coconut source)
    @_coconut_tco  #1086 (line in Coconut source)
    def eitherToSum(pair: Of[Either[T.Any, T.Any], T.Any]) -> Sum:  #1086 (line in Coconut source)
        """
    eitherToSum :: Of (Either a b) r -> Sum (Of a) (Of b) r
    """  #1086 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #1086 (line in Coconut source)
            if _coconut.isinstance(pair, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1086 (line in Coconut source)
                _coconut_exhaustiveness_field_4 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(pair))[0]  #1086 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #1086 (line in Coconut source)
                    pass  #1086 (line in Coconut source)
                else:  #1086 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #1086 (line in Coconut source)
            else:  #1086 (line in Coconut source)
                _coconut.match_must_be_total(pair)  #1086 (line in Coconut source)
        _coconut_case_fields_34 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1091 (line in Coconut source)
        _coconut_case_fields_35 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #1091 (line in Coconut source)
        _coconut_case_fields_36 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1092 (line in Coconut source)
        _coconut_case_fields_37 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #1092 (line in Coconut source)
        if _coconut.isinstance(pair, Of) and _coconut.bool():  #1091 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(pair))[0]  #1091 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, Left)  #1091 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_9))[0]  #1091 (line in Coconut source)
            _coconut_case_rest_5 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(pair))[1]  #1091 (line in Coconut source)
            return InL(Of(_coconut_case_x_4, _coconut_case_rest_5))  #1091 (line in Coconut source)
        if _coconut.isinstance(pair, Of) and _coconut.bool():  #1092 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(pair))[0]  #1092 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, Right)  #1092 (line in Coconut source)
            _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_10))[0]  #1092 (line in Coconut source)
            _coconut_case_rest_6 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(pair))[1]  #1092 (line in Coconut source)
            return InR(Of(_coconut_case_x_5, _coconut_case_rest_6))  #1092 (line in Coconut source)


        raise _coconut.NotImplementedError  #1086 (line in Coconut source)
else:  #1086 (line in Coconut source)
    @_coconut_tco  #1086 (line in Coconut source)
    @_coconut_match_params('1 pair', {"pair": 'Of[Either[T.Any, T.Any], T.Any]', "return": 'Sum'})  #1086 (line in Coconut source)
    def eitherToSum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1086 (line in Coconut source)
        """
    eitherToSum :: Of (Either a b) r -> Sum (Of a) (Of b) r
    """  #1086 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #1086 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1086 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1086 (line in Coconut source)
        if not _coconut_match_check_15:  #1091 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1091 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0]  #1091 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_109, Of):  #1091 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_fields(_coconut_match_temp_109, Of, 'Of', 2)  # type: _coconut_matched_fields  #1091 (line in Coconut source)
                    if _coconut_match_temp_110 is not None:  #1091 (line in Coconut source)
                        _coconut_match_temp_111 = _coconut_match_temp_110[0]  #1091 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_110[1]  #1091 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_111, Left):  #1091 (line in Coconut source)
                            _coconut_match_temp_112 = _coconut_match_fields(_coconut_match_temp_111, Left, 'Left', 1)  # type: _coconut_matched_fields  #1091 (line in Coconut source)
                            if _coconut_match_temp_112 is not None:  #1091 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_112[0]  #1091 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1091 (line in Coconut source)
                                    _coconut_match_check_15 = True  #1091 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_112 is None:  #1091 (line in Coconut source)
                                _coconut_match_check_15 = None  #1091 (line in Coconut source)
                                _coconut_match_left_out_13 = (_coconut_match_temp_111, Left, 'Left', 1, ())  #1091 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_110 is None:  #1091 (line in Coconut source)
                        _coconut_match_check_15 = None  #1091 (line in Coconut source)
                        _coconut_match_left_out_13 = (_coconut_match_temp_109, Of, 'Of', 2, ())  #1091 (line in Coconut source)
            if _coconut_match_check_15:  #1091 (line in Coconut source)
                x = _coconut_match_set_name_x  #1091 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1091 (line in Coconut source)

                return _coconut_tail_call_of(InL)(Of(x, rest))  #1091 (line in Coconut source)

        if not _coconut_match_check_15:  #1092 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1092 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[0]  #1092 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_113, Of):  #1092 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_fields(_coconut_match_temp_113, Of, 'Of', 2)  # type: _coconut_matched_fields  #1092 (line in Coconut source)
                    if _coconut_match_temp_114 is not None:  #1092 (line in Coconut source)
                        _coconut_match_temp_115 = _coconut_match_temp_114[0]  #1092 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_114[1]  #1092 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_115, Right):  #1092 (line in Coconut source)
                            _coconut_match_temp_116 = _coconut_match_fields(_coconut_match_temp_115, Right, 'Right', 1)  # type: _coconut_matched_fields  #1092 (line in Coconut source)
                            if _coconut_match_temp_116 is not None:  #1092 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_116[0]  #1092 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1092 (line in Coconut source)
                                    _coconut_match_check_15 = True  #1092 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_116 is None:  #1092 (line in Coconut source)
                                _coconut_match_check_15 = None  #1092 (line in Coconut source)
                                _coconut_match_left_out_13 = (_coconut_match_temp_115, Right, 'Right', 1, ())  #1092 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_114 is None:  #1092 (line in Coconut source)
                        _coconut_match_check_15 = None  #1092 (line in Coconut source)
                        _coconut_match_left_out_13 = (_coconut_match_temp_113, Of, 'Of', 2, ())  #1092 (line in Coconut source)
            if _coconut_match_check_15:  #1092 (line in Coconut source)
                x = _coconut_match_set_name_x  #1092 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1092 (line in Coconut source)

                return _coconut_tail_call_of(InR)(Of(x, rest))  #1092 (line in Coconut source)



        if not _coconut_match_check_15:  #1086 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherToSum', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_15 is None and _coconut_match_left_out_13)  #1086 (line in Coconut source)




if TYPE_CHECKING:  #1095 (line in Coconut source)
    @_coconut_tco  #1095 (line in Coconut source)
    def sumToEither(pair: Sum) -> Of[Either[T.Any, T.Any], T.Any]:  #1095 (line in Coconut source)
        """
    sumToEither :: Sum (Of a) (Of b) r -> Of (Either a b) r
    """  #1095 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #1095 (line in Coconut source)
            if _coconut.isinstance(pair, _coconut.unhandled_data_type(InL, 1)[0] or InL) and _coconut.isinstance(pair, _coconut.unhandled_data_type(InR, 1)[0] or InR):  #1095 (line in Coconut source)
                pass  #1095 (line in Coconut source)
            elif _coconut.isinstance(pair, _coconut.unhandled_data_type(InL, 1)[0] or InL):  #1095 (line in Coconut source)
                _coconut.match_unhandled(pair)  #1095 (line in Coconut source)
                _coconut_exhaustiveness_field_5 = _coconut.data_fields_tuple(_coconut.fields_of(InL)(pair))[0]  #1095 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1095 (line in Coconut source)
                    pass  #1095 (line in Coconut source)
                else:  #1095 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_5)  #1095 (line in Coconut source)
            elif _coconut.isinstance(pair, _coconut.unhandled_data_type(InR, 1)[0] or InR):  #1095 (line in Coconut source)
                _coconut.match_unhandled(pair)  #1095 (line in Coconut source)
                _coconut_exhaustiveness_field_6 = _coconut.data_fields_tuple(_coconut.fields_of(InR)(pair))[0]  #1095 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_6, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1095 (line in Coconut source)
                    pass  #1095 (line in Coconut source)
                else:  #1095 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_6)  #1095 (line in Coconut source)
            else:  #1095 (line in Coconut source)
                _coconut.match_must_be_total(pair)  #1095 (line in Coconut source)
        _coconut_case_fields_38 = _coconut_match_fields(None, InL, 'InL', 1)  # type: _coconut_matched_fields  #1100 (line in Coconut source)
        _coconut_case_fields_39 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1100 (line in Coconut source)
        _coconut_case_fields_40 = _coconut_match_fields(None, InR, 'InR', 1)  # type: _coconut_matched_fields  #1101 (line in Coconut source)
        _coconut_case_fields_41 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1101 (line in Coconut source)
        if _coconut.isinstance(pair, InL) and _coconut.bool():  #1100 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(InL)(pair))[0]  #1100 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, Of)  #1100 (line in Coconut source)
            _coconut_case_x_6 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_11))[0]  #1100 (line in Coconut source)
            _coconut_case_rest_7 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_11))[1]  #1100 (line in Coconut source)
            return Of(Left(_coconut_case_x_6), _coconut_case_rest_7)  #1100 (line in Coconut source)
        if _coconut.isinstance(pair, InR) and _coconut.bool():  #1101 (line in Coconut source)
            _coconut_case_item_12 = _coconut.data_fields_tuple(_coconut.fields_of(InR)(pair))[0]  #1101 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, Of)  #1101 (line in Coconut source)
            _coconut_case_x_7 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_12))[0]  #1101 (line in Coconut source)
            _coconut_case_rest_8 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_12))[1]  #1101 (line in Coconut source)
            return Of(Right(_coconut_case_x_7), _coconut_case_rest_8)  #1101 (line in Coconut source)


        raise _coconut.NotImplementedError  #1095 (line in Coconut source)
else:  #1095 (line in Coconut source)
    @_coconut_tco  #1095 (line in Coconut source)
    @_coconut_match_params('1 pair', {"pair": 'Sum', "return": 'Of[Either[T.Any, T.Any], T.Any]'})  #1095 (line in Coconut source)
    def sumToEither(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1095 (line in Coconut source)
        """
    sumToEither :: Sum (Of a) (Of b) r -> Of (Either a b) r
    """  #1095 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #1095 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1095 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1095 (line in Coconut source)
        if not _coconut_match_check_16:  #1100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1100 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[0]  #1100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_117, InL):  #1100 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_fields(_coconut_match_temp_117, InL, 'InL', 1)  # type: _coconut_matched_fields  #1100 (line in Coconut source)
                    if _coconut_match_temp_118 is not None:  #1100 (line in Coconut source)
                        _coconut_match_temp_119 = _coconut_match_temp_118[0]  #1100 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_119, Of):  #1100 (line in Coconut source)
                            _coconut_match_temp_120 = _coconut_match_fields(_coconut_match_temp_119, Of, 'Of', 2)  # type: _coconut_matched_fields  #1100 (line in Coconut source)
                            if _coconut_match_temp_120 is not None:  #1100 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_120[0]  #1100 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_120[1]  #1100 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1100 (line in Coconut source)
                                    _coconut_match_check_16 = True  #1100 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_120 is None:  #1100 (line in Coconut source)
                                _coconut_match_check_16 = None  #1100 (line in Coconut source)
                                _coconut_match_left_out_14 = (_coconut_match_temp_119, Of, 'Of', 2, ())  #1100 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_118 is None:  #1100 (line in Coconut source)
                        _coconut_match_check_16 = None  #1100 (line in Coconut source)
                        _coconut_match_left_out_14 = (_coconut_match_temp_117, InL, 'InL', 1, ())  #1100 (line in Coconut source)
            if _coconut_match_check_16:  #1100 (line in Coconut source)
                x = _coconut_match_set_name_x  #1100 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1100 (line in Coconut source)

                return _coconut_tail_call_of(Of)(Left(x), rest)  #1100 (line in Coconut source)

        if not _coconut_match_check_16:  #1101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1101 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[0]  #1101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_121, InR):  #1101 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_fields(_coconut_match_temp_121, InR, 'InR', 1)  # type: _coconut_matched_fields  #1101 (line in Coconut source)
                    if _coconut_match_temp_122 is not None:  #1101 (line in Coconut source)
                        _coconut_match_temp_123 = _coconut_match_temp_122[0]  #1101 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_123, Of):  #1101 (line in Coconut source)
                            _coconut_match_temp_124 = _coconut_match_fields(_coconut_match_temp_123, Of, 'Of', 2)  # type: _coconut_matched_fields  #1101 (line in Coconut source)
                            if _coconut_match_temp_124 is not None:  #1101 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_124[0]  #1101 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_124[1]  #1101 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1101 (line in Coconut source)
                                    _coconut_match_check_16 = True  #1101 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_124 is None:  #1101 (line in Coconut source)
                                _coconut_match_check_16 = None  #1101 (line in Coconut source)
                                _coconut_match_left_out_14 = (_coconut_match_temp_123, Of, 'Of', 2, ())  #1101 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_122 is None:  #1101 (line in Coconut source)
                        _coconut_match_check_16 = None  #1101 (line in Coconut source)
                        _coconut_match_left_out_14 = (_coconut_match_temp_121, InR, 'InR', 1, ())  #1101 (line in Coconut source)
            if _coconut_match_check_16:  #1101 (line in Coconut source)
                x = _coconut_match_set_name_x  #1101 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1101 (line in Coconut source)

                return _coconut_tail_call_of(Of)(Right(x), rest)  #1101 (line in Coconut source)



        if not _coconut_match_check_16:  #1095 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sumToEither', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_16 is None and _coconut_match_left_out_14)  #1095 (line in Coconut source)




@_coconut_tco  #1104 (line in Coconut source)
def composeToSum(pair: Compose) -> Sum:  #1104 (line in Coconut source)
    """
    composeToSum :: Compose (Of Bool) f r -> Sum f f r
    """  #1107 (line in Coconut source)
    return _coconut_tail_call_of(_side)(pair.getCompose.elem, pair.getCompose.rest)  #1108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composeToSum)  #1104 (line in Coconut source)


if TYPE_CHECKING:  #1111 (line in Coconut source)
    @_coconut_tco  #1111 (line in Coconut source)
    def sumToCompose(side: Sum) -> Compose:  #1111 (line in Coconut source)
        """
    sumToCompose :: Sum f f r -> Compose (Of Bool) f r
    """  #1111 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #1111 (line in Coconut source)
            if _coconut.isinstance(side, _coconut.unhandled_data_type(InL, 1)[0] or InL) or _coconut.isinstance(side, _coconut.unhandled_data_type(InR, 1)[0] or InR):  #1111 (line in Coconut source)
                pass  #1111 (line in Coconut source)
            else:  #1111 (line in Coconut source)
                _coconut.match_must_be_total(side)  #1111 (line in Coconut source)
        _coconut_case_fields_42 = _coconut_match_fields(None, InL, 'InL', 1)  # type: _coconut_matched_fields  #1116 (line in Coconut source)
        _coconut_case_fields_43 = _coconut_match_fields(None, InR, 'InR', 1)  # type: _coconut_matched_fields  #1117 (line in Coconut source)
        if _coconut.isinstance(side, InL):  #1116 (line in Coconut source)
            _coconut_case_layer_0 = _coconut.data_fields_tuple(_coconut.fields_of(InL)(side))[0]  #1116 (line in Coconut source)
            return Compose(Of(False, _coconut_case_layer_0))  #1116 (line in Coconut source)
        if _coconut.isinstance(side, InR):  #1117 (line in Coconut source)
            _coconut_case_layer_1 = _coconut.data_fields_tuple(_coconut.fields_of(InR)(side))[0]  #1117 (line in Coconut source)
            return Compose(Of(True, _coconut_case_layer_1))  #1117 (line in Coconut source)


        raise _coconut.NotImplementedError  #1111 (line in Coconut source)
else:  #1111 (line in Coconut source)
    @_coconut_tco  #1111 (line in Coconut source)
    @_coconut_match_params('1 side', {"side": 'Sum', "return": 'Compose'})  #1111 (line in Coconut source)
    def sumToCompose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1111 (line in Coconut source)
        """
    sumToCompose :: Sum f f r -> Compose (Of Bool) f r
    """  #1111 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #1111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1111 (line in Coconut source)
        if not _coconut_match_check_17:  #1116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1116 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[0]  #1116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_125, InL):  #1116 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_fields(_coconut_match_temp_125, InL, 'InL', 1)  # type: _coconut_matched_fields  #1116 (line in Coconut source)
                    if _coconut_match_temp_126 is not None:  #1116 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_126[0]  #1116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1116 (line in Coconut source)
                            _coconut_match_check_17 = True  #1116 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_126 is None:  #1116 (line in Coconut source)
                        _coconut_match_check_17 = None  #1116 (line in Coconut source)
                        _coconut_match_left_out_15 = (_coconut_match_temp_125, InL, 'InL', 1, ())  #1116 (line in Coconut source)
            if _coconut_match_check_17:  #1116 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #1116 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(Of(False, layer))  #1116 (line in Coconut source)

        if not _coconut_match_check_17:  #1117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1117 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[0]  #1117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_127, InR):  #1117 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_fields(_coconut_match_temp_127, InR, 'InR', 1)  # type: _coconut_matched_fields  #1117 (line in Coconut source)
                    if _coconut_match_temp_128 is not None:  #1117 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_128[0]  #1117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1117 (line in Coconut source)
                            _coconut_match_check_17 = True  #1117 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_128 is None:  #1117 (line in Coconut source)
                        _coconut_match_check_17 = None  #1117 (line in Coconut source)
                        _coconut_match_left_out_15 = (_coconut_match_temp_127, InR, 'InR', 1, ())  #1117 (line in Coconut source)
            if _coconut_match_check_17:  #1117 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #1117 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(Of(True, layer))  #1117 (line in Coconut source)



        if not _coconut_match_check_17:  #1111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sumToCompose', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_17 is None and _coconut_match_left_out_15)  #1111 (line in Coconut source)




@_coconut_tco  #1120 (line in Coconut source)
def partitionEithers(stream: T.Any) -> _Any:  #1120 (line in Coconut source)
    """
    partitionEithers :: Monad m => Stream (Of (Either a b)) m r -> Stream (Of a) (Stream (Of b) m) r
    -- a stream of what's in the Lefts, over one of what's in the Rights:
    --  S.partitionEithers(xs) |> S.toList |> S.toList
    """  #1125 (line in Coconut source)
    return _coconut_tail_call_of(separate)(maps(eitherToSum, stream))  #1126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionEithers)  #1120 (line in Coconut source)


@_coconut_tco  #1129 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #1129 (line in Coconut source)
    """
    partition :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) (Stream (Of a) m) r
    -- a stream of the elements that pred is true of, over one of the rest
    """  #1133 (line in Coconut source)
    return _coconut_tail_call_of(separate)(maps(_coconut_partial(distinguish, _coconut_base_compose(pred, ((_coconut.operator.not_), 0, False))), stream))  #1134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #1129 (line in Coconut source)


@_coconut_tco  #1137 (line in Coconut source)
def unzip(stream: T.Any) -> _Any:  #1137 (line in Coconut source)
    """
    unzip :: Monad m => Stream (Of (a, b)) m r -> Stream (Of a) (Stream (Of b) m) r
    """  #1140 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(  #1141 (line in Coconut source)
        lambda layer: _step(layer.elem[0], Effect(_step(layer.elem[1], Return(layer.rest)))),  #1142 (line in Coconut source)
        stream)  #1143 (line in Coconut source)


# Several streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #1137 (line in Coconut source)


@_coconut_tco  #1150 (line in Coconut source)
def zipWith3(  #1150 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #1151 (line in Coconut source)
    xs: T.Any,  #1152 (line in Coconut source)
    ys: T.Any,  #1153 (line in Coconut source)
    zs: T.Any  #1154 (line in Coconut source)
    ) -> _Any:  #1155 (line in Coconut source)
    """
    zipWith3 :: Monad m => (a -> b -> c -> d) -> Stream (Of a) m r -> Stream (Of b) m r -> Stream (Of c) m r -> Stream (Of d) m r
    """  #1158 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)(lambda both, z: func(both[0], both[1], z), zip(xs, ys), zs)  #1159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #1150 (line in Coconut source)


@_coconut_tco  #1162 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> _Any:  #1162 (line in Coconut source)
    """
    zipWith :: Monad m => (a -> b -> c) -> Stream (Of a) m r -> Stream (Of b) m r -> Stream (Of c) m r
    -- as long as the shorter one, whose result it has
    """  #1166 (line in Coconut source)
    return _coconut_tail_call_of(zipsWith_)(lambda after, x, y: Of(func(x.elem, y.elem), after(x.rest, y.rest)), xs, ys)  #1167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #1162 (line in Coconut source)


@_coconut_tco  #1170 (line in Coconut source)
def zip(xs: T.Any, ys: T.Any) -> _Any:  #1170 (line in Coconut source)
    """
    zip :: Monad m => Stream (Of a) m r -> Stream (Of b) m r -> Stream (Of (a, b)) m r
    """  #1173 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)(lambda x, y: (x, y), xs, ys)  #1174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #1170 (line in Coconut source)


@_coconut_tco  #1177 (line in Coconut source)
def zip3(xs: T.Any, ys: T.Any, zs: T.Any) -> _Any:  #1177 (line in Coconut source)
    """
    zip3 :: Monad m => Stream (Of a) m r -> Stream (Of b) m r -> Stream (Of c) m r -> Stream (Of (a, b, c)) m r
    """  #1180 (line in Coconut source)
    return _coconut_tail_call_of(zipWith3)(lambda x, y, z: (x, y, z), xs, ys, zs)  #1181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #1177 (line in Coconut source)


@_coconut_tco  #1184 (line in Coconut source)
def mergeBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: T.Any, ys: T.Any) -> _Any:  #1184 (line in Coconut source)
    """
    mergeBy :: Monad m => (a -> a -> Ordering) -> Stream (Of a) m r -> Stream (Of a) m s -> Stream (Of a) m (r, s)
    -- the elements of two streams that are in order, in order, with the
    --  results of both
    """  #1189 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _merge_first(cmp, expose(xs), ys))  #1190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeBy)  #1184 (line in Coconut source)


if TYPE_CHECKING:  #1193 (line in Coconut source)
    @_coconut_tco  #1193 (line in Coconut source)
    def _merge_first(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: _Any, ys: _Any) -> _Any:  #1193 (line in Coconut source)

        _coconut_case_fields_44 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #1195 (line in Coconut source)
        _coconut_case_fields_45 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1196 (line in Coconut source)
        if _coconut.isinstance(xs, Step):  #1195 (line in Coconut source)
            _coconut_case_xs_0 = xs  #1195 (line in Coconut source)
            return _merge_second(cmp, _coconut_case_xs_0, expose(ys))  #1195 (line in Coconut source)
        if _coconut.isinstance(xs, Effect):  #1196 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(Effect)(xs))[0]  #1196 (line in Coconut source)
            return Effect(fmap(_coconut_complex_partial(mergeBy, {0: cmp, 2: ys}, 3, ()), m))  #1196 (line in Coconut source)
        done = xs  #1197 (line in Coconut source)
        return (fmap)(lambda s: (T.cast(T.Any, done).result, s), asStream(ys))  #1197 (line in Coconut source)


else:  #1193 (line in Coconut source)
    @_coconut_tco  #1193 (line in Coconut source)
    @_coconut_match_params('0 cmp, xs, ys', {"cmp": '_coconut.typing.Callable[[T.Any, T.Any], Ordering]', "xs": '_Any', "ys": '_Any', "return": '_Any'})  #1193 (line in Coconut source)
    def _merge_first(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1193 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #1193 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1193 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1193 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1193 (line in Coconut source)
        if not _coconut_match_check_18:  #1195 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1195 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("cmp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #1195 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cmp")  #1195 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #1195 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #1195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_130, Step):  #1195 (line in Coconut source)
                    _coconut_match_set_name_cmp = _coconut_match_temp_129  #1195 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_130  #1195 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_fields(_coconut_match_temp_130, Step, 'Step', 1)  # type: _coconut_matched_fields  #1195 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_131  #1195 (line in Coconut source)
                    if _coconut_match_temp_132 is not None:  #1195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1195 (line in Coconut source)
                            _coconut_match_check_18 = True  #1195 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_132 is None:  #1195 (line in Coconut source)
                        _coconut_match_check_18 = None  #1195 (line in Coconut source)
                        _coconut_match_left_out_16 = (_coconut_match_temp_130, Step, 'Step', 1, ())  #1195 (line in Coconut source)
            if _coconut_match_check_18:  #1195 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1195 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1195 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #1195 (line in Coconut source)

                return _coconut_tail_call_of(_merge_second)(cmp, xs, expose(ys))  #1195 (line in Coconut source)

        if not _coconut_match_check_18:  #1196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1196 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("cmp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #1196 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #1196 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[1]  #1196 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #1196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_133, Effect):  #1196 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_fields(_coconut_match_temp_133, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1196 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_134  #1196 (line in Coconut source)
                    if _coconut_match_temp_135 is not None:  #1196 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_135[0]  #1196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1196 (line in Coconut source)
                            _coconut_match_check_18 = True  #1196 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_135 is None:  #1196 (line in Coconut source)
                        _coconut_match_check_18 = None  #1196 (line in Coconut source)
                        _coconut_match_left_out_16 = (_coconut_match_temp_133, Effect, 'Effect', 1, ())  #1196 (line in Coconut source)
            if _coconut_match_check_18:  #1196 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1196 (line in Coconut source)
                m = _coconut_match_set_name_m  #1196 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #1196 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_complex_partial(mergeBy, {0: cmp, 2: ys}, 3, ()), m))  #1196 (line in Coconut source)

        if not _coconut_match_check_18:  #1197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1197 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #1197 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #1197 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #1197 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_136  #1197 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_137  #1197 (line in Coconut source)
                if not _coconut_match_kwargs:  #1197 (line in Coconut source)
                    _coconut_match_check_18 = True  #1197 (line in Coconut source)
            if _coconut_match_check_18:  #1197 (line in Coconut source)
                done = _coconut_match_set_name_done  #1197 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #1197 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda s: (T.cast(T.Any, done).result, s), asStream(ys))  #1197 (line in Coconut source)



        if not _coconut_match_check_18:  #1193 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge_first', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_18 is None and _coconut_match_left_out_16)  #1193 (line in Coconut source)




if TYPE_CHECKING:  #1200 (line in Coconut source)
    @_coconut_tco  #1200 (line in Coconut source)
    def _merge_second(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: _Any, ys: _Any) -> _Any:  #1200 (line in Coconut source)

        _coconut_case_fields_46 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #1202 (line in Coconut source)
        _coconut_case_fields_47 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1202 (line in Coconut source)
        _coconut_case_fields_48 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #1207 (line in Coconut source)
        _coconut_case_fields_49 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1207 (line in Coconut source)
        _coconut_case_fields_50 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1208 (line in Coconut source)
        if _coconut.isinstance(xs,  #1204 (line in Coconut source)
            Step) and _coconut.isinstance(ys,  #1205 (line in Coconut source)
            Step) and _coconut.bool():  #1204 (line in Coconut source)
            _coconut_case_item_13 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(xs))[0]  #1205 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, Of)  #1205 (line in Coconut source)
            _coconut_case_item_14 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(ys))[0]  #1205 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, Of)  #1205 (line in Coconut source)
            _coconut_case_x_8 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_13))[0]  #1205 (line in Coconut source)
            _coconut_case_xs_1 = xs  #1205 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_14))[0]  #1205 (line in Coconut source)
            later = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_14))[1]  #1205 (line in Coconut source)
            if cmp(_coconut_case_x_8, y) == GT():  #1205 (line in Coconut source)
                return _step(y, mergeBy(cmp, _coconut_case_xs_1, later))  #1206 (line in Coconut source)
        if _coconut.isinstance(xs, Step) and _coconut.isinstance(ys, Step) and _coconut.bool():  #1207 (line in Coconut source)
            _coconut_case_item_15 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(xs))[0]  #1207 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, Of)  #1207 (line in Coconut source)
            _coconut_case_x_9 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_15))[0]  #1207 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_15))[1]  #1207 (line in Coconut source)
            _coconut_case_ys_0 = ys  #1207 (line in Coconut source)
            return _step(_coconut_case_x_9, mergeBy(cmp, rest, _coconut_case_ys_0))  #1207 (line in Coconut source)
        if _coconut.isinstance(ys, Effect):  #1208 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_sentinel  #1208 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(Effect)(ys))[0]  #1208 (line in Coconut source)
            return Effect(fmap(_coconut_partial(mergeBy, cmp, _coconut_case_xs_2), m))  #1208 (line in Coconut source)
        _coconut_case_xs_3 = done = _coconut_sentinel  #1209 (line in Coconut source)
        return (fmap)(lambda r: (r, T.cast(T.Any, done).result), _coconut_case_xs_3)  #1209 (line in Coconut source)


else:  #1200 (line in Coconut source)
    @_coconut_tco  #1200 (line in Coconut source)
    @_coconut_match_params('0 cmp, xs, ys', {"cmp": '_coconut.typing.Callable[[T.Any, T.Any], Ordering]', "xs": '_Any', "ys": '_Any', "return": '_Any'})  #1200 (line in Coconut source)
    def _merge_second(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1200 (line in Coconut source)

        _coconut_match_check_19 = False  # type: _coconut.bool  #1200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1200 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1200 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1200 (line in Coconut source)
        if not _coconut_match_check_19:  #1202 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("cmp" not in _coconut_match_kwargs) and ("xs" not in _coconut_match_kwargs):  #1202 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #1202 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[1]  #1202 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[1]  #1202 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[2]  #1202 (line in Coconut source)
                if (  #1202 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_138,  #1203 (line in Coconut source)
                    Step)) and (_coconut.isinstance(_coconut_match_temp_139, Step)):  #1204 (line in Coconut source)
                    _coconut_match_temp_140 = _coconut_match_fields(_coconut_match_temp_138, Step, 'Step', 1)  # type: _coconut_matched_fields  #1202 (line in Coconut source)
                    _coconut_match_temp_141 = _coconut_match_fields(_coconut_match_temp_139, Step, 'Step', 1)  # type: _coconut_matched_fields  #1202 (line in Coconut source)
                    if (_coconut_match_temp_140 is not None) and (_coconut_match_temp_141 is not None):  #1202 (line in Coconut source)
                        _coconut_match_temp_142 = _coconut_match_temp_140[0]  #1202 (line in Coconut source)
                        _coconut_match_temp_143 = _coconut_match_temp_141[0]  #1202 (line in Coconut source)
                        if (  #1202 (line in Coconut source)
                            _coconut.isinstance(_coconut_match_temp_142, Of)) and (  #1204 (line in Coconut source)
                            _coconut.isinstance(_coconut_match_temp_143, Of)):  #1205 (line in Coconut source)
                            _coconut_match_temp_144 = _coconut_match_fields(_coconut_match_temp_142, Of, 'Of', 2)  # type: _coconut_matched_fields  #1202 (line in Coconut source)
                            _coconut_match_temp_145 = _coconut_match_fields(_coconut_match_temp_143, Of, 'Of', 2)  # type: _coconut_matched_fields  #1202 (line in Coconut source)
                            if (_coconut_match_temp_144 is not None) and (_coconut_match_temp_145 is not None):  #1202 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_144[0]  #1202 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_145[0]  #1202 (line in Coconut source)
                                _coconut_match_set_name_later = _coconut_match_temp_145[1]  #1202 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1202 (line in Coconut source)
                                    _coconut_match_check_19 = True  #1202 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_144 is None:  #1202 (line in Coconut source)
                                _coconut_match_check_19 = None  #1202 (line in Coconut source)
                                _coconut_match_left_out_17 = (_coconut_match_temp_142, Of, 'Of', 2, ())  #1202 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_140 is None:  #1202 (line in Coconut source)
                        _coconut_match_check_19 = None  #1202 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_138, Step, 'Step', 1, ())  #1202 (line in Coconut source)
            if _coconut_match_check_19:  #1202 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1202 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1202 (line in Coconut source)
                x = _coconut_match_set_name_x  #1202 (line in Coconut source)
                y = _coconut_match_set_name_y  #1202 (line in Coconut source)
                later = _coconut_match_set_name_later  #1202 (line in Coconut source)
                if cmp(x, y) == GT():  #1205 (line in Coconut source)

                    return _coconut_tail_call_of(_step)(y, mergeBy(cmp, xs, later))  #1206 (line in Coconut source)
                else:  #1205 (line in Coconut source)
                    _coconut_match_check_19 = False  #1202 (line in Coconut source)

        if not _coconut_match_check_19:  #1207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1207 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("cmp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #1207 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #1207 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[1]  #1207 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #1207 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_146, Step)) and (_coconut.isinstance(_coconut_match_temp_147, Step)):  #1207 (line in Coconut source)
                    _coconut_match_temp_148 = _coconut_match_fields(_coconut_match_temp_146, Step, 'Step', 1)  # type: _coconut_matched_fields  #1207 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_147  #1207 (line in Coconut source)
                    _coconut_match_temp_149 = _coconut_match_fields(_coconut_match_temp_147, Step, 'Step', 1)  # type: _coconut_matched_fields  #1207 (line in Coconut source)
                    if (_coconut_match_temp_148 is not None) and (_coconut_match_temp_149 is not None):  #1207 (line in Coconut source)
                        _coconut_match_temp_150 = _coconut_match_temp_148[0]  #1207 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_150, Of):  #1207 (line in Coconut source)
                            _coconut_match_temp_151 = _coconut_match_fields(_coconut_match_temp_150, Of, 'Of', 2)  # type: _coconut_matched_fields  #1207 (line in Coconut source)
                            if _coconut_match_temp_151 is not None:  #1207 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_151[0]  #1207 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_151[1]  #1207 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1207 (line in Coconut source)
                                    _coconut_match_check_19 = True  #1207 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_151 is None:  #1207 (line in Coconut source)
                                _coconut_match_check_19 = None  #1207 (line in Coconut source)
                                _coconut_match_left_out_17 = (_coconut_match_temp_150, Of, 'Of', 2, ())  #1207 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_148 is None:  #1207 (line in Coconut source)
                        _coconut_match_check_19 = None  #1207 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_146, Step, 'Step', 1, ())  #1207 (line in Coconut source)
            if _coconut_match_check_19:  #1207 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1207 (line in Coconut source)
                x = _coconut_match_set_name_x  #1207 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1207 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #1207 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, mergeBy(cmp, rest, ys))  #1207 (line in Coconut source)

        if not _coconut_match_check_19:  #1208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("cmp" not in _coconut_match_kwargs) and ("xs" not in _coconut_match_kwargs):  #1208 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #1208 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[1]  #1208 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[2]  #1208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_152, Effect):  #1208 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_fields(_coconut_match_temp_152, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1208 (line in Coconut source)
                    if _coconut_match_temp_153 is not None:  #1208 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_153[0]  #1208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1208 (line in Coconut source)
                            _coconut_match_check_19 = True  #1208 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_153 is None:  #1208 (line in Coconut source)
                        _coconut_match_check_19 = None  #1208 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_152, Effect, 'Effect', 1, ())  #1208 (line in Coconut source)
            if _coconut_match_check_19:  #1208 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1208 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1208 (line in Coconut source)
                m = _coconut_match_set_name_m  #1208 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_partial(mergeBy, cmp, xs), m))  #1208 (line in Coconut source)

        if not _coconut_match_check_19:  #1209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1209 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #1209 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #1209 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #1209 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_154  #1209 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_155  #1209 (line in Coconut source)
                if not _coconut_match_kwargs:  #1209 (line in Coconut source)
                    _coconut_match_check_19 = True  #1209 (line in Coconut source)
            if _coconut_match_check_19:  #1209 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1209 (line in Coconut source)
                done = _coconut_match_set_name_done  #1209 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda r: (r, T.cast(T.Any, done).result), xs)  #1209 (line in Coconut source)



        if not _coconut_match_check_19:  #1200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge_second', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_19 is None and _coconut_match_left_out_17)  #1200 (line in Coconut source)




@_coconut_tco  #1212 (line in Coconut source)
def mergeOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any, ys: T.Any) -> _Any:  #1212 (line in Coconut source)
    """
    mergeOn :: (Monad m, Ord b) => (a -> b) -> Stream (Of a) m r -> Stream (Of a) m s -> Stream (Of a) m (r, s)
    """  #1215 (line in Coconut source)
    return _coconut_tail_call_of(mergeBy)(lambda x, y: compare(key(x), key(y)), xs, ys)  #1216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeOn)  #1212 (line in Coconut source)


@_coconut_tco  #1219 (line in Coconut source)
def merge(xs: T.Any, ys: T.Any) -> _Any:  #1219 (line in Coconut source)
    """
    merge :: (Monad m, Ord a) => Stream (Of a) m r -> Stream (Of a) m s -> Stream (Of a) m (r, s)
    """  #1222 (line in Coconut source)
    return _coconut_tail_call_of(mergeBy)(compare, xs, ys)  #1223 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #1219 (line in Coconut source)


@_coconut_tco  #1229 (line in Coconut source)
def _folding(  #1229 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1230 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1231 (line in Coconut source)
    acc: T.Any,  #1232 (line in Coconut source)
    stream: T.Any  #1233 (line in Coconut source)
    ) -> T.Any:  #1234 (line in Coconut source)
    while True:  #1229 (line in Coconut source)
        _coconut_case_match_to_4 = expose(stream)  #1235 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #1236 (line in Coconut source)
        if TYPE_CHECKING:  #1236 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #1236 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #1236 (line in Coconut source)
            r = _coconut_sentinel  #1236 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Return):  #1236 (line in Coconut source)
            _coconut_match_temp_156 = _coconut_match_fields(_coconut_case_match_to_4, Return, 'Return', 1)  # type: _coconut_matched_fields  #1236 (line in Coconut source)
            if _coconut_match_temp_156 is not None:  #1236 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_156[0]  #1236 (line in Coconut source)
                _coconut_case_match_check_4 = True  #1236 (line in Coconut source)
        if _coconut_case_match_check_4:  #1236 (line in Coconut source)
            r = _coconut_match_set_name_r  #1236 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #1236 (line in Coconut source)
            return _coconut_tail_call_of(pure)(done(acc, r))  #1237 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #1238 (line in Coconut source)
            if TYPE_CHECKING:  #1238 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1238 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1238 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #1238 (line in Coconut source)
                x = _coconut_sentinel  #1238 (line in Coconut source)
                rest = _coconut_sentinel  #1238 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Step):  #1238 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_fields(_coconut_case_match_to_4, Step, 'Step', 1)  # type: _coconut_matched_fields  #1238 (line in Coconut source)
                if _coconut_match_temp_157 is not None:  #1238 (line in Coconut source)
                    _coconut_match_temp_158 = _coconut_match_temp_157[0]  #1238 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_158, Of):  #1238 (line in Coconut source)
                        _coconut_match_temp_159 = _coconut_match_fields(_coconut_match_temp_158, Of, 'Of', 2)  # type: _coconut_matched_fields  #1238 (line in Coconut source)
                        if _coconut_match_temp_159 is not None:  #1238 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_159[0]  #1238 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_159[1]  #1238 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #1238 (line in Coconut source)
            if _coconut_case_match_check_4:  #1238 (line in Coconut source)
                x = _coconut_match_set_name_x  #1238 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1238 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #1238 (line in Coconut source)
                try:  #1239 (line in Coconut source)
                    _coconut_tre_check_0 = _folding is _coconut_recursive_func_1  #1239 (line in Coconut source)
                except _coconut.NameError:  #1239 (line in Coconut source)
                    _coconut_tre_check_0 = False  #1239 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #1239 (line in Coconut source)
                    (step, done, acc, stream,) = (step, done, step(acc, x), rest,)  #1239 (line in Coconut source)
                    continue  #1239 (line in Coconut source)
                else:  #1239 (line in Coconut source)
                    return _coconut_tail_call_of(_folding)(step, done, step(acc, x), rest)  #1239 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #1240 (line in Coconut source)
            if TYPE_CHECKING:  #1240 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1240 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #1240 (line in Coconut source)
                m = _coconut_sentinel  #1240 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Effect):  #1240 (line in Coconut source)
                _coconut_match_temp_160 = _coconut_match_fields(_coconut_case_match_to_4, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1240 (line in Coconut source)
                if _coconut_match_temp_160 is not None:  #1240 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_160[0]  #1240 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #1240 (line in Coconut source)
            if _coconut_case_match_check_4:  #1240 (line in Coconut source)
                m = _coconut_match_set_name_m  #1240 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #1240 (line in Coconut source)
                return _coconut_tail_call_of(onwards)(m, _coconut_partial(_folding, step, done, acc))  #1241 (line in Coconut source)


        if _coconut_case_match_check_4 is False:  #1235 (line in Coconut source)
            if TYPE_CHECKING:  #1235 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1235 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1235 (line in Coconut source)
                    _coconut.match_already_handled()  #1235 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1235 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #1235 (line in Coconut source)
                    _coconut_exhaustiveness_field_7 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_4))[0]  #1235 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_7, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1235 (line in Coconut source)
                        _coconut.match_already_handled()  #1235 (line in Coconut source)
                    else:  #1235 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_7)  #1235 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_7)  #1235 (line in Coconut source)
                else:  #1235 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #1235 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #1235 (line in Coconut source)
        return None  #1229 (line in Coconut source)
_coconut_recursive_func_1 = _folding  #1229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folding)  #1229 (line in Coconut source)


@_coconut_tco  #1244 (line in Coconut source)
def fold(  #1244 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1245 (line in Coconut source)
    begin: T.Any,  #1246 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #1247 (line in Coconut source)
    stream: T.Any  #1248 (line in Coconut source)
    ) -> T.Any:  #1249 (line in Coconut source)
    """
    fold :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Stream (Of a) m r -> m (Of b r)
    """  #1252 (line in Coconut source)
    return _coconut_tail_call_of(_folding)(step, lambda acc, r: Of(done(acc), r), begin, stream)  #1253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #1244 (line in Coconut source)


@_coconut_tco  #1256 (line in Coconut source)
def fold_(  #1256 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1257 (line in Coconut source)
    begin: T.Any,  #1258 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #1259 (line in Coconut source)
    stream: T.Any  #1260 (line in Coconut source)
    ) -> T.Any:  #1261 (line in Coconut source)
    """
    fold_ :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Stream (Of a) m r -> m b
    """  #1264 (line in Coconut source)
    return _coconut_tail_call_of(_folding)(step, lambda acc, _: done(acc), begin, stream)  #1265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold_)  #1256 (line in Coconut source)


@_coconut_tco  #1268 (line in Coconut source)
def _foldingM(  #1268 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1269 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1270 (line in Coconut source)
    stream: T.Any,  #1271 (line in Coconut source)
    acc: T.Any  #1272 (line in Coconut source)
    ) -> T.Any:  #1273 (line in Coconut source)
    _coconut_case_match_to_5 = expose(stream)  #1274 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1275 (line in Coconut source)
    if TYPE_CHECKING:  #1275 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1275 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #1275 (line in Coconut source)
        r = _coconut_sentinel  #1275 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Return):  #1275 (line in Coconut source)
        _coconut_match_temp_161 = _coconut_match_fields(_coconut_case_match_to_5, Return, 'Return', 1)  # type: _coconut_matched_fields  #1275 (line in Coconut source)
        if _coconut_match_temp_161 is not None:  #1275 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_161[0]  #1275 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1275 (line in Coconut source)
    if _coconut_case_match_check_5:  #1275 (line in Coconut source)
        r = _coconut_match_set_name_r  #1275 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1275 (line in Coconut source)
        return _coconut_tail_call_of(done)(acc, r)  #1276 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1277 (line in Coconut source)
        if TYPE_CHECKING:  #1277 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1277 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1277 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #1277 (line in Coconut source)
            x = _coconut_sentinel  #1277 (line in Coconut source)
            rest = _coconut_sentinel  #1277 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Step):  #1277 (line in Coconut source)
            _coconut_match_temp_162 = _coconut_match_fields(_coconut_case_match_to_5, Step, 'Step', 1)  # type: _coconut_matched_fields  #1277 (line in Coconut source)
            if _coconut_match_temp_162 is not None:  #1277 (line in Coconut source)
                _coconut_match_temp_163 = _coconut_match_temp_162[0]  #1277 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_163, Of):  #1277 (line in Coconut source)
                    _coconut_match_temp_164 = _coconut_match_fields(_coconut_match_temp_163, Of, 'Of', 2)  # type: _coconut_matched_fields  #1277 (line in Coconut source)
                    if _coconut_match_temp_164 is not None:  #1277 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_164[0]  #1277 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_164[1]  #1277 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #1277 (line in Coconut source)
        if _coconut_case_match_check_5:  #1277 (line in Coconut source)
            x = _coconut_match_set_name_x  #1277 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #1277 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1277 (line in Coconut source)
            return _coconut_tail_call_of((bind))(step(acc, x), _coconut_partial(_foldingM, step, done, rest))  #1278 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1279 (line in Coconut source)
        if TYPE_CHECKING:  #1279 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1279 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #1279 (line in Coconut source)
            m = _coconut_sentinel  #1279 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Effect):  #1279 (line in Coconut source)
            _coconut_match_temp_165 = _coconut_match_fields(_coconut_case_match_to_5, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1279 (line in Coconut source)
            if _coconut_match_temp_165 is not None:  #1279 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_165[0]  #1279 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1279 (line in Coconut source)
        if _coconut_case_match_check_5:  #1279 (line in Coconut source)
            m = _coconut_match_set_name_m  #1279 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1279 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, _coconut_complex_partial(_foldingM, {0: step, 1: done, 3: acc}, 4, ()))  #1280 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #1274 (line in Coconut source)
        if TYPE_CHECKING:  #1274 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1274 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1274 (line in Coconut source)
                _coconut.match_already_handled()  #1274 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1274 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1274 (line in Coconut source)
                _coconut_exhaustiveness_field_8 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_5))[0]  #1274 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_8, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1274 (line in Coconut source)
                    _coconut.match_already_handled()  #1274 (line in Coconut source)
                else:  #1274 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_8)  #1274 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_8)  #1274 (line in Coconut source)
            else:  #1274 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1274 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1274 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldingM)  #1268 (line in Coconut source)


@_coconut_tco  #1283 (line in Coconut source)
def foldM(  #1283 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1284 (line in Coconut source)
    begin: T.Any,  #1285 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #1286 (line in Coconut source)
    stream: T.Any  #1287 (line in Coconut source)
    ) -> T.Any:  #1288 (line in Coconut source)
    """
    foldM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Stream (Of a) m r -> m (Of b r)
    """  #1291 (line in Coconut source)
    return _coconut_tail_call_of((bind))(begin, _coconut_lambda_partial(_foldingM, step, lambda acc, r: fmap(_coconut_complex_partial(Of, {1: r}, 2, ()), done(acc)), stream))  #1292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #1283 (line in Coconut source)


@_coconut_tco  #1295 (line in Coconut source)
def foldM_(  #1295 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1296 (line in Coconut source)
    begin: T.Any,  #1297 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #1298 (line in Coconut source)
    stream: T.Any  #1299 (line in Coconut source)
    ) -> T.Any:  #1300 (line in Coconut source)
    """
    foldM_ :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Stream (Of a) m r -> m b
    """  #1303 (line in Coconut source)
    return _coconut_tail_call_of((bind))(begin, _coconut_lambda_partial(_foldingM, step, lambda acc, _: done(acc), stream))  #1304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM_)  #1295 (line in Coconut source)


@_coconut_tco  #1307 (line in Coconut source)
def foldrM(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], stream: T.Any) -> T.Any:  #1307 (line in Coconut source)
    """
    foldrM :: Monad m => (a -> m r -> m r) -> Stream (Of a) m r -> m r
    """  #1310 (line in Coconut source)
    _coconut_case_match_to_6 = expose(stream)  #1311 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #1312 (line in Coconut source)
    if TYPE_CHECKING:  #1312 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #1312 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #1312 (line in Coconut source)
        r = _coconut_sentinel  #1312 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Return):  #1312 (line in Coconut source)
        _coconut_match_temp_166 = _coconut_match_fields(_coconut_case_match_to_6, Return, 'Return', 1)  # type: _coconut_matched_fields  #1312 (line in Coconut source)
        if _coconut_match_temp_166 is not None:  #1312 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_166[0]  #1312 (line in Coconut source)
            _coconut_case_match_check_6 = True  #1312 (line in Coconut source)
    if _coconut_case_match_check_6:  #1312 (line in Coconut source)
        r = _coconut_match_set_name_r  #1312 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #1312 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #1313 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1314 (line in Coconut source)
        if TYPE_CHECKING:  #1314 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1314 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1314 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #1314 (line in Coconut source)
            x = _coconut_sentinel  #1314 (line in Coconut source)
            rest = _coconut_sentinel  #1314 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Step):  #1314 (line in Coconut source)
            _coconut_match_temp_167 = _coconut_match_fields(_coconut_case_match_to_6, Step, 'Step', 1)  # type: _coconut_matched_fields  #1314 (line in Coconut source)
            if _coconut_match_temp_167 is not None:  #1314 (line in Coconut source)
                _coconut_match_temp_168 = _coconut_match_temp_167[0]  #1314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_168, Of):  #1314 (line in Coconut source)
                    _coconut_match_temp_169 = _coconut_match_fields(_coconut_match_temp_168, Of, 'Of', 2)  # type: _coconut_matched_fields  #1314 (line in Coconut source)
                    if _coconut_match_temp_169 is not None:  #1314 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_169[0]  #1314 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_169[1]  #1314 (line in Coconut source)
                        _coconut_case_match_check_6 = True  #1314 (line in Coconut source)
        if _coconut_case_match_check_6:  #1314 (line in Coconut source)
            x = _coconut_match_set_name_x  #1314 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #1314 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1314 (line in Coconut source)
            return _coconut_tail_call_of(step)(x, foldrM(step, rest))  #1315 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1316 (line in Coconut source)
        if TYPE_CHECKING:  #1316 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1316 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #1316 (line in Coconut source)
            m = _coconut_sentinel  #1316 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Effect):  #1316 (line in Coconut source)
            _coconut_match_temp_170 = _coconut_match_fields(_coconut_case_match_to_6, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1316 (line in Coconut source)
            if _coconut_match_temp_170 is not None:  #1316 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_170[0]  #1316 (line in Coconut source)
                _coconut_case_match_check_6 = True  #1316 (line in Coconut source)
        if _coconut_case_match_check_6:  #1316 (line in Coconut source)
            m = _coconut_match_set_name_m  #1316 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1316 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, _coconut_partial(foldrM, step))  #1317 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #1311 (line in Coconut source)
        if TYPE_CHECKING:  #1311 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1311 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1311 (line in Coconut source)
                _coconut.match_already_handled()  #1311 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1311 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1311 (line in Coconut source)
                _coconut_exhaustiveness_field_9 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_6))[0]  #1311 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_9, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1311 (line in Coconut source)
                    _coconut.match_already_handled()  #1311 (line in Coconut source)
                else:  #1311 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_9)  #1311 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_9)  #1311 (line in Coconut source)
            else:  #1311 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #1311 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1311 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrM)  #1307 (line in Coconut source)


@_coconut_tco  #1320 (line in Coconut source)
def foldrT(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], stream: T.Any) -> T.Any:  #1320 (line in Coconut source)
    """
    foldrT :: (Monad m, MonadTrans t, Monad (t m)) => (a -> t m r -> t m r) -> Stream (Of a) m r -> t m r
    -- a stream as something else that yields, such as a Producer, for
    --  (x, rest) => yield_(x) >>> rest
    """  #1325 (line in Coconut source)
    _coconut_case_match_to_7 = expose(stream)  #1326 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #1327 (line in Coconut source)
    if TYPE_CHECKING:  #1327 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1327 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #1327 (line in Coconut source)
        r = _coconut_sentinel  #1327 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Return):  #1327 (line in Coconut source)
        _coconut_match_temp_171 = _coconut_match_fields(_coconut_case_match_to_7, Return, 'Return', 1)  # type: _coconut_matched_fields  #1327 (line in Coconut source)
        if _coconut_match_temp_171 is not None:  #1327 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_171[0]  #1327 (line in Coconut source)
            _coconut_case_match_check_7 = True  #1327 (line in Coconut source)
    if _coconut_case_match_check_7:  #1327 (line in Coconut source)
        r = _coconut_match_set_name_r  #1327 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #1327 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #1328 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #1329 (line in Coconut source)
        if TYPE_CHECKING:  #1329 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1329 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1329 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #1329 (line in Coconut source)
            x = _coconut_sentinel  #1329 (line in Coconut source)
            rest = _coconut_sentinel  #1329 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Step):  #1329 (line in Coconut source)
            _coconut_match_temp_172 = _coconut_match_fields(_coconut_case_match_to_7, Step, 'Step', 1)  # type: _coconut_matched_fields  #1329 (line in Coconut source)
            if _coconut_match_temp_172 is not None:  #1329 (line in Coconut source)
                _coconut_match_temp_173 = _coconut_match_temp_172[0]  #1329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_173, Of):  #1329 (line in Coconut source)
                    _coconut_match_temp_174 = _coconut_match_fields(_coconut_match_temp_173, Of, 'Of', 2)  # type: _coconut_matched_fields  #1329 (line in Coconut source)
                    if _coconut_match_temp_174 is not None:  #1329 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_174[0]  #1329 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_174[1]  #1329 (line in Coconut source)
                        _coconut_case_match_check_7 = True  #1329 (line in Coconut source)
        if _coconut_case_match_check_7:  #1329 (line in Coconut source)
            x = _coconut_match_set_name_x  #1329 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #1329 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1329 (line in Coconut source)
            return _coconut_tail_call_of(step)(x, foldrT(step, rest))  #1330 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #1331 (line in Coconut source)
        if TYPE_CHECKING:  #1331 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1331 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #1331 (line in Coconut source)
            m = _coconut_sentinel  #1331 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Effect):  #1331 (line in Coconut source)
            _coconut_match_temp_175 = _coconut_match_fields(_coconut_case_match_to_7, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1331 (line in Coconut source)
            if _coconut_match_temp_175 is not None:  #1331 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_175[0]  #1331 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1331 (line in Coconut source)
        if _coconut_case_match_check_7:  #1331 (line in Coconut source)
            m = _coconut_match_set_name_m  #1331 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1331 (line in Coconut source)
            return _coconut_tail_call_of((bind))(lift(m), _coconut_partial(foldrT, step))  #1332 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #1326 (line in Coconut source)
        if TYPE_CHECKING:  #1326 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1326 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1326 (line in Coconut source)
                _coconut.match_already_handled()  #1326 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1326 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #1326 (line in Coconut source)
                _coconut_exhaustiveness_field_10 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_7))[0]  #1326 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_10, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1326 (line in Coconut source)
                    _coconut.match_already_handled()  #1326 (line in Coconut source)
                else:  #1326 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_10)  #1326 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_10)  #1326 (line in Coconut source)
            else:  #1326 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #1326 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #1326 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrT)  #1320 (line in Coconut source)


@_coconut_tco  #1335 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #1335 (line in Coconut source)
    """
    foldMap :: (Monad m, Monoid w) => (a -> w) -> Stream (Of a) m r -> m (Of w r)
    """  #1338 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda acc, x: mappend(acc, func(x)), mempty, ident, stream)  #1339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #1335 (line in Coconut source)


@_coconut_tco  #1342 (line in Coconut source)
def foldMap_(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #1342 (line in Coconut source)
    """
    foldMap_ :: (Monad m, Monoid w) => (a -> w) -> Stream (Of a) m r -> m w
    """  #1345 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(lambda acc, x: mappend(acc, func(x)), mempty, ident, stream)  #1346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap_)  #1342 (line in Coconut source)


@_coconut_tco  #1349 (line in Coconut source)
def mconcat(stream: T.Any) -> T.Any:  #1349 (line in Coconut source)
    """
    mconcat :: (Monad m, Monoid w) => Stream (Of w) m r -> m (Of w r)
    """  #1352 (line in Coconut source)
    return _coconut_tail_call_of(fold)(mappend, mempty, ident, stream)  #1353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #1349 (line in Coconut source)


@_coconut_tco  #1356 (line in Coconut source)
def mconcat_(stream: T.Any) -> T.Any:  #1356 (line in Coconut source)
    """
    mconcat_ :: (Monad m, Monoid w) => Stream (Of w) m r -> m w
    """  #1359 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(mappend, mempty, ident, stream)  #1360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat_)  #1356 (line in Coconut source)


@_coconut_tco  #1363 (line in Coconut source)
def sum(stream: T.Any) -> T.Any:  #1363 (line in Coconut source)
    """
    sum :: (Monad m, Num a) => Stream (Of a) m r -> m (Of a r)
    """  #1366 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.add), 0, ident, stream)  #1367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #1363 (line in Coconut source)


@_coconut_tco  #1370 (line in Coconut source)
def sum_(stream: T.Any) -> T.Any:  #1370 (line in Coconut source)
    """
    sum_ :: (Monad m, Num a) => Stream (Of a) m r -> m a
    """  #1373 (line in Coconut source)
    return _coconut_tail_call_of(fold_)((_coconut.operator.add), 0, ident, stream)  #1374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum_)  #1370 (line in Coconut source)


@_coconut_tco  #1377 (line in Coconut source)
def product(stream: T.Any) -> T.Any:  #1377 (line in Coconut source)
    """
    product :: (Monad m, Num a) => Stream (Of a) m r -> m (Of a r)
    """  #1380 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.mul), 1, ident, stream)  #1381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #1377 (line in Coconut source)


@_coconut_tco  #1384 (line in Coconut source)
def product_(stream: T.Any) -> T.Any:  #1384 (line in Coconut source)
    """
    product_ :: (Monad m, Num a) => Stream (Of a) m r -> m a
    """  #1387 (line in Coconut source)
    return _coconut_tail_call_of(fold_)((_coconut.operator.mul), 1, ident, stream)  #1388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product_)  #1384 (line in Coconut source)


@_coconut_tco  #1391 (line in Coconut source)
def length(stream: T.Any) -> T.Any:  #1391 (line in Coconut source)
    """
    length :: Monad m => Stream (Of a) m r -> m (Of Int r)
    """  #1394 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda n, _: n + 1, 0, ident, stream)  #1395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #1391 (line in Coconut source)


@_coconut_tco  #1398 (line in Coconut source)
def length_(stream: T.Any) -> T.Any:  #1398 (line in Coconut source)
    """
    length_ :: Monad m => Stream (Of a) m r -> m Int
    """  #1401 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(lambda n, _: n + 1, 0, ident, stream)  #1402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length_)  #1398 (line in Coconut source)


@_coconut_tco  #1405 (line in Coconut source)
def last(stream: T.Any) -> T.Any:  #1405 (line in Coconut source)
    """
    last :: Monad m => Stream (Of a) m r -> m (Of (Maybe a) r)
    """  #1408 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda _, x: Just(x), nothing, ident, stream)  #1409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #1405 (line in Coconut source)


@_coconut_tco  #1412 (line in Coconut source)
def last_(stream: T.Any) -> T.Any:  #1412 (line in Coconut source)
    """
    last_ :: Monad m => Stream (Of a) m r -> m (Maybe a)
    """  #1415 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(lambda _, x: Just(x), nothing, ident, stream)  #1416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last_)  #1412 (line in Coconut source)


@_coconut_tco  #1419 (line in Coconut source)
def maximum(stream: T.Any) -> T.Any:  #1419 (line in Coconut source)
    """
    maximum :: (Monad m, Ord a) => Stream (Of a) m r -> m (Of (Maybe a) r)
    """  #1422 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_lambda_partial(_choose, lambda x, y: y if y >= x else x), nothing, ident, stream)  #1423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #1419 (line in Coconut source)


@_coconut_tco  #1426 (line in Coconut source)
def maximum_(stream: T.Any) -> T.Any:  #1426 (line in Coconut source)
    """
    maximum_ :: (Monad m, Ord a) => Stream (Of a) m r -> m (Maybe a)
    """  #1429 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(_coconut_lambda_partial(_choose, lambda x, y: y if y >= x else x), nothing, ident, stream)  #1430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum_)  #1426 (line in Coconut source)


@_coconut_tco  #1433 (line in Coconut source)
def minimum(stream: T.Any) -> T.Any:  #1433 (line in Coconut source)
    """
    minimum :: (Monad m, Ord a) => Stream (Of a) m r -> m (Of (Maybe a) r)
    """  #1436 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_lambda_partial(_choose, lambda x, y: x if x <= y else y), nothing, ident, stream)  #1437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #1433 (line in Coconut source)


@_coconut_tco  #1440 (line in Coconut source)
def minimum_(stream: T.Any) -> T.Any:  #1440 (line in Coconut source)
    """
    minimum_ :: (Monad m, Ord a) => Stream (Of a) m r -> m (Maybe a)
    """  #1443 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(_coconut_lambda_partial(_choose, lambda x, y: x if x <= y else y), nothing, ident, stream)  #1444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum_)  #1440 (line in Coconut source)


@_coconut_tco  #1447 (line in Coconut source)
def toList(stream: T.Any) -> T.Any:  #1447 (line in Coconut source)
    """
    toList :: Monad m => Stream (Of a) m r -> m (Of [a] r)
    -- everything that a stream yields, at once
    """  #1451 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda acc, x: (x, acc), (), _in_order, stream)  #1452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #1447 (line in Coconut source)


@_coconut_tco  #1455 (line in Coconut source)
def toList_(stream: T.Any) -> T.Any:  #1455 (line in Coconut source)
    """
    toList_ :: Monad m => Stream (Of a) m r -> m [a]
    """  #1458 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(lambda acc, x: (x, acc), (), _in_order, stream)  #1459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList_)  #1455 (line in Coconut source)


if TYPE_CHECKING:  #1462 (line in Coconut source)
    @_coconut_tco  #1462 (line in Coconut source)
    def _choose(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], best: Maybe[T.Any], x: T.Any) -> Maybe[T.Any]:  #1462 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_9() -> None:  #1462 (line in Coconut source)
            if _coconut.isinstance(best, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(best, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1462 (line in Coconut source)
                pass  #1462 (line in Coconut source)
            else:  #1462 (line in Coconut source)
                _coconut.match_must_be_total(best)  #1462 (line in Coconut source)
        _coconut_case_fields_51 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1464 (line in Coconut source)
        _coconut_case_fields_52 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1465 (line in Coconut source)
        if _coconut.isinstance(best, Just):  #1464 (line in Coconut source)
            _coconut_case_best_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(best))[0]  #1464 (line in Coconut source)
            return Just(func(_coconut_case_best_0, x))  #1464 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1465 (line in Coconut source)
        if _coconut.is_instance(best, _coconut_case_instance_2):  #1465 (line in Coconut source)
            return Just(x)  #1465 (line in Coconut source)


        raise _coconut.NotImplementedError  #1462 (line in Coconut source)
else:  #1462 (line in Coconut source)
    @_coconut_tco  #1462 (line in Coconut source)
    @_coconut_match_params('2 func, best, x', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "best": 'Maybe[T.Any]', "x": 'T.Any', "return": 'Maybe[T.Any]'})  #1462 (line in Coconut source)
    def _choose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1462 (line in Coconut source)

        _coconut_match_check_20 = False  # type: _coconut.bool  #1462 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1462 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1462 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1462 (line in Coconut source)
        if not _coconut_match_check_20:  #1464 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1464 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #1464 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #1464 (line in Coconut source)
                _coconut_match_temp_176 = _coconut_match_args[1]  #1464 (line in Coconut source)
                _coconut_match_temp_177 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #1464 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_176, Just):  #1464 (line in Coconut source)
                    _coconut_match_temp_178 = _coconut_match_fields(_coconut_match_temp_176, Just, 'Just', 1)  # type: _coconut_matched_fields  #1464 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_177  #1464 (line in Coconut source)
                    if _coconut_match_temp_178 is not None:  #1464 (line in Coconut source)
                        _coconut_match_set_name_best = _coconut_match_temp_178[0]  #1464 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1464 (line in Coconut source)
                            _coconut_match_check_20 = True  #1464 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_178 is None:  #1464 (line in Coconut source)
                        _coconut_match_check_20 = None  #1464 (line in Coconut source)
                        _coconut_match_left_out_18 = (_coconut_match_temp_176, Just, 'Just', 1, ())  #1464 (line in Coconut source)
            if _coconut_match_check_20:  #1464 (line in Coconut source)
                func = _coconut_match_set_name_func  #1464 (line in Coconut source)
                best = _coconut_match_set_name_best  #1464 (line in Coconut source)
                x = _coconut_match_set_name_x  #1464 (line in Coconut source)

                return _coconut_tail_call_of(Just)(func(best, x))  #1464 (line in Coconut source)

        if not _coconut_match_check_20:  #1465 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1465 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #1465 (line in Coconut source)
                _coconut_match_temp_179 = _coconut_match_args[1]  #1465 (line in Coconut source)
                _coconut_match_temp_180 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #1465 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_179, Nothing):  #1465 (line in Coconut source)
                    _coconut_match_temp_181 = _coconut_match_fields(_coconut_match_temp_179, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1465 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_180  #1465 (line in Coconut source)
                    if _coconut_match_temp_181 is not None:  #1465 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1465 (line in Coconut source)
                            _coconut_match_check_20 = True  #1465 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_181 is None:  #1465 (line in Coconut source)
                        _coconut_match_check_20 = None  #1465 (line in Coconut source)
                        _coconut_match_left_out_18 = (_coconut_match_temp_179, Nothing, 'Nothing', 0, ())  #1465 (line in Coconut source)
            if _coconut_match_check_20:  #1465 (line in Coconut source)
                x = _coconut_match_set_name_x  #1465 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #1465 (line in Coconut source)



        if not _coconut_match_check_20:  #1462 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _choose', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_20 is None and _coconut_match_left_out_18)  #1462 (line in Coconut source)




@_coconut_tco  #1468 (line in Coconut source)
def _in_order(linked: T.Any) -> T.List[T.Any]:  #1468 (line in Coconut source)
    """The elements of (last, (..., (first, ()))) from first to last."""  #1469 (line in Coconut source)
    return _coconut_tail_call_of(_reversed_list)(list(_linked(linked)))  #1470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #1468 (line in Coconut source)


@_coconut_tco  #1473 (line in Coconut source)
def _linked(linked: T.Any) -> _coconut.typing.Iterable[T.Any]:  #1473 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda rest: (rest[0], rest[1]) if rest else None, linked)  #1474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_linked)  #1473 (line in Coconut source)


def _reversed_list(xs: T.List[T.Any]) -> T.List[T.Any]:  #1477 (line in Coconut source)
    return xs[::-1]  #1477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed_list)  #1477 (line in Coconut source)


@_coconut_tco  #1480 (line in Coconut source)
def _first_of(pick: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], default: T.Any, stream: T.Any) -> T.Any:  #1480 (line in Coconut source)
    """What pick finds in the first element that it finds something in, going on to the stream's result."""  #1481 (line in Coconut source)
    while True:  #1480 (line in Coconut source)
        _coconut_case_match_to_8 = expose(stream)  #1481 (line in Coconut source)
        _coconut_case_match_check_8 = False  # type: _coconut.bool  #1483 (line in Coconut source)
        if TYPE_CHECKING:  #1483 (line in Coconut source)
            _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #1483 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #1483 (line in Coconut source)
            r = _coconut_sentinel  #1483 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Return):  #1483 (line in Coconut source)
            _coconut_match_temp_182 = _coconut_match_fields(_coconut_case_match_to_8, Return, 'Return', 1)  # type: _coconut_matched_fields  #1483 (line in Coconut source)
            if _coconut_match_temp_182 is not None:  #1483 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_182[0]  #1483 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1483 (line in Coconut source)
        if _coconut_case_match_check_8:  #1483 (line in Coconut source)
            r = _coconut_match_set_name_r  #1483 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1483 (line in Coconut source)
            return _coconut_tail_call_of(pure)(Of(default, r))  #1484 (line in Coconut source)
        if _coconut_case_match_check_8 is False:  #1485 (line in Coconut source)
            if TYPE_CHECKING:  #1485 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1485 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1485 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #1485 (line in Coconut source)
                x = _coconut_sentinel  #1485 (line in Coconut source)
                rest = _coconut_sentinel  #1485 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, Step):  #1485 (line in Coconut source)
                _coconut_match_temp_183 = _coconut_match_fields(_coconut_case_match_to_8, Step, 'Step', 1)  # type: _coconut_matched_fields  #1485 (line in Coconut source)
                if _coconut_match_temp_183 is not None:  #1485 (line in Coconut source)
                    _coconut_match_temp_184 = _coconut_match_temp_183[0]  #1485 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_184, Of):  #1485 (line in Coconut source)
                        _coconut_match_temp_185 = _coconut_match_fields(_coconut_match_temp_184, Of, 'Of', 2)  # type: _coconut_matched_fields  #1485 (line in Coconut source)
                        if _coconut_match_temp_185 is not None:  #1485 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_185[0]  #1485 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_185[1]  #1485 (line in Coconut source)
                            _coconut_case_match_check_8 = True  #1485 (line in Coconut source)
            if _coconut_case_match_check_8:  #1485 (line in Coconut source)
                x = _coconut_match_set_name_x  #1485 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1485 (line in Coconut source)
            if _coconut_case_match_check_8 is True:  #1485 (line in Coconut source)
                _coconut_case_match_to_9 = pick(x)  #1486 (line in Coconut source)
                _coconut_case_match_check_9 = False  # type: _coconut.bool  #1487 (line in Coconut source)
                if TYPE_CHECKING:  #1487 (line in Coconut source)
                    _coconut_case_match_to_9_orig = _coconut_case_match_to_9  #1487 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_sentinel  #1487 (line in Coconut source)
                    found = _coconut_sentinel  #1487 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_9, Just):  #1487 (line in Coconut source)
                    _coconut_match_temp_186 = _coconut_match_fields(_coconut_case_match_to_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #1487 (line in Coconut source)
                    if _coconut_match_temp_186 is not None:  #1487 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_186[0]  #1487 (line in Coconut source)
                        _coconut_case_match_check_9 = True  #1487 (line in Coconut source)
                if _coconut_case_match_check_9:  #1487 (line in Coconut source)
                    found = _coconut_match_set_name_found  #1487 (line in Coconut source)
                if _coconut_case_match_check_9 is True:  #1487 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(_coconut_partial(Of, found), effects(rest))  #1488 (line in Coconut source)
                if _coconut_case_match_check_9 is False:  #1489 (line in Coconut source)
                    if TYPE_CHECKING:  #1489 (line in Coconut source)
                        _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #1489 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_9, Nothing):  #1489 (line in Coconut source)
                        _coconut_match_temp_187 = _coconut_match_fields(_coconut_case_match_to_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1489 (line in Coconut source)
                        if _coconut_match_temp_187 is not None:  #1489 (line in Coconut source)
                            _coconut_case_match_check_9 = True  #1489 (line in Coconut source)
                    if _coconut_case_match_check_9 is True:  #1489 (line in Coconut source)
                        try:  #1490 (line in Coconut source)
                            _coconut_tre_check_0 = _first_of is _coconut_recursive_func_2  #1490 (line in Coconut source)
                        except _coconut.NameError:  #1490 (line in Coconut source)
                            _coconut_tre_check_0 = False  #1490 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #1490 (line in Coconut source)
                            (pick, default, stream,) = (pick, default, rest,)  #1490 (line in Coconut source)
                            continue  #1490 (line in Coconut source)
                        else:  #1490 (line in Coconut source)
                            return _coconut_tail_call_of(_first_of)(pick, default, rest)  #1490 (line in Coconut source)

                if _coconut_case_match_check_9 is False:  #1486 (line in Coconut source)
                    if TYPE_CHECKING:  #1486 (line in Coconut source)
                        _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #1486 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_9, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_9, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1486 (line in Coconut source)
                            _coconut.match_already_handled()  #1486 (line in Coconut source)
                        else:  #1486 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_9)  #1486 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_9)  #1486 (line in Coconut source)

            else:  #1491 (line in Coconut source)
                if TYPE_CHECKING:  #1491 (line in Coconut source)
                    _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1491 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #1491 (line in Coconut source)
                    m = _coconut_sentinel  #1491 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_8, Effect):  #1491 (line in Coconut source)
                    _coconut_match_temp_188 = _coconut_match_fields(_coconut_case_match_to_8, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1491 (line in Coconut source)
                    if _coconut_match_temp_188 is not None:  #1491 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_188[0]  #1491 (line in Coconut source)
                        _coconut_case_match_check_8 = True  #1491 (line in Coconut source)
                if _coconut_case_match_check_8:  #1491 (line in Coconut source)
                    m = _coconut_match_set_name_m  #1491 (line in Coconut source)
                if _coconut_case_match_check_8 is True:  #1491 (line in Coconut source)
                    return _coconut_tail_call_of(onwards)(m, _coconut_partial(_first_of, pick, default))  #1492 (line in Coconut source)


                if _coconut_case_match_check_8 is False:  #1482 (line in Coconut source)
                    if TYPE_CHECKING:  #1482 (line in Coconut source)
                        _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1482 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1482 (line in Coconut source)
                            _coconut.match_already_handled()  #1482 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1482 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_8)  #1482 (line in Coconut source)
                            _coconut_exhaustiveness_field_11 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_8))[0]  #1482 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_11, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1482 (line in Coconut source)
                                _coconut.match_already_handled()  #1482 (line in Coconut source)
                            else:  #1482 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_11)  #1482 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_11)  #1482 (line in Coconut source)
                        else:  #1482 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_8)  #1482 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_8)  #1482 (line in Coconut source)
        return None  #1480 (line in Coconut source)
_coconut_recursive_func_2 = _first_of  #1480 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_of)  #1480 (line in Coconut source)


@_coconut_tco  #1495 (line in Coconut source)
def _first_of_(pick: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], default: T.Any, stream: T.Any) -> T.Any:  #1495 (line in Coconut source)
    """_first_of, stopping as soon as it's found."""  #1496 (line in Coconut source)
    while True:  #1495 (line in Coconut source)
        _coconut_case_match_to_10 = expose(stream)  #1496 (line in Coconut source)
        _coconut_case_match_check_10 = False  # type: _coconut.bool  #1498 (line in Coconut source)
        if TYPE_CHECKING:  #1498 (line in Coconut source)
            _coconut_case_match_to_10_orig = _coconut_case_match_to_10  #1498 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_10, Return):  #1498 (line in Coconut source)
            _coconut_match_temp_189 = _coconut_match_fields(_coconut_case_match_to_10, Return, 'Return', 1)  # type: _coconut_matched_fields  #1498 (line in Coconut source)
            if _coconut_match_temp_189 is not None:  #1498 (line in Coconut source)
                _coconut_case_match_check_10 = True  #1498 (line in Coconut source)
        if _coconut_case_match_check_10 is True:  #1498 (line in Coconut source)
            return _coconut_tail_call_of(pure)(default)  #1499 (line in Coconut source)
        if _coconut_case_match_check_10 is False:  #1500 (line in Coconut source)
            if TYPE_CHECKING:  #1500 (line in Coconut source)
                _coconut_case_match_to_10 = _coconut_case_match_to_10_orig  #1500 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1500 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #1500 (line in Coconut source)
                x = _coconut_sentinel  #1500 (line in Coconut source)
                rest = _coconut_sentinel  #1500 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_10, Step):  #1500 (line in Coconut source)
                _coconut_match_temp_190 = _coconut_match_fields(_coconut_case_match_to_10, Step, 'Step', 1)  # type: _coconut_matched_fields  #1500 (line in Coconut source)
                if _coconut_match_temp_190 is not None:  #1500 (line in Coconut source)
                    _coconut_match_temp_191 = _coconut_match_temp_190[0]  #1500 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_191, Of):  #1500 (line in Coconut source)
                        _coconut_match_temp_192 = _coconut_match_fields(_coconut_match_temp_191, Of, 'Of', 2)  # type: _coconut_matched_fields  #1500 (line in Coconut source)
                        if _coconut_match_temp_192 is not None:  #1500 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_192[0]  #1500 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_192[1]  #1500 (line in Coconut source)
                            _coconut_case_match_check_10 = True  #1500 (line in Coconut source)
            if _coconut_case_match_check_10:  #1500 (line in Coconut source)
                x = _coconut_match_set_name_x  #1500 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1500 (line in Coconut source)
            if _coconut_case_match_check_10 is True:  #1500 (line in Coconut source)
                _coconut_case_match_to_11 = pick(x)  #1501 (line in Coconut source)
                _coconut_case_match_check_11 = False  # type: _coconut.bool  #1502 (line in Coconut source)
                if TYPE_CHECKING:  #1502 (line in Coconut source)
                    _coconut_case_match_to_11_orig = _coconut_case_match_to_11  #1502 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_sentinel  #1502 (line in Coconut source)
                    found = _coconut_sentinel  #1502 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_11, Just):  #1502 (line in Coconut source)
                    _coconut_match_temp_193 = _coconut_match_fields(_coconut_case_match_to_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #1502 (line in Coconut source)
                    if _coconut_match_temp_193 is not None:  #1502 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_193[0]  #1502 (line in Coconut source)
                        _coconut_case_match_check_11 = True  #1502 (line in Coconut source)
                if _coconut_case_match_check_11:  #1502 (line in Coconut source)
                    found = _coconut_match_set_name_found  #1502 (line in Coconut source)
                if _coconut_case_match_check_11 is True:  #1502 (line in Coconut source)
                    return _coconut_tail_call_of(pure)(found)  #1503 (line in Coconut source)
                if _coconut_case_match_check_11 is False:  #1504 (line in Coconut source)
                    if TYPE_CHECKING:  #1504 (line in Coconut source)
                        _coconut_case_match_to_11 = _coconut_case_match_to_11_orig  #1504 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_11, Nothing):  #1504 (line in Coconut source)
                        _coconut_match_temp_194 = _coconut_match_fields(_coconut_case_match_to_11, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1504 (line in Coconut source)
                        if _coconut_match_temp_194 is not None:  #1504 (line in Coconut source)
                            _coconut_case_match_check_11 = True  #1504 (line in Coconut source)
                    if _coconut_case_match_check_11 is True:  #1504 (line in Coconut source)
                        try:  #1505 (line in Coconut source)
                            _coconut_tre_check_0 = _first_of_ is _coconut_recursive_func_3  #1505 (line in Coconut source)
                        except _coconut.NameError:  #1505 (line in Coconut source)
                            _coconut_tre_check_0 = False  #1505 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #1505 (line in Coconut source)
                            (pick, default, stream,) = (pick, default, rest,)  #1505 (line in Coconut source)
                            continue  #1505 (line in Coconut source)
                        else:  #1505 (line in Coconut source)
                            return _coconut_tail_call_of(_first_of_)(pick, default, rest)  #1505 (line in Coconut source)

                if _coconut_case_match_check_11 is False:  #1501 (line in Coconut source)
                    if TYPE_CHECKING:  #1501 (line in Coconut source)
                        _coconut_case_match_to_11 = _coconut_case_match_to_11_orig  #1501 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_11, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_11, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1501 (line in Coconut source)
                            _coconut.match_already_handled()  #1501 (line in Coconut source)
                        else:  #1501 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_11)  #1501 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_11)  #1501 (line in Coconut source)

            else:  #1506 (line in Coconut source)
                if TYPE_CHECKING:  #1506 (line in Coconut source)
                    _coconut_case_match_to_10 = _coconut_case_match_to_10_orig  #1506 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #1506 (line in Coconut source)
                    m = _coconut_sentinel  #1506 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_10, Effect):  #1506 (line in Coconut source)
                    _coconut_match_temp_195 = _coconut_match_fields(_coconut_case_match_to_10, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1506 (line in Coconut source)
                    if _coconut_match_temp_195 is not None:  #1506 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_195[0]  #1506 (line in Coconut source)
                        _coconut_case_match_check_10 = True  #1506 (line in Coconut source)
                if _coconut_case_match_check_10:  #1506 (line in Coconut source)
                    m = _coconut_match_set_name_m  #1506 (line in Coconut source)
                if _coconut_case_match_check_10 is True:  #1506 (line in Coconut source)
                    return _coconut_tail_call_of(onwards)(m, _coconut_partial(_first_of_, pick, default))  #1507 (line in Coconut source)


                if _coconut_case_match_check_10 is False:  #1497 (line in Coconut source)
                    if TYPE_CHECKING:  #1497 (line in Coconut source)
                        _coconut_case_match_to_10 = _coconut_case_match_to_10_orig  #1497 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_10, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_10, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1497 (line in Coconut source)
                            _coconut.match_already_handled()  #1497 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_case_match_to_10, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1497 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_10)  #1497 (line in Coconut source)
                            _coconut_exhaustiveness_field_12 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_10))[0]  #1497 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_12, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1497 (line in Coconut source)
                                _coconut.match_already_handled()  #1497 (line in Coconut source)
                            else:  #1497 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_12)  #1497 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_12)  #1497 (line in Coconut source)
                        else:  #1497 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_10)  #1497 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_10)  #1497 (line in Coconut source)
        return None  #1495 (line in Coconut source)
_coconut_recursive_func_3 = _first_of_  #1495 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_of_)  #1495 (line in Coconut source)


@_coconut_tco  #1510 (line in Coconut source)
def head(stream: T.Any) -> T.Any:  #1510 (line in Coconut source)
    """
    head :: Monad m => Stream (Of a) m r -> m (Of (Maybe a) r)
    """  #1513 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda x: Just(Just(x)), nothing, stream)  #1514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #1510 (line in Coconut source)


@_coconut_tco  #1517 (line in Coconut source)
def head_(stream: T.Any) -> T.Any:  #1517 (line in Coconut source)
    """
    head_ :: Monad m => Stream (Of a) m r -> m (Maybe a)
    """  #1520 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda x: Just(Just(x)), nothing, stream)  #1521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head_)  #1517 (line in Coconut source)


@_coconut_tco  #1524 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> T.Any:  #1524 (line in Coconut source)
    """
    all :: Monad m => (a -> Bool) -> Stream (Of a) m r -> m (Of Bool r)
    """  #1527 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda x: nothing if pred(x) else Just(False), True, stream)  #1528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #1524 (line in Coconut source)


@_coconut_tco  #1531 (line in Coconut source)
def all_(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> T.Any:  #1531 (line in Coconut source)
    """
    all_ :: Monad m => (a -> Bool) -> Stream (Of a) m r -> m Bool
    """  #1534 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda x: nothing if pred(x) else Just(False), True, stream)  #1535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all_)  #1531 (line in Coconut source)


@_coconut_tco  #1538 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> T.Any:  #1538 (line in Coconut source)
    """
    any :: Monad m => (a -> Bool) -> Stream (Of a) m r -> m (Of Bool r)
    """  #1541 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda x: Just(True) if pred(x) else nothing, False, stream)  #1542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #1538 (line in Coconut source)


@_coconut_tco  #1545 (line in Coconut source)
def any_(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> T.Any:  #1545 (line in Coconut source)
    """
    any_ :: Monad m => (a -> Bool) -> Stream (Of a) m r -> m Bool
    """  #1548 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda x: Just(True) if pred(x) else nothing, False, stream)  #1549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any_)  #1545 (line in Coconut source)


@_coconut_tco  #1552 (line in Coconut source)
def elem(x: T.Any, stream: T.Any) -> T.Any:  #1552 (line in Coconut source)
    """
    elem :: (Monad m, Eq a) => a -> Stream (Of a) m r -> m (Of Bool r)
    """  #1555 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda y: Just(True) if x == y else nothing, False, stream)  #1556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #1552 (line in Coconut source)


@_coconut_tco  #1559 (line in Coconut source)
def elem_(x: T.Any, stream: T.Any) -> T.Any:  #1559 (line in Coconut source)
    """
    elem_ :: (Monad m, Eq a) => a -> Stream (Of a) m r -> m Bool
    """  #1562 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda y: Just(True) if x == y else nothing, False, stream)  #1563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem_)  #1559 (line in Coconut source)


@_coconut_tco  #1566 (line in Coconut source)
def notElem(x: T.Any, stream: T.Any) -> T.Any:  #1566 (line in Coconut source)
    """
    notElem :: (Monad m, Eq a) => a -> Stream (Of a) m r -> m (Of Bool r)
    """  #1569 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda y: Just(False) if x == y else nothing, True, stream)  #1570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #1566 (line in Coconut source)


@_coconut_tco  #1573 (line in Coconut source)
def notElem_(x: T.Any, stream: T.Any) -> T.Any:  #1573 (line in Coconut source)
    """
    notElem_ :: (Monad m, Eq a) => a -> Stream (Of a) m r -> m Bool
    """  #1576 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda y: Just(False) if x == y else nothing, True, stream)  #1577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem_)  #1573 (line in Coconut source)


__all__ = [  #1580 (line in Coconut source)
    "Of",  #1581 (line in Coconut source)
    "Stream",  #1582 (line in Coconut source)
    "mapped",  #1583 (line in Coconut source)
    "mappedPost",  #1584 (line in Coconut source)
    "maps",  #1585 (line in Coconut source)
    "mapsPost",  #1586 (line in Coconut source)
    "separate",  #1587 (line in Coconut source)
    "switch",  #1588 (line in Coconut source)
    "unseparate",  #1589 (line in Coconut source)
    "fst_",  #1590 (line in Coconut source)
    "snd_",  #1591 (line in Coconut source)
    "mapOf",  #1592 (line in Coconut source)
    "lazily",  #1593 (line in Coconut source)
    "strictly",  #1594 (line in Coconut source)
    "yield_",  #1595 (line in Coconut source)
    "each",  #1596 (line in Coconut source)
    "cons",  #1597 (line in Coconut source)
    "fromHandle",  #1598 (line in Coconut source)
    "stdinLn",  #1599 (line in Coconut source)
    "iterate",  #1600 (line in Coconut source)
    "iterateM",  #1601 (line in Coconut source)
    "repeat",  #1602 (line in Coconut source)
    "repeatM",  #1603 (line in Coconut source)
    "replicate",  #1604 (line in Coconut source)
    "replicateM",  #1605 (line in Coconut source)
    "untilLeft",  #1606 (line in Coconut source)
    "untilRight",  #1607 (line in Coconut source)
    "unfoldr",  #1608 (line in Coconut source)
    "reread",  #1609 (line in Coconut source)
    "cycle",  #1610 (line in Coconut source)
    "enumFrom",  #1611 (line in Coconut source)
    "enumFromThen",  #1612 (line in Coconut source)
    "readLn",  #1613 (line in Coconut source)
    "mapM_",  #1614 (line in Coconut source)
    "effects",  #1615 (line in Coconut source)
    "erase",  #1616 (line in Coconut source)
    "drained",  #1617 (line in Coconut source)
    "toHandle",  #1618 (line in Coconut source)
    "stdoutLn",  #1619 (line in Coconut source)
    "stdoutLn_",  #1620 (line in Coconut source)
    "print",  #1621 (line in Coconut source)
    "readFile",  #1622 (line in Coconut source)
    "writeFile",  #1623 (line in Coconut source)
    "map",  #1624 (line in Coconut source)
    "mapM",  #1625 (line in Coconut source)
    "sequence",  #1626 (line in Coconut source)
    "chain",  #1627 (line in Coconut source)
    "for_",  #1628 (line in Coconut source)
    "with_",  #1629 (line in Coconut source)
    "subst",  #1630 (line in Coconut source)
    "copy",  #1631 (line in Coconut source)
    "duplicate",  #1632 (line in Coconut source)
    "store",  #1633 (line in Coconut source)
    "filter",  #1634 (line in Coconut source)
    "filterM",  #1635 (line in Coconut source)
    "mapMaybe",  #1636 (line in Coconut source)
    "mapMaybeM",  #1637 (line in Coconut source)
    "catMaybes",  #1638 (line in Coconut source)
    "concat",  #1639 (line in Coconut source)
    "delay",  #1640 (line in Coconut source)
    "intersperse",  #1641 (line in Coconut source)
    "show",  #1642 (line in Coconut source)
    "read",  #1643 (line in Coconut source)
    "wrapEffect",  #1644 (line in Coconut source)
    "scan",  #1645 (line in Coconut source)
    "scanM",  #1646 (line in Coconut source)
    "scanned",  #1647 (line in Coconut source)
    "take",  #1648 (line in Coconut source)
    "splitAt",  #1649 (line in Coconut source)
    "span",  #1650 (line in Coconut source)
    "break_",  #1651 (line in Coconut source)
    "takeWhile",  #1652 (line in Coconut source)
    "takeWhileM",  #1653 (line in Coconut source)
    "drop",  #1654 (line in Coconut source)
    "dropWhile",  #1655 (line in Coconut source)
    "next",  #1656 (line in Coconut source)
    "uncons",  #1657 (line in Coconut source)
    "groupBy",  #1658 (line in Coconut source)
    "group",  #1659 (line in Coconut source)
    "breaks",  #1660 (line in Coconut source)
    "split",  #1661 (line in Coconut source)
    "breakWhen",  #1662 (line in Coconut source)
    "nubOrdOn",  #1663 (line in Coconut source)
    "nubOrd",  #1664 (line in Coconut source)
    "nubIntOn",  #1665 (line in Coconut source)
    "nubInt",  #1666 (line in Coconut source)
    "slidingWindow",  #1667 (line in Coconut source)
    "slidingWindowMinBy",  #1668 (line in Coconut source)
    "slidingWindowMaxBy",  #1669 (line in Coconut source)
    "slidingWindowMinOn",  #1670 (line in Coconut source)
    "slidingWindowMaxOn",  #1671 (line in Coconut source)
    "slidingWindowMin",  #1672 (line in Coconut source)
    "slidingWindowMax",  #1673 (line in Coconut source)
    "distinguish",  #1674 (line in Coconut source)
    "eitherToSum",  #1675 (line in Coconut source)
    "sumToEither",  #1676 (line in Coconut source)
    "composeToSum",  #1677 (line in Coconut source)
    "sumToCompose",  #1678 (line in Coconut source)
    "partitionEithers",  #1679 (line in Coconut source)
    "partition",  #1680 (line in Coconut source)
    "unzip",  #1681 (line in Coconut source)
    "zipWith3",  #1682 (line in Coconut source)
    "zipWith",  #1683 (line in Coconut source)
    "zip",  #1684 (line in Coconut source)
    "zip3",  #1685 (line in Coconut source)
    "mergeBy",  #1686 (line in Coconut source)
    "mergeOn",  #1687 (line in Coconut source)
    "merge",  #1688 (line in Coconut source)
    "fold",  #1689 (line in Coconut source)
    "fold_",  #1690 (line in Coconut source)
    "foldM",  #1691 (line in Coconut source)
    "foldM_",  #1692 (line in Coconut source)
    "foldrM",  #1693 (line in Coconut source)
    "foldrT",  #1694 (line in Coconut source)
    "foldMap",  #1695 (line in Coconut source)
    "foldMap_",  #1696 (line in Coconut source)
    "mconcat",  #1697 (line in Coconut source)
    "mconcat_",  #1698 (line in Coconut source)
    "sum",  #1699 (line in Coconut source)
    "sum_",  #1700 (line in Coconut source)
    "product",  #1701 (line in Coconut source)
    "product_",  #1702 (line in Coconut source)
    "length",  #1703 (line in Coconut source)
    "length_",  #1704 (line in Coconut source)
    "last",  #1705 (line in Coconut source)
    "last_",  #1706 (line in Coconut source)
    "maximum",  #1707 (line in Coconut source)
    "maximum_",  #1708 (line in Coconut source)
    "minimum",  #1709 (line in Coconut source)
    "minimum_",  #1710 (line in Coconut source)
    "toList",  #1711 (line in Coconut source)
    "toList_",  #1712 (line in Coconut source)
    "head",  #1713 (line in Coconut source)
    "head_",  #1714 (line in Coconut source)
    "all",  #1715 (line in Coconut source)
    "all_",  #1716 (line in Coconut source)
    "any",  #1717 (line in Coconut source)
    "any_",  #1718 (line in Coconut source)
    "elem",  #1719 (line in Coconut source)
    "elem_",  #1720 (line in Coconut source)
    "notElem",  #1721 (line in Coconut source)
    "notElem_"]  #1722 (line in Coconut source)
