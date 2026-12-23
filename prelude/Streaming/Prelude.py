#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x28b9a802

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

import prelude.base.inttree as _inttree  #19 (line in Coconut source)
from prelude.base.classes import ByType  #20 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import lift  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import liftIO  #20 (line in Coconut source)
from prelude.base.classes import mappend  #20 (line in Coconut source)
from prelude.base.classes import mempty  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.do_notation import do  #21 (line in Coconut source)
from prelude.base.enum import enumFrom as _enumFrom  #22 (line in Coconut source)
from prelude.base.enum import enumFromThen as _enumFromThen  #22 (line in Coconut source)
from prelude.base.foldable import toList as _items  #23 (line in Coconut source)
from prelude.base.io import IO  #24 (line in Coconut source)
from prelude.base.io import print as _print  #24 (line in Coconut source)
from prelude.base.io import putStrLn  #24 (line in Coconut source)
from prelude.base.show import show as _show  #25 (line in Coconut source)
from prelude.base.types import GT  #26 (line in Coconut source)
from prelude.base.types import Either  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Left  #26 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import Nothing  #26 (line in Coconut source)
from prelude.base.types import Ordering  #26 (line in Coconut source)
from prelude.base.types import Right  #26 (line in Coconut source)
from prelude.base.types import Unit  #26 (line in Coconut source)
from prelude.base.types import compare  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #27 (line in Coconut source)
from prelude.Control.Exception import try_  #28 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #29 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #30 (line in Coconut source)
from prelude.Data.Functor.Of import Of  #31 (line in Coconut source)
from prelude.Data.Functor.Sum import InL  #32 (line in Coconut source)
from prelude.Data.Functor.Sum import InR  #32 (line in Coconut source)
from prelude.Data.Functor.Sum import Sum  #32 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import allocate  #33 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import release  #33 (line in Coconut source)
from prelude.Streaming.Internal import Delay  #34 (line in Coconut source)
from prelude.Streaming.Internal import Effect  #34 (line in Coconut source)
from prelude.Streaming.Internal import Return  #34 (line in Coconut source)
from prelude.Streaming.Internal import Step  #34 (line in Coconut source)
from prelude.Streaming.Internal import Stream  #34 (line in Coconut source)
from prelude.Streaming.Internal import _split_layers  #34 (line in Coconut source)
from prelude.Streaming.Internal import asStream  #34 (line in Coconut source)
from prelude.Streaming.Internal import cycles  #34 (line in Coconut source)
from prelude.Streaming.Internal import expose  #34 (line in Coconut source)
from prelude.Streaming.Internal import inspect  #34 (line in Coconut source)
from prelude.Streaming.Internal import mapped  #34 (line in Coconut source)
from prelude.Streaming.Internal import maps  #34 (line in Coconut source)
from prelude.Streaming.Internal import onwards  #34 (line in Coconut source)
from prelude.Streaming.Internal import repeats  #34 (line in Coconut source)
from prelude.Streaming.Internal import separate  #34 (line in Coconut source)
from prelude.Streaming.Internal import splitsAt  #34 (line in Coconut source)
from prelude.Streaming.Internal import takes  #34 (line in Coconut source)
from prelude.Streaming.Internal import through  #34 (line in Coconut source)
from prelude.Streaming.Internal import zipsWith_  #34 (line in Coconut source)
from prelude.Streaming.Internal import mappedPost  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Streaming.Internal import mapsPost  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Streaming.Internal import switch  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Streaming.Internal import unseparate  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.IO import Handle  #65 (line in Coconut source)
from prelude.System.IO import ReadMode  #65 (line in Coconut source)
from prelude.System.IO import WriteMode  #65 (line in Coconut source)
from prelude.System.IO import hClose  #65 (line in Coconut source)
from prelude.System.IO import openFile  #65 (line in Coconut source)
from prelude.System.IO import hGetLine  #65 (line in Coconut source)
from prelude.System.IO import hIsEOF  #65 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #65 (line in Coconut source)
from prelude.System.IO import stdin  #65 (line in Coconut source)
from prelude.System.IO import stdout  #65 (line in Coconut source)
from prelude.System.IO import withFile  #65 (line in Coconut source)
from prelude.Text.Read import readMaybe  #78 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    _Of = _coconut.TypeAliasType("_Of", 'Stream[Of[_coconut_typevar_A_0, T.Any], T.Any]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    _Of = _coconut_type_alias('_Of', 'Stream[Of[_coconut_typevar_A_0, T.Any], T.Any]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #80 (line in Coconut source)

if TYPE_CHECKING:  #81 (line in Coconut source)
    _Any = _coconut.TypeAliasType("_Any", 'Stream[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    _Any = _coconut_type_alias('_Any', 'Stream[T.Any, T.Any]', _coconut.globals())  #81 (line in Coconut source)



@_coconut_tco  #84 (line in Coconut source)
def _step(x: T.Any, rest: T.Any) -> _Any:  #84 (line in Coconut source)
    return _coconut_tail_call_of(Step)(Of(x, rest))  #84 (line in Coconut source)


# Pairs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #84 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #90 (line in Coconut source)

def fst_(pair: Of[_coconut_typevar_A_1, T.Any]) -> _coconut_typevar_A_1:  #90 (line in Coconut source)
    """fst' :: Of a b -> a"""  #91 (line in Coconut source)
    return pair.elem  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fst_)  #90 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #95 (line in Coconut source)

def snd_(pair: Of[T.Any, _coconut_typevar_B_0]) -> _coconut_typevar_B_0:  #95 (line in Coconut source)
    """snd' :: Of a b -> b"""  #96 (line in Coconut source)
    return pair.rest  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snd_)  #95 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def mapOf(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1], pair: Of[_coconut_typevar_A_2, _coconut_typevar_R_0]) -> Of[_coconut_typevar_B_1, _coconut_typevar_R_0]:  #100 (line in Coconut source)
    """mapOf :: (a -> b) -> Of a r -> Of b r"""  #101 (line in Coconut source)
    return _coconut_tail_call_of(Of)(func(pair.elem), pair.rest)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapOf)  #100 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _first(func: _coconut.typing.Callable[[T.Any], T.Any], pair: Of[T.Any, T.Any]) -> T.Any:  #105 (line in Coconut source)
    """
    _first :: Functor f => (a -> f a') -> Of a b -> f (Of a' b)
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(Of, {1: pair.rest}, 2, ()), func(pair.elem))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _second(func: _coconut.typing.Callable[[T.Any], T.Any], pair: Of[T.Any, T.Any]) -> T.Any:  #112 (line in Coconut source)
    """
    _second :: Functor f => (b -> f b') -> Of a b -> f (Of a b')
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(Of, pair.elem), func(pair.rest))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_second)  #112 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #119 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #119 (line in Coconut source)

def lazily(pair: Of[_coconut_typevar_A_3, _coconut_typevar_B_2]) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_B_2]):  #119 (line in Coconut source)
    """lazily :: Of a b -> (a, b)"""  #120 (line in Coconut source)
    return (pair.elem, pair.rest)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazily)  #119 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def strictly(pair: (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_3])) -> Of[_coconut_typevar_A_4, _coconut_typevar_B_3]:  #124 (line in Coconut source)
    """strictly :: (a, b) -> Of a b"""  #125 (line in Coconut source)
    return _coconut_tail_call_of(Of)(*pair)  #126 (line in Coconut source)


# Making streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strictly)  #124 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def yield_(x: _coconut_typevar_A_5) -> Stream[Of[_coconut_typevar_A_5, T.Any], Unit]:  #132 (line in Coconut source)
    """
    yield :: Monad m => a -> Stream (Of a) m ()
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(_step)(x, Return(()))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yield_)  #132 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def each(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> Stream[Of[_coconut_typevar_A_6, T.Any], Unit]:  #139 (line in Coconut source)
    """
    each :: (Monad m, Foldable f) => f a -> Stream (Of a) m ()
    -- xs can be infinite, and is only iterated over as far as it's needed
    """  #143 (line in Coconut source)
    items: T.Any = _items(xs)  #144 (line in Coconut source)
    if iter(items) is items:  #145 (line in Coconut source)
        return _coconut_tail_call_of(_each)(items)  #145 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _each(iter(items)))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(each)  #139 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _each(it: T.Iterator[T.Any]) -> _Any:  #148 (line in Coconut source)
# (what's been taken from an iterator is remembered, as long as there's a
# stream that begins there)
    return _coconut_tail_call_of(Delay)(memoize()(lambda: _pull(it)))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #148 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _pull(it: T.Iterator[T.Any]) -> _Any:  #154 (line in Coconut source)
    _coconut_case_match_to_0 = tuple(_coconut_iter_getitem(it, _coconut.slice(None, 1)))  #155 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #156 (line in Coconut source)
    if TYPE_CHECKING:  #156 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #156 (line in Coconut source)
        x = _coconut_sentinel  #156 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #156 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #156 (line in Coconut source)
        _coconut_case_match_check_0 = True  #156 (line in Coconut source)
    if _coconut_case_match_check_0:  #156 (line in Coconut source)
        x = _coconut_match_set_name_x  #156 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #156 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (x,):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
        return _coconut_tail_call_of(_step)(x, _each(it))  #157 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #158 (line in Coconut source)
        return _coconut_tail_call_of(Return)(())  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull)  #154 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #162 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def cons(x: _coconut_typevar_A_7, stream: T.Any) -> _Of[_coconut_typevar_A_7]:  #162 (line in Coconut source)
    """
    cons :: Monad m => a -> Stream (Of a) m r -> Stream (Of a) m r
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(_step)(x, stream)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def fromHandle(handle: Handle) -> Stream[Of[str, T.Any], Unit]:  #169 (line in Coconut source)
    """
    fromHandle :: MonadIO m => Handle -> Stream (Of String) m ()
    -- the lines of a handle, without their newlines
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(untilLeft)(liftIO(_next_line(handle)))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromHandle)  #169 (line in Coconut source)


@do  #177 (line in Coconut source)
async def _next_line(handle: Handle) -> IO[Either[Unit, str]]:  #178 (line in Coconut source)
    if await hIsEOF(handle):  #179 (line in Coconut source)
        return pure(Left(()))  #180 (line in Coconut source)
    return (fmap)(Right, hGetLine(handle))  #181 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_line)  #177 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def iterate(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_A_8], x: _coconut_typevar_A_8) -> _Of[_coconut_typevar_A_8]:  #184 (line in Coconut source)
    """
    iterate :: Monad m => (a -> a) -> a -> Stream (Of a) m r
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(_step)(x, Delay(lambda: iterate(func, func(x))))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterate)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def iterateM(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> _Any:  #191 (line in Coconut source)
    """
    iterateM :: Monad m => (a -> m a) -> m a -> Stream (Of a) m r
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(Effect)(fmap(lambda x: _step(x, Delay(lambda: iterateM(func, func(x)))), m))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateM)  #191 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def repeat(x: _coconut_typevar_A_9) -> _Of[_coconut_typevar_A_9]:  #198 (line in Coconut source)
    """
    repeat :: Monad m => a -> Stream (Of a) m r
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(repeats)(Of(x, ()))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #198 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def repeatM(m: T.Any) -> _Any:  #205 (line in Coconut source)
    """
    repeatM :: Monad m => m a -> Stream (Of a) m r
    -- runs an action again and again, yielding its results
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(Effect)(fmap(lambda x: _step(x, Delay(lambda: repeatM(m))), m))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatM)  #205 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def replicate(n: int, x: _coconut_typevar_A_10) -> Stream[Of[_coconut_typevar_A_10, T.Any], Unit]:  #213 (line in Coconut source)
    """
    replicate :: Monad m => Int -> a -> Stream (Of a) m ()
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(takes)(n, repeat(x))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def replicateM(n: int, m: T.Any) -> _Any:  #220 (line in Coconut source)
    """
    replicateM :: Monad m => Int -> m a -> Stream (Of a) m ()
    """  #223 (line in Coconut source)
    if n > 0:  #224 (line in Coconut source)
        return _coconut_tail_call_of(takes)(n, repeatM(m))  #224 (line in Coconut source)
    return _coconut_tail_call_of(Return)(())  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #220 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def untilLeft(m: T.Any) -> _Any:  #227 (line in Coconut source)
    """
    untilLeft :: Monad m => m (Either r a) -> Stream (Of a) m r
    -- yields what an action gives in a Right, until it gives a Left
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(unfoldr)(lambda _: fmap(_coconut_lambda_partial(fmap, lambda x: (x, ())), m), ())  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilLeft)  #227 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def untilRight(m: T.Any) -> _Any:  #235 (line in Coconut source)
    """
    untilRight :: Monad m => m (Either a r) -> Stream (Of a) m r
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(untilLeft)(fmap(_flipped, m))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilRight)  #235 (line in Coconut source)


if TYPE_CHECKING:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    def _flipped(result: Either[T.Any, T.Any]) -> Either[T.Any, T.Any]:  #242 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #242 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(result: Either[T.Any, T.Any]) -> None:  #242 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #242 (line in Coconut source)
            pass  #242 (line in Coconut source)
        else:  #242 (line in Coconut source)
            _coconut.match_must_be_total(result)  #242 (line in Coconut source)

else:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[T.Any, T.Any]', "return": 'Either[T.Any, T.Any]'})  #243 (line in Coconut source)
    def _flipped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #242 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #242 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
        if not _coconut_match_check_0:  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #244 (line in Coconut source)
                x = _coconut_sentinel  #244 (line in Coconut source)
            if _coconut_match_args_len == 1:  #244 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left):  #244 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #244 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_0 = True  #244 (line in Coconut source)
            if _coconut_match_check_0:  #244 (line in Coconut source)
                x = _coconut_match_set_name_x  #244 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #244 (line in Coconut source)

        if not _coconut_match_check_0:  #245 (line in Coconut source)
            if TYPE_CHECKING:  #245 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #245 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #245 (line in Coconut source)
                x = _coconut_sentinel  #245 (line in Coconut source)
            if _coconut_match_args_len == 1:  #245 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right):  #245 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #245 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_0 = True  #245 (line in Coconut source)
            if _coconut_match_check_0:  #245 (line in Coconut source)
                x = _coconut_match_set_name_x  #245 (line in Coconut source)

                return _coconut_tail_call_of(Left)(x)  #245 (line in Coconut source)



        if _coconut_match_check_0 is False:  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flipped:', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)




@_coconut_tco  #248 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> _Any:  #248 (line in Coconut source)
    """
    unfoldr :: Monad m => (s -> m (Either r (a, s))) -> s -> Stream (Of a) m r
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: Effect(fmap(_coconut_partial(_unfolded, func), func(seed))))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #248 (line in Coconut source)


if TYPE_CHECKING:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    def _unfolded(func: _coconut.typing.Callable[[T.Any], T.Any], result: Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]) -> _Any:  #255 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #255 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(func: _coconut.typing.Callable[[T.Any], T.Any], result: Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]) -> None:  #255 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #255 (line in Coconut source)
            pass  #255 (line in Coconut source)
        elif _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #255 (line in Coconut source)
            _coconut.match_unhandled(result)  #255 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = _coconut.fields_of(Right)(result)[0]  #255 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #255 (line in Coconut source)
                pass  #255 (line in Coconut source)
            else:  #255 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #255 (line in Coconut source)
        else:  #255 (line in Coconut source)
            _coconut.match_must_be_total(result)  #255 (line in Coconut source)

else:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    @_coconut_match_params('2 func, result', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]', "return": '_Any'})  #256 (line in Coconut source)
    def _unfolded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #255 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

        if TYPE_CHECKING:  #255 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #255 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
        if not _coconut_match_check_1:  #257 (line in Coconut source)
            if TYPE_CHECKING:  #257 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #257 (line in Coconut source)
                r = _coconut_sentinel  #257 (line in Coconut source)
            if _coconut_match_args_len == 2:  #257 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Left):  #257 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #257 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_5[0]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_1 = True  #257 (line in Coconut source)
            if _coconut_match_check_1:  #257 (line in Coconut source)
                r = _coconut_match_set_name_r  #257 (line in Coconut source)

                return _coconut_tail_call_of(Return)(r)  #257 (line in Coconut source)

        if not _coconut_match_check_1:  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #258 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #258 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #258 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_sentinel  #258 (line in Coconut source)
                func = _coconut_sentinel  #258 (line in Coconut source)
                x = _coconut_sentinel  #258 (line in Coconut source)
                seed = _coconut_sentinel  #258 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #258 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #258 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Right):  #258 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #258 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #258 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #258 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #258 (line in Coconut source)
                            _coconut_match_set_name_seed = _coconut_match_temp_8[1]  #258 (line in Coconut source)
                            if not _coconut_match_kwargs:  #258 (line in Coconut source)
                                _coconut_match_check_1 = True  #258 (line in Coconut source)
            if _coconut_match_check_1:  #258 (line in Coconut source)
                func = _coconut_match_set_name_func  #258 (line in Coconut source)
                x = _coconut_match_set_name_x  #258 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #258 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #258 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _unfolded:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #258 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, unfoldr(func, seed))  #258 (line in Coconut source)



        if _coconut_match_check_1 is False:  #255 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unfolded:', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)




@_coconut_tco  #261 (line in Coconut source)
def reread(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> _Any:  #261 (line in Coconut source)
    """
    reread :: Monad m => (s -> m (Maybe a)) -> s -> Stream (Of a) m ()
    -- yields what func(x) gives, such as by reading from x, until it's Nothing
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(unfoldr)(lambda _: fmap(_reread, func(x)), ())  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reread)  #261 (line in Coconut source)


if TYPE_CHECKING:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    def _reread(found: Maybe[T.Any]) -> Either[T.Any, T.Any]:  #269 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #269 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(found: Maybe[T.Any]) -> None:  #269 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #269 (line in Coconut source)
            pass  #269 (line in Coconut source)
        else:  #269 (line in Coconut source)
            _coconut.match_must_be_total(found)  #269 (line in Coconut source)

else:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Maybe[T.Any]', "return": 'Either[T.Any, T.Any]'})  #270 (line in Coconut source)
    def _reread(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #269 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #269 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #269 (line in Coconut source)

        if TYPE_CHECKING:  #269 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #269 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #269 (line in Coconut source)
        if not _coconut_match_check_2:  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #271 (line in Coconut source)
                x = _coconut_sentinel  #271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just):  #271 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_2 = True  #271 (line in Coconut source)
            if _coconut_match_check_2:  #271 (line in Coconut source)
                x = _coconut_match_set_name_x  #271 (line in Coconut source)

                return _coconut_tail_call_of(Right)((x, ()))  #271 (line in Coconut source)

        if not _coconut_match_check_2:  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #272 (line in Coconut source)
            if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Nothing):  #272 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_2 = True  #272 (line in Coconut source)
            if _coconut_match_check_2:  #272 (line in Coconut source)

                return _coconut_tail_call_of(Left)(())  #272 (line in Coconut source)


#: cycle :: (Monad m, Functor f) => Stream f m r -> Stream f m s

        if _coconut_match_check_2 is False:  #269 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reread:', _coconut_match_args, _coconut_match_kwargs)  #269 (line in Coconut source)




cycle = cycles  #276 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def enumFrom(x: _coconut_typevar_A_11) -> _Of[_coconut_typevar_A_11]:  #279 (line in Coconut source)
    """
    enumFrom :: (Monad m, Enum n) => n -> Stream (Of n) m r
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(each)(_enumFrom(x))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFrom)  #279 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #286 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def enumFromThen(x: _coconut_typevar_A_12, y: _coconut_typevar_A_12) -> _Of[_coconut_typevar_A_12]:  #286 (line in Coconut source)
    """
    enumFromThen :: (Monad m, Enum a) => a -> a -> Stream (Of a) m r
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(each)(_enumFromThen(x, y))  #290 (line in Coconut source)


#: stdinLn :: MonadIO m => Stream (Of String) m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromThen)  #286 (line in Coconut source)


stdinLn: Stream[Of[str, T.Any], Unit] = fromHandle(stdin)  #294 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #294 (line in Coconut source)


#: readLn :: (MonadIO m, Read a) => Stream (Of a) m ()
#: -- the values on each line of stdin, skipping any that can't be read
readLn: _Any = Delay(lambda: read(stdinLn))  #299 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #299 (line in Coconut source)


# Running streams:


@_coconut_tco  #305 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #305 (line in Coconut source)
    """
    mapM_ :: Monad m => (a -> m x) -> Stream (Of a) m r -> m r
    -- runs an action on each element
    """  #309 (line in Coconut source)
    _coconut_case_match_to_1 = expose(stream)  #310 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #311 (line in Coconut source)
    if TYPE_CHECKING:  #311 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #311 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #311 (line in Coconut source)
        r = _coconut_sentinel  #311 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Return):  #311 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, Return, 'Return', 1)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #311 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_13[0]  #311 (line in Coconut source)
            _coconut_case_match_check_1 = True  #311 (line in Coconut source)
    if _coconut_case_match_check_1:  #311 (line in Coconut source)
        r = _coconut_match_set_name_r  #311 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #311 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #312 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #313 (line in Coconut source)
        if TYPE_CHECKING:  #313 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #313 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #313 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #313 (line in Coconut source)
            x = _coconut_sentinel  #313 (line in Coconut source)
            rest = _coconut_sentinel  #313 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Step):  #313 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Step, 'Step', 1)  # type: _coconut_matched_fields  #313 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #313 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_temp_14[0]  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Of):  #313 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Of, 'Of', 2)  # type: _coconut_matched_fields  #313 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #313 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #313 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #313 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #313 (line in Coconut source)
        if _coconut_case_match_check_1:  #313 (line in Coconut source)
            x = _coconut_match_set_name_x  #313 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #313 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #313 (line in Coconut source)
            return _coconut_tail_call_of((bind))(func(x), (lambda _: mapM_(func, rest)))  #314 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #315 (line in Coconut source)
        if TYPE_CHECKING:  #315 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #315 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #315 (line in Coconut source)
            m = _coconut_sentinel  #315 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Effect):  #315 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_1, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #315 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_17[0]  #315 (line in Coconut source)
                _coconut_case_match_check_1 = True  #315 (line in Coconut source)
        if _coconut_case_match_check_1:  #315 (line in Coconut source)
            m = _coconut_match_set_name_m  #315 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #315 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, _coconut_partial(mapM_, func))  #316 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #310 (line in Coconut source)
        if TYPE_CHECKING:  #310 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #310 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #310 (line in Coconut source)
                _coconut.match_already_handled()  #310 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #310 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #310 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.fields_of(Step)(_coconut_case_match_to_1)[0]  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #310 (line in Coconut source)
                    _coconut.match_already_handled()  #310 (line in Coconut source)
                else:  #310 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #310 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #310 (line in Coconut source)
            else:  #310 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #310 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #310 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #305 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def effects(stream: T.Any) -> T.Any:  #319 (line in Coconut source)
    """
    effects :: Monad m => Stream (Of a) m r -> m r
    -- runs the actions in a stream, ignoring its elements
    """  #323 (line in Coconut source)
    while True:  #319 (line in Coconut source)
        _coconut_case_match_to_2 = expose(stream)  #323 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #325 (line in Coconut source)
        if TYPE_CHECKING:  #325 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #325 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #325 (line in Coconut source)
            r = _coconut_sentinel  #325 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Return):  #325 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_2, Return, 'Return', 1)  # type: _coconut_matched_fields  #325 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #325 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_18[0]  #325 (line in Coconut source)
                _coconut_case_match_check_2 = True  #325 (line in Coconut source)
        if _coconut_case_match_check_2:  #325 (line in Coconut source)
            r = _coconut_match_set_name_r  #325 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #325 (line in Coconut source)
            return _coconut_tail_call_of(pure)(r)  #326 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #327 (line in Coconut source)
            if TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #327 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #327 (line in Coconut source)
                rest = _coconut_sentinel  #327 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Step):  #327 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_2, Step, 'Step', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #327 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19[0]  #327 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Of):  #327 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Of, 'Of', 2)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #327 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_21[1]  #327 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #327 (line in Coconut source)
            if _coconut_case_match_check_2:  #327 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #327 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #327 (line in Coconut source)
                try:  #328 (line in Coconut source)
                    _coconut_tre_check_0 = effects is _coconut_recursive_func_0  #328 (line in Coconut source)
                except _coconut.NameError:  #328 (line in Coconut source)
                    _coconut_tre_check_0 = False  #328 (line in Coconut source)
                if _coconut_tre_check_0:  #328 (line in Coconut source)
                    (stream,) = (rest,)  #328 (line in Coconut source)
                    continue  #328 (line in Coconut source)
                else:  #328 (line in Coconut source)
                    return _coconut_tail_call_of(effects)(rest)  #328 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #329 (line in Coconut source)
            if TYPE_CHECKING:  #329 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #329 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #329 (line in Coconut source)
                m = _coconut_sentinel  #329 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Effect):  #329 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_2, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #329 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #329 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_22[0]  #329 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #329 (line in Coconut source)
            if _coconut_case_match_check_2:  #329 (line in Coconut source)
                m = _coconut_match_set_name_m  #329 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #329 (line in Coconut source)
                return _coconut_tail_call_of(onwards)(m, effects)  #330 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #324 (line in Coconut source)
            if TYPE_CHECKING:  #324 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #324 (line in Coconut source)
                    _coconut.match_already_handled()  #324 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #324 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #324 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = _coconut.fields_of(Step)(_coconut_case_match_to_2)[0]  #324 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #324 (line in Coconut source)
                        _coconut.match_already_handled()  #324 (line in Coconut source)
                    else:  #324 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #324 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #324 (line in Coconut source)
                else:  #324 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #324 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #324 (line in Coconut source)
        return None  #319 (line in Coconut source)
_coconut_recursive_func_0 = effects  #319 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(effects)  #319 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def erase(stream: T.Any) -> _Any:  #333 (line in Coconut source)
    """
    erase :: Monad m => Stream (Of a) m r -> Stream Identity m r
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(maps)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.rest) if TYPE_CHECKING else _coconut.operator.attrgetter("rest")), (Identity, 0, False)), stream)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(erase)  #333 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def drained(m: T.Any) -> T.Any:  #340 (line in Coconut source)
    """
    drained :: (Monad m, Monad (t m), MonadTrans t) => t m (Stream (Of a) m r) -> t m r
    -- runs the rest of a stream, after something like take:
    --  S.break_(even, xs) |> S.toList |> S.drained
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (_coconut_base_compose(effects, (lift, 0, False))))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drained)  #340 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def toHandle(handle: Handle, stream: T.Any) -> T.Any:  #349 (line in Coconut source)
    """
    toHandle :: MonadIO m => Handle -> Stream (Of String) m r -> m r
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(lambda line: liftIO(hPutStrLn(handle, line)), stream)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHandle)  #349 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def stdoutLn(stream: T.Any) -> T.Any:  #356 (line in Coconut source)
    """
    stdoutLn :: MonadIO m => Stream (Of String) m () -> m ()
    -- writes each element on a line, until there's nobody to read them
    """  #360 (line in Coconut source)
    _coconut_case_match_to_3 = expose(stream)  #361 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #362 (line in Coconut source)
    if TYPE_CHECKING:  #362 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #362 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Return):  #362 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_3, Return, 'Return', 1)  # type: _coconut_matched_fields  #362 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #362 (line in Coconut source)
            _coconut_case_match_check_3 = True  #362 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #362 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #363 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #364 (line in Coconut source)
        if TYPE_CHECKING:  #364 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #364 (line in Coconut source)
            _coconut_match_set_name_line = _coconut_sentinel  #364 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #364 (line in Coconut source)
            line = _coconut_sentinel  #364 (line in Coconut source)
            rest = _coconut_sentinel  #364 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Step):  #364 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_3, Step, 'Step', 1)  # type: _coconut_matched_fields  #364 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #364 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_temp_24[0]  #364 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Of):  #364 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Of, 'Of', 2)  # type: _coconut_matched_fields  #364 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #364 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_26[0]  #364 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_26[1]  #364 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #364 (line in Coconut source)
        if _coconut_case_match_check_3:  #364 (line in Coconut source)
            line = _coconut_match_set_name_line  #364 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #364 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #364 (line in Coconut source)
            return _coconut_tail_call_of((bind))(liftIO(try_(putStrLn(line), BrokenPipeError)),  #365 (line in Coconut source)
                (lambda wrote: stdoutLn(rest) if (isinstance)(wrote, Right) else pure(())))  #366 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #368 (line in Coconut source)
        if TYPE_CHECKING:  #368 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #368 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #368 (line in Coconut source)
            m = _coconut_sentinel  #368 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Effect):  #368 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_3, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #368 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #368 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_27[0]  #368 (line in Coconut source)
                _coconut_case_match_check_3 = True  #368 (line in Coconut source)
        if _coconut_case_match_check_3:  #368 (line in Coconut source)
            m = _coconut_match_set_name_m  #368 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #368 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, stdoutLn)  #369 (line in Coconut source)


#: stdoutLn' :: MonadIO m => Stream (Of String) m r -> m r
    if _coconut_case_match_check_3 is False:  #361 (line in Coconut source)
        if TYPE_CHECKING:  #361 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #361 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #361 (line in Coconut source)
                _coconut.match_already_handled()  #361 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #361 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #361 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.fields_of(Step)(_coconut_case_match_to_3)[0]  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #361 (line in Coconut source)
                    _coconut.match_already_handled()  #361 (line in Coconut source)
                else:  #361 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #361 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #361 (line in Coconut source)
            else:  #361 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #361 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #361 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stdoutLn)  #356 (line in Coconut source)


stdoutLn_ = _coconut_partial(toHandle, stdout)  #373 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def print(stream: T.Any) -> T.Any:  #376 (line in Coconut source)
    """
    print :: (MonadIO m, Show a) => Stream (Of a) m r -> m r
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(_coconut_base_compose(_print, (liftIO, 0, False)), stream)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(print)  #376 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def readFile(path: str, use: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> IO[T.Any]:  #383 (line in Coconut source)
    """
    readFile :: FilePath -> (Stream (Of String) IO () -> IO a) -> IO a
    -- the file is only open while use is being run
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(withFile)(path, ReadMode(), _coconut_base_compose(fromHandle, (use, 0, False)))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #383 (line in Coconut source)


if TYPE_CHECKING:  #391 (line in Coconut source)
    @_coconut_tco  #391 (line in Coconut source)
    def _write_at(path: str, stream: T.Any, example: T.Any) -> T.Any:  #391 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #391 (line in Coconut source)
else:  #391 (line in Coconut source)
    @_coconut_tco  #391 (line in Coconut source)
    @_coconut_match_params('3 path, stream, example', {"path": 'str', "stream": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #392 (line in Coconut source)
    def _write_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #391 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #391 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #391 (line in Coconut source)

        if TYPE_CHECKING:  #391 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #391 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #391 (line in Coconut source)
        if not _coconut_match_check_3:  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_sentinel  #393 (line in Coconut source)
                path = _coconut_sentinel  #393 (line in Coconut source)
                stream = _coconut_sentinel  #393 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("path" not in _coconut_match_kwargs) and ("stream" not in _coconut_match_kwargs):  #393 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #393 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_match_args[1]  #393 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2]  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, IO):  #393 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, IO, 'IO', 1)  # type: _coconut_matched_fields  #393 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_3 = True  #393 (line in Coconut source)
            if _coconut_match_check_3:  #393 (line in Coconut source)
                path = _coconut_match_set_name_path  #393 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #393 (line in Coconut source)

                return _coconut_tail_call_of(withFile)(path, WriteMode(), _coconut_complex_partial(toHandle, {1: stream}, 2, ()))  #393 (line in Coconut source)

        if not _coconut_match_check_3:  #394 (line in Coconut source)
            if TYPE_CHECKING:  #394 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #394 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #394 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_sentinel  #394 (line in Coconut source)
                path = _coconut_sentinel  #394 (line in Coconut source)
                stream = _coconut_sentinel  #394 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("path" not in _coconut_match_kwargs) and ("stream" not in _coconut_match_kwargs):  #394 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #394 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_match_args[1]  #394 (line in Coconut source)
                if not _coconut_match_kwargs:  #394 (line in Coconut source)
                    _coconut_match_check_3 = True  #394 (line in Coconut source)
            if _coconut_match_check_3:  #394 (line in Coconut source)
                path = _coconut_match_set_name_path  #394 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #394 (line in Coconut source)

                return _coconut_tail_call_of((bind))(allocate(openFile(path, WriteMode()), hClose), (lambda opened:  #395 (line in Coconut source)
                    ((bind)(toHandle(opened[1], stream), (lambda r: (bind)(release(opened[0]), const(pure(r))))))))  #396 (line in Coconut source)



        if _coconut_match_check_3 is False:  #391 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_at:', _coconut_match_args, _coconut_match_kwargs)  #391 (line in Coconut source)




@_coconut_tco  #400 (line in Coconut source)
def writeFile(path: str, stream: T.Any) -> T.Any:  #400 (line in Coconut source)
    """
    writeFile :: MonadResource m => FilePath -> Stream (Of String) m r -> m r
    -- in IO, or in any monad over a ResourceT, such as another stream:
    --  xs |> S.store$(S.writeFile$("a.txt")) |> S.writeFile$("b.txt") |> runResourceT
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("writeFile", _coconut_partial(_write_at, path, stream))  #406 (line in Coconut source)


# Changing streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #400 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def _elementwise(on_step: _coconut.typing.Callable[[T.Any, T.Any], _Any], rec: _coconut.typing.Callable[[T.Any], _Any], stream: T.Any) -> _Any:  #412 (line in Coconut source)
    """through, for elements: on_step gets one, and the rest of the stream after rec."""  #413 (line in Coconut source)
    return _coconut_tail_call_of(through)(rec, lambda layer: on_step(layer.elem, layer.rest), stream)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elementwise)  #412 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #417 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #417 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #417 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_B_4], stream: Stream[Of[_coconut_typevar_A_13, T.Any], _coconut_typevar_R_1]) -> Stream[Of[_coconut_typevar_B_4, T.Any], _coconut_typevar_R_1]:  #417 (line in Coconut source)
    """
    map :: Monad m => (a -> b) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(maps)(_coconut_partial(mapOf, func), stream)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #417 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #424 (line in Coconut source)
    """
    mapM :: Monad m => (a -> m b) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(lambda x, rest: Effect(fmap(_coconut_complex_partial(_step, {1: rest}, 2, ()), func(x))), _coconut_partial(mapM, func), stream)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #424 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def sequence(stream: T.Any) -> _Any:  #431 (line in Coconut source)
    """
    sequence :: Monad m => Stream (Of (m a)) m r -> Stream (Of a) m r
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(ident, stream)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence)  #431 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def chain(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #438 (line in Coconut source)
    """
    chain :: Monad m => (a -> m y) -> Stream (Of a) m r -> Stream (Of a) m r
    -- runs an action on each element as it goes past
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(lambda x: fmap(const(x), func(x)), stream)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chain)  #438 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def for_(stream: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _Any:  #446 (line in Coconut source)
    """
    for :: (Monad m, Functor f) => Stream (Of a) m r -> (a -> Stream f m x) -> Stream f m r
    -- replaces each element with a stream
    """  #450 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(lambda x, rest: (bind)(asStream(func(x)), const(rest)), _coconut_complex_partial(for_, {1: func}, 2, ()), stream)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_)  #446 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def with_(stream: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _Any:  #454 (line in Coconut source)
    """
    with :: (Monad m, Functor f) => Stream (Of a) m r -> (a -> f x) -> Stream f m r
    -- replaces each element with a step of another kind
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(maps)(lambda layer: fmap(const(layer.rest), func(layer.elem)), stream)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #454 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def subst(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #462 (line in Coconut source)
    """
    subst :: (Monad m, Functor f) => (a -> f x) -> Stream (Of a) m r -> Stream f m r
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(with_)(stream, func)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subst)  #462 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def copy(stream: T.Any) -> _Any:  #469 (line in Coconut source)
    """
    copy :: Monad m => Stream (Of a) m r -> Stream (Of a) (Stream (Of a) m) r
    -- a stream whose actions are in a copy of it, so that two folds can go
    --  through it at once: S.each(xs) |> S.copy |> S.sum |> S.length
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(lambda layer: Effect(_step(layer.elem, Return(Step(layer)))), stream)  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copy)  #469 (line in Coconut source)


duplicate = copy  #478 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def store(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #481 (line in Coconut source)
    """
    store :: Monad m => (Stream (Of a) (Stream (Of a) m) r -> t) -> Stream (Of a) m r -> t
    -- folds a stream, leaving it to be used again:
    --  S.each(xs) |> S.store$(S.sum) |> S.store$(S.length) |> S.toList
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(func)(copy(stream))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(store)  #481 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #490 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #490 (line in Coconut source)

@_coconut_tco  #490 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_14], bool], stream: Stream[Of[_coconut_typevar_A_14, T.Any], _coconut_typevar_R_2]) -> Stream[Of[_coconut_typevar_A_14, T.Any], _coconut_typevar_R_2]:  #490 (line in Coconut source)
    """
    filter :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m r
    """  #493 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(lambda x, rest: _step(x, rest) if pred(x) else rest, _coconut_builtin_partial(filter, pred), stream)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #490 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def filterM(pred: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #497 (line in Coconut source)
    """
    filterM :: Monad m => (a -> m Bool) -> Stream (Of a) m r -> Stream (Of a) m r
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #501 (line in Coconut source)
        lambda x, rest: Effect(fmap(lambda keep: _step(x, rest) if keep else rest, pred(x))), _coconut_partial(filterM, pred), stream)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #497 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], stream: T.Any) -> _Any:  #506 (line in Coconut source)
    """
    mapMaybe :: Monad m => (a -> Maybe b) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(lambda x, rest: _maybe_step(func(x), rest), _coconut_partial(mapMaybe, func), stream)  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #506 (line in Coconut source)


if TYPE_CHECKING:  #513 (line in Coconut source)
    @_coconut_tco  #513 (line in Coconut source)
    def _maybe_step(found: Maybe[T.Any], rest: T.Any) -> T.Any:  #513 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #513 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(found: Maybe[T.Any], rest: T.Any) -> None:  #513 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #513 (line in Coconut source)
            pass  #513 (line in Coconut source)
        else:  #513 (line in Coconut source)
            _coconut.match_must_be_total(found)  #513 (line in Coconut source)

else:  #513 (line in Coconut source)
    @_coconut_tco  #513 (line in Coconut source)
    @_coconut_match_params('1 found, rest', {"found": 'Maybe[T.Any]', "rest": 'T.Any', "return": 'T.Any'})  #514 (line in Coconut source)
    def _maybe_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #513 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #513 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #513 (line in Coconut source)

        if TYPE_CHECKING:  #513 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #513 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #513 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #513 (line in Coconut source)
        if not _coconut_match_check_4:  #515 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #515 (line in Coconut source)
            if TYPE_CHECKING:  #515 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #515 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #515 (line in Coconut source)
                x = _coconut_sentinel  #515 (line in Coconut source)
                rest = _coconut_sentinel  #515 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #515 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #515 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #515 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Just):  #515 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut_matched_fields  #515 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_31  #515 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #515 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32[0]  #515 (line in Coconut source)
                        if not _coconut_match_kwargs:  #515 (line in Coconut source)
                            _coconut_match_check_4 = True  #515 (line in Coconut source)
            if _coconut_match_check_4:  #515 (line in Coconut source)
                x = _coconut_match_set_name_x  #515 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #515 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, rest)  #515 (line in Coconut source)

        if not _coconut_match_check_4:  #516 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #516 (line in Coconut source)
            if TYPE_CHECKING:  #516 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #516 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #516 (line in Coconut source)
                rest = _coconut_sentinel  #516 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #516 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #516 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #516 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Nothing):  #516 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #516 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_34  #516 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #516 (line in Coconut source)
                        if not _coconut_match_kwargs:  #516 (line in Coconut source)
                            _coconut_match_check_4 = True  #516 (line in Coconut source)
            if _coconut_match_check_4:  #516 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #516 (line in Coconut source)

                return rest  #516 (line in Coconut source)



        if _coconut_match_check_4 is False:  #513 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maybe_step:', _coconut_match_args, _coconut_match_kwargs)  #513 (line in Coconut source)




@_coconut_tco  #519 (line in Coconut source)
def mapMaybeM(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #519 (line in Coconut source)
    """
    mapMaybeM :: Monad m => (a -> m (Maybe b)) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #522 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(lambda x, rest: Effect(fmap(_coconut_complex_partial(_maybe_step, {1: rest}, 2, ()), func(x))), _coconut_partial(mapMaybeM, func), stream)  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeM)  #519 (line in Coconut source)


@_coconut_tco  #526 (line in Coconut source)
def catMaybes(stream: T.Any) -> _Any:  #526 (line in Coconut source)
    """
    catMaybes :: Monad m => Stream (Of (Maybe a)) m r -> Stream (Of a) m r
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(ident, stream)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catMaybes)  #526 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def concat(stream: T.Any) -> _Any:  #533 (line in Coconut source)
    """
    concat :: (Monad m, Foldable f) => Stream (Of (f a)) m r -> Stream (Of a) m r
    """  #536 (line in Coconut source)
    return _coconut_tail_call_of(for_)(stream, each)  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #533 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def delay(seconds: float, stream: T.Any) -> _Any:  #540 (line in Coconut source)
    """
    delay :: MonadIO m => Double -> Stream (Of a) m r -> Stream (Of a) m r
    -- waits after each element
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #545 (line in Coconut source)
        lambda x, rest: _step(x, Effect(fmap(const(rest), liftIO(threadDelay(int(seconds * 10**6)))))),  #546 (line in Coconut source)
        _coconut_partial(delay, seconds),  #547 (line in Coconut source)
        stream)  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #540 (line in Coconut source)


@_coconut_tco  #552 (line in Coconut source)
def intersperse(x: T.Any, stream: T.Any) -> _Any:  #552 (line in Coconut source)
    """
    intersperse :: Monad m => a -> Stream (Of a) m r -> Stream (Of a) m r
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _intersperse(x, expose(stream)))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #552 (line in Coconut source)


if TYPE_CHECKING:  #559 (line in Coconut source)
    @_coconut_tco  #559 (line in Coconut source)
    def _intersperse(sep: T.Any, stream: _Any) -> _Any:  #559 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #559 (line in Coconut source)
else:  #559 (line in Coconut source)
    @_coconut_tco  #559 (line in Coconut source)
    @_coconut_match_params('2 sep, stream', {"sep": 'T.Any', "stream": '_Any', "return": '_Any'})  #560 (line in Coconut source)
    def _intersperse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #559 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #559 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #559 (line in Coconut source)

        if TYPE_CHECKING:  #559 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #559 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #559 (line in Coconut source)
        if not _coconut_match_check_5:  #561 (line in Coconut source)
            if TYPE_CHECKING:  #561 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #561 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #561 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #561 (line in Coconut source)
                sep = _coconut_sentinel  #561 (line in Coconut source)
                x = _coconut_sentinel  #561 (line in Coconut source)
                rest = _coconut_sentinel  #561 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("sep" not in _coconut_match_kwargs):  #561 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_args[0]  #561 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #561 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Step):  #561 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Step, 'Step', 1)  # type: _coconut_matched_fields  #561 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #561 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_37[0]  #561 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_38, Of):  #561 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Of, 'Of', 2)  # type: _coconut_matched_fields  #561 (line in Coconut source)
                            if _coconut_match_temp_39 is not None:  #561 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_39[0]  #561 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_39[1]  #561 (line in Coconut source)
                                if not _coconut_match_kwargs:  #561 (line in Coconut source)
                                    _coconut_match_check_5 = True  #561 (line in Coconut source)
            if _coconut_match_check_5:  #561 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #561 (line in Coconut source)
                x = _coconut_match_set_name_x  #561 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #561 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, _prefixed(sep, rest))  #561 (line in Coconut source)

        if not _coconut_match_check_5:  #562 (line in Coconut source)
            if TYPE_CHECKING:  #562 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #562 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #562 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #562 (line in Coconut source)
                sep = _coconut_sentinel  #562 (line in Coconut source)
                m = _coconut_sentinel  #562 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("sep" not in _coconut_match_kwargs):  #562 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_args[0]  #562 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #562 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Effect):  #562 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #562 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #562 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_41[0]  #562 (line in Coconut source)
                        if not _coconut_match_kwargs:  #562 (line in Coconut source)
                            _coconut_match_check_5 = True  #562 (line in Coconut source)
            if _coconut_match_check_5:  #562 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #562 (line in Coconut source)
                m = _coconut_match_set_name_m  #562 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_partial(intersperse, sep), m))  #562 (line in Coconut source)

        if not _coconut_match_check_5:  #563 (line in Coconut source)
            if TYPE_CHECKING:  #563 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #563 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #563 (line in Coconut source)
                done = _coconut_sentinel  #563 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #563 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #563 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_42  #563 (line in Coconut source)
                if not _coconut_match_kwargs:  #563 (line in Coconut source)
                    _coconut_match_check_5 = True  #563 (line in Coconut source)
            if _coconut_match_check_5:  #563 (line in Coconut source)
                done = _coconut_match_set_name_done  #563 (line in Coconut source)

                return done  #563 (line in Coconut source)



        if _coconut_match_check_5 is False:  #559 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _intersperse:', _coconut_match_args, _coconut_match_kwargs)  #559 (line in Coconut source)




@_coconut_tco  #566 (line in Coconut source)
def _prefixed(sep: T.Any, stream: T.Any) -> _Any:  #566 (line in Coconut source)
    """A stream with sep before every element."""  #567 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(lambda x, rest: _step(sep, _step(x, rest)), _coconut_partial(_prefixed, sep), stream)  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefixed)  #566 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def show(stream: T.Any) -> Stream[Of[str, T.Any], T.Any]:  #571 (line in Coconut source)
    """
    show :: (Monad m, Show a) => Stream (Of a) m r -> Stream (Of String) m r
    """  #574 (line in Coconut source)
    return _coconut_tail_call_of(map)(_show, stream)  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show)  #571 (line in Coconut source)


@_coconut_tco  #578 (line in Coconut source)
def read(stream: T.Any) -> _Any:  #578 (line in Coconut source)
    """
    read :: (Monad m, Read a) => Stream (Of String) m r -> Stream (Of a) m r
    -- skips what can't be read
    """  #582 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(readMaybe, stream)  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #578 (line in Coconut source)


@_coconut_tco  #586 (line in Coconut source)
def wrapEffect(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #586 (line in Coconut source)
    """
    wrapEffect :: (Monad m, Functor f) => m a -> (a -> m y) -> Stream f m r -> Stream f m r
    -- runs m before the actions that lead to each step, and func on its
    --  result after them
    """  #591 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: Effect((bind)(m, (lambda x: (bind)(inspect(stream), (lambda result:  #592 (line in Coconut source)
        ((bind)(func(x), (lambda _: pure(_wrapped(m, func, result)))))))))))  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapEffect)  #586 (line in Coconut source)


if TYPE_CHECKING:  #597 (line in Coconut source)
    @_coconut_tco  #597 (line in Coconut source)
    def _wrapped(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], result: Either[T.Any, T.Any]) -> _Any:  #597 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #597 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], result: Either[T.Any, T.Any]) -> None:  #597 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #597 (line in Coconut source)
            pass  #597 (line in Coconut source)
        else:  #597 (line in Coconut source)
            _coconut.match_must_be_total(result)  #597 (line in Coconut source)

else:  #597 (line in Coconut source)
    @_coconut_tco  #597 (line in Coconut source)
    @_coconut_match_params('3 m, func, result', {"m": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'Either[T.Any, T.Any]', "return": '_Any'})  #598 (line in Coconut source)
    def _wrapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #597 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #597 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #597 (line in Coconut source)

        if TYPE_CHECKING:  #597 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #597 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #597 (line in Coconut source)
        if not _coconut_match_check_6:  #599 (line in Coconut source)
            if TYPE_CHECKING:  #599 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #599 (line in Coconut source)
                r = _coconut_sentinel  #599 (line in Coconut source)
            if _coconut_match_args_len == 3:  #599 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2]  #599 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Left):  #599 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Left, 'Left', 1)  # type: _coconut_matched_fields  #599 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #599 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_44[0]  #599 (line in Coconut source)
                        if not _coconut_match_kwargs:  #599 (line in Coconut source)
                            _coconut_match_check_6 = True  #599 (line in Coconut source)
            if _coconut_match_check_6:  #599 (line in Coconut source)
                r = _coconut_match_set_name_r  #599 (line in Coconut source)

                return _coconut_tail_call_of(Return)(r)  #599 (line in Coconut source)

        if not _coconut_match_check_6:  #600 (line in Coconut source)
            if TYPE_CHECKING:  #600 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #600 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #600 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #600 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_sentinel  #600 (line in Coconut source)
                m = _coconut_sentinel  #600 (line in Coconut source)
                func = _coconut_sentinel  #600 (line in Coconut source)
                layer = _coconut_sentinel  #600 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs) and ("func" not in _coconut_match_kwargs):  #600 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #600 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #600 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2]  #600 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Right):  #600 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Right, 'Right', 1)  # type: _coconut_matched_fields  #600 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #600 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_46[0]  #600 (line in Coconut source)
                        if not _coconut_match_kwargs:  #600 (line in Coconut source)
                            _coconut_match_check_6 = True  #600 (line in Coconut source)
            if _coconut_match_check_6:  #600 (line in Coconut source)
                m = _coconut_match_set_name_m  #600 (line in Coconut source)
                func = _coconut_match_set_name_func  #600 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #600 (line in Coconut source)

                return _coconut_tail_call_of(Step)(fmap(_coconut_partial(wrapEffect, m, func), layer))  #600 (line in Coconut source)


# Scans:



        if _coconut_match_check_6 is False:  #597 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _wrapped:', _coconut_match_args, _coconut_match_kwargs)  #597 (line in Coconut source)




@_coconut_tco  #606 (line in Coconut source)
def scan(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #606 (line in Coconut source)
    """
    scan :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Stream (Of a) m r -> Stream (Of b) m r
    -- the results of a fold so far, beginning with that of nothing;
    --  Control.Foldl's purely turns a Fold into the arguments of this and fold
    """  #611 (line in Coconut source)
    return _coconut_tail_call_of(_step)(done(begin), _scanning(step, done, begin, stream))  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #606 (line in Coconut source)


@_coconut_tco  #615 (line in Coconut source)
def _scanning(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any], acc: T.Any, stream: T.Any) -> _Any:  #615 (line in Coconut source)
# (what's after an element depends on it, so that's left for _scanned)
    return _coconut_tail_call_of(Delay)(lambda: _scanned(step, done, acc, expose(stream)))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scanning)  #615 (line in Coconut source)


if TYPE_CHECKING:  #620 (line in Coconut source)
    @_coconut_tco  #620 (line in Coconut source)
    def _scanned(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any], acc: T.Any, stream: _Any) -> _Any:  #620 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #620 (line in Coconut source)
else:  #620 (line in Coconut source)
    @_coconut_tco  #620 (line in Coconut source)
    @_coconut_match_params('4 step, done, acc, stream', {"step": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "done": '_coconut.typing.Callable[[T.Any], T.Any]', "acc": 'T.Any', "stream": '_Any', "return": '_Any'})  #621 (line in Coconut source)
    def _scanned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #620 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #620 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #620 (line in Coconut source)

        if TYPE_CHECKING:  #620 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #620 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #620 (line in Coconut source)
        if not _coconut_match_check_7:  #622 (line in Coconut source)
            if TYPE_CHECKING:  #622 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #622 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #622 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #622 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #622 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #622 (line in Coconut source)
                step = _coconut_sentinel  #622 (line in Coconut source)
                done = _coconut_sentinel  #622 (line in Coconut source)
                acc = _coconut_sentinel  #622 (line in Coconut source)
                x = _coconut_sentinel  #622 (line in Coconut source)
                rest = _coconut_sentinel  #622 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("step" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs):  #622 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #622 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #622 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[2]  #622 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[3]  #622 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Step):  #622 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Step, 'Step', 1)  # type: _coconut_matched_fields  #622 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #622 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48[0]  #622 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_49, Of):  #622 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Of, 'Of', 2)  # type: _coconut_matched_fields  #622 (line in Coconut source)
                            if _coconut_match_temp_50 is not None:  #622 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_50[0]  #622 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_50[1]  #622 (line in Coconut source)
                                if not _coconut_match_kwargs:  #622 (line in Coconut source)
                                    _coconut_match_check_7 = True  #622 (line in Coconut source)
            if _coconut_match_check_7:  #622 (line in Coconut source)
                step = _coconut_match_set_name_step  #622 (line in Coconut source)
                done = _coconut_match_set_name_done  #622 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #622 (line in Coconut source)
                x = _coconut_match_set_name_x  #622 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #622 (line in Coconut source)

                after = step(acc, x)  #623 (line in Coconut source)
                return _coconut_tail_call_of(_step)(done(after), _scanning(step, done, after, rest))  #624 (line in Coconut source)

        if not _coconut_match_check_7:  #625 (line in Coconut source)
            if TYPE_CHECKING:  #625 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #625 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #625 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #625 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #625 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #625 (line in Coconut source)
                step = _coconut_sentinel  #625 (line in Coconut source)
                done = _coconut_sentinel  #625 (line in Coconut source)
                acc = _coconut_sentinel  #625 (line in Coconut source)
                m = _coconut_sentinel  #625 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("step" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs):  #625 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #625 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #625 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[2]  #625 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[3]  #625 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Effect):  #625 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #625 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #625 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_52[0]  #625 (line in Coconut source)
                        if not _coconut_match_kwargs:  #625 (line in Coconut source)
                            _coconut_match_check_7 = True  #625 (line in Coconut source)
            if _coconut_match_check_7:  #625 (line in Coconut source)
                step = _coconut_match_set_name_step  #625 (line in Coconut source)
                done = _coconut_match_set_name_done  #625 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #625 (line in Coconut source)
                m = _coconut_match_set_name_m  #625 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_partial(_scanning, step, done, acc), m))  #625 (line in Coconut source)

        if not _coconut_match_check_7:  #626 (line in Coconut source)
            if TYPE_CHECKING:  #626 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #626 (line in Coconut source)
                _coconut_match_set_name_finished = _coconut_sentinel  #626 (line in Coconut source)
                finished = _coconut_sentinel  #626 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("finished" in _coconut_match_kwargs)):  #626 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("finished")  #626 (line in Coconut source)
                _coconut_match_set_name_finished = _coconut_match_temp_53  #626 (line in Coconut source)
                if not _coconut_match_kwargs:  #626 (line in Coconut source)
                    _coconut_match_check_7 = True  #626 (line in Coconut source)
            if _coconut_match_check_7:  #626 (line in Coconut source)
                finished = _coconut_match_set_name_finished  #626 (line in Coconut source)

                return finished  #626 (line in Coconut source)



        if _coconut_match_check_7 is False:  #620 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scanned:', _coconut_match_args, _coconut_match_kwargs)  #620 (line in Coconut source)




@_coconut_tco  #629 (line in Coconut source)
def scanM(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #629 (line in Coconut source)
    """
    scanM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #632 (line in Coconut source)
    return _coconut_tail_call_of(Effect)((bind)(begin, _coconut_partial(_yield_scan, step, done, stream)))  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanM)  #629 (line in Coconut source)


@_coconut_tco  #636 (line in Coconut source)
def _yield_scan(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any], rest: T.Any, acc: T.Any) -> T.Any:  #636 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_complex_partial(_step, {1: Delay(lambda: _scan_after(step, done, acc, expose(rest)))}, 2, ()), done(acc))  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_yield_scan)  #636 (line in Coconut source)


if TYPE_CHECKING:  #640 (line in Coconut source)
    @_coconut_tco  #640 (line in Coconut source)
    def _scan_after(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any], acc: T.Any, stream: _Any) -> _Any:  #640 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #640 (line in Coconut source)
else:  #640 (line in Coconut source)
    @_coconut_tco  #640 (line in Coconut source)
    @_coconut_match_params('4 step, done, acc, stream', {"step": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "done": '_coconut.typing.Callable[[T.Any], T.Any]', "acc": 'T.Any', "stream": '_Any', "return": '_Any'})  #641 (line in Coconut source)
    def _scan_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #640 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #640 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #640 (line in Coconut source)

        if TYPE_CHECKING:  #640 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #640 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #640 (line in Coconut source)
        if not _coconut_match_check_8:  #642 (line in Coconut source)
            if TYPE_CHECKING:  #642 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #642 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #642 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #642 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #642 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #642 (line in Coconut source)
                step = _coconut_sentinel  #642 (line in Coconut source)
                done = _coconut_sentinel  #642 (line in Coconut source)
                acc = _coconut_sentinel  #642 (line in Coconut source)
                x = _coconut_sentinel  #642 (line in Coconut source)
                rest = _coconut_sentinel  #642 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("step" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs):  #642 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #642 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #642 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[2]  #642 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[3]  #642 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Step):  #642 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Step, 'Step', 1)  # type: _coconut_matched_fields  #642 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #642 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_55[0]  #642 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_56, Of):  #642 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, Of, 'Of', 2)  # type: _coconut_matched_fields  #642 (line in Coconut source)
                            if _coconut_match_temp_57 is not None:  #642 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_57[0]  #642 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_57[1]  #642 (line in Coconut source)
                                if not _coconut_match_kwargs:  #642 (line in Coconut source)
                                    _coconut_match_check_8 = True  #642 (line in Coconut source)
            if _coconut_match_check_8:  #642 (line in Coconut source)
                step = _coconut_match_set_name_step  #642 (line in Coconut source)
                done = _coconut_match_set_name_done  #642 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #642 (line in Coconut source)
                x = _coconut_match_set_name_x  #642 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #642 (line in Coconut source)

                return _coconut_tail_call_of(Effect)((bind)(step(acc, x), _coconut_partial(_yield_scan, step, done, rest)))  #642 (line in Coconut source)

        if not _coconut_match_check_8:  #643 (line in Coconut source)
            if TYPE_CHECKING:  #643 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #643 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #643 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #643 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #643 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #643 (line in Coconut source)
                step = _coconut_sentinel  #643 (line in Coconut source)
                done = _coconut_sentinel  #643 (line in Coconut source)
                acc = _coconut_sentinel  #643 (line in Coconut source)
                m = _coconut_sentinel  #643 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("step" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs):  #643 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #643 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #643 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[2]  #643 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3]  #643 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, Effect):  #643 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #643 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #643 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_59[0]  #643 (line in Coconut source)
                        if not _coconut_match_kwargs:  #643 (line in Coconut source)
                            _coconut_match_check_8 = True  #643 (line in Coconut source)
            if _coconut_match_check_8:  #643 (line in Coconut source)
                step = _coconut_match_set_name_step  #643 (line in Coconut source)
                done = _coconut_match_set_name_done  #643 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #643 (line in Coconut source)
                m = _coconut_match_set_name_m  #643 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(lambda s: _scan_after(step, done, acc, expose(s)), m))  #643 (line in Coconut source)

        if not _coconut_match_check_8:  #644 (line in Coconut source)
            if TYPE_CHECKING:  #644 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #644 (line in Coconut source)
                _coconut_match_set_name_finished = _coconut_sentinel  #644 (line in Coconut source)
                finished = _coconut_sentinel  #644 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("finished" in _coconut_match_kwargs)):  #644 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("finished")  #644 (line in Coconut source)
                _coconut_match_set_name_finished = _coconut_match_temp_60  #644 (line in Coconut source)
                if not _coconut_match_kwargs:  #644 (line in Coconut source)
                    _coconut_match_check_8 = True  #644 (line in Coconut source)
            if _coconut_match_check_8:  #644 (line in Coconut source)
                finished = _coconut_match_set_name_finished  #644 (line in Coconut source)

                return finished  #644 (line in Coconut source)



        if _coconut_match_check_8 is False:  #640 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scan_after:', _coconut_match_args, _coconut_match_kwargs)  #640 (line in Coconut source)




@_coconut_tco  #647 (line in Coconut source)
def scanned(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #647 (line in Coconut source)
    """
    scanned :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Stream (Of a) m r -> Stream (Of (a, b)) m r
    -- each element, with the result of a fold up to it
    """  #651 (line in Coconut source)
    return _coconut_tail_call_of(_scanning)(  #652 (line in Coconut source)
        lambda before, x: (x, step(before[1], x)),  #653 (line in Coconut source)
        lambda now: (now[0], done(now[1])),  #654 (line in Coconut source)
        (None, begin),  #655 (line in Coconut source)
        stream)  #656 (line in Coconut source)


# Taking parts:

#: take :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanned)  #647 (line in Coconut source)


take = takes  #663 (line in Coconut source)

#: splitAt :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m (Stream f m r)
splitAt = splitsAt  #666 (line in Coconut source)


@_coconut_tco  #669 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #669 (line in Coconut source)
    """
    span :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m (Stream (Of a) m r)
    -- the first elements that pred is true of, resulting in the rest
    """  #673 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _span(pred, expose(stream)))  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #669 (line in Coconut source)


if TYPE_CHECKING:  #677 (line in Coconut source)
    @_coconut_tco  #677 (line in Coconut source)
    def _span(pred: _coconut.typing.Callable[[T.Any], bool], stream: _Any) -> _Any:  #677 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #677 (line in Coconut source)
else:  #677 (line in Coconut source)
    @_coconut_tco  #677 (line in Coconut source)
    @_coconut_match_params('2 pred, stream', {"pred": '_coconut.typing.Callable[[T.Any], bool]', "stream": '_Any', "return": '_Any'})  #678 (line in Coconut source)
    def _span(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #677 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #677 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #677 (line in Coconut source)

        if TYPE_CHECKING:  #677 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #677 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #677 (line in Coconut source)
        if not _coconut_match_check_9:  #679 (line in Coconut source)
            if TYPE_CHECKING:  #679 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #679 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #679 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #679 (line in Coconut source)
                pred = _coconut_sentinel  #679 (line in Coconut source)
                x = _coconut_sentinel  #679 (line in Coconut source)
                rest = _coconut_sentinel  #679 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #679 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #679 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1]  #679 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, Step):  #679 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, Step, 'Step', 1)  # type: _coconut_matched_fields  #679 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #679 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_62[0]  #679 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_63, Of):  #679 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_63, Of, 'Of', 2)  # type: _coconut_matched_fields  #679 (line in Coconut source)
                            if _coconut_match_temp_64 is not None:  #679 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_64[0]  #679 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_64[1]  #679 (line in Coconut source)
                                if not _coconut_match_kwargs:  #679 (line in Coconut source)
                                    _coconut_match_check_9 = True  #679 (line in Coconut source)
            if _coconut_match_check_9:  #679 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #679 (line in Coconut source)
                x = _coconut_match_set_name_x  #679 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #679 (line in Coconut source)
                if pred(x):  #679 (line in Coconut source)

                    return _coconut_tail_call_of(_step)(x, span(pred, rest))  #679 (line in Coconut source)
                else:  #679 (line in Coconut source)
                    _coconut_match_check_9 = False  #679 (line in Coconut source)

        if not _coconut_match_check_9:  #680 (line in Coconut source)
            if TYPE_CHECKING:  #680 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #680 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #680 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #680 (line in Coconut source)
                pred = _coconut_sentinel  #680 (line in Coconut source)
                m = _coconut_sentinel  #680 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #680 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #680 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1]  #680 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Effect):  #680 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #680 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #680 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_66[0]  #680 (line in Coconut source)
                        if not _coconut_match_kwargs:  #680 (line in Coconut source)
                            _coconut_match_check_9 = True  #680 (line in Coconut source)
            if _coconut_match_check_9:  #680 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #680 (line in Coconut source)
                m = _coconut_match_set_name_m  #680 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_partial(span, pred), m))  #680 (line in Coconut source)

        if not _coconut_match_check_9:  #681 (line in Coconut source)
            if TYPE_CHECKING:  #681 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #681 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #681 (line in Coconut source)
                rest = _coconut_sentinel  #681 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #681 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #681 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_67  #681 (line in Coconut source)
                if not _coconut_match_kwargs:  #681 (line in Coconut source)
                    _coconut_match_check_9 = True  #681 (line in Coconut source)
            if _coconut_match_check_9:  #681 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #681 (line in Coconut source)

                return _coconut_tail_call_of(Return)(rest)  #681 (line in Coconut source)



        if _coconut_match_check_9 is False:  #677 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _span:', _coconut_match_args, _coconut_match_kwargs)  #677 (line in Coconut source)




@_coconut_tco  #684 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #684 (line in Coconut source)
    """
    break :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m (Stream (Of a) m r)
    """  #687 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), stream)  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #684 (line in Coconut source)


@_coconut_tco  #691 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #691 (line in Coconut source)
    """
    takeWhile :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m ()
    """  #694 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(()), span(pred, stream))  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #691 (line in Coconut source)


@_coconut_tco  #698 (line in Coconut source)
def takeWhileM(pred: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #698 (line in Coconut source)
    """
    takeWhileM :: Monad m => (a -> m Bool) -> Stream (Of a) m r -> Stream (Of a) m ()
    """  #701 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(()), _elementwise(  #702 (line in Coconut source)
        lambda x, rest: Effect(fmap(lambda keep: _step(x, rest) if keep else Return(()), pred(x))), _coconut_partial(takeWhileM, pred), stream))  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileM)  #698 (line in Coconut source)


@_coconut_tco  #707 (line in Coconut source)
def drop(n: int, stream: T.Any) -> _Any:  #707 (line in Coconut source)
    """
    drop :: Monad m => Int -> Stream (Of a) m r -> Stream (Of a) m r
    """  #710 (line in Coconut source)
    if n <= 0:  #711 (line in Coconut source)
        return stream  #711 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(drop, n), lambda _, rest: drop(n - 1, rest), stream)  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #707 (line in Coconut source)


@_coconut_tco  #714 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #714 (line in Coconut source)
    """
    dropWhile :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m r
    """  #717 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(dropWhile, pred), lambda x, rest: dropWhile(pred, rest) if pred(x) else _step(x, rest), stream)  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #714 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def _elementwise_rest(rec: _coconut.typing.Callable[[T.Any], _Any], on_step: _coconut.typing.Callable[[T.Any, T.Any], _Any], stream: T.Any) -> _Any:  #721 (line in Coconut source)
    """_elementwise, but on_step gets the rest of the stream as it is."""  #722 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _with_rest(rec, on_step, expose(stream)))  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elementwise_rest)  #721 (line in Coconut source)


if TYPE_CHECKING:  #726 (line in Coconut source)
    @_coconut_tco  #726 (line in Coconut source)
    def _with_rest(rec: _coconut.typing.Callable[[T.Any], _Any], on_step: _coconut.typing.Callable[[T.Any, T.Any], _Any], stream: _Any) -> _Any:  #726 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #726 (line in Coconut source)
else:  #726 (line in Coconut source)
    @_coconut_tco  #726 (line in Coconut source)
    @_coconut_match_params('3 rec, on_step, stream', {"rec": '_coconut.typing.Callable[[T.Any], _Any]', "on_step": '_coconut.typing.Callable[[T.Any, T.Any], _Any]', "stream": '_Any', "return": '_Any'})  #727 (line in Coconut source)
    def _with_rest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #726 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #726 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #726 (line in Coconut source)

        if TYPE_CHECKING:  #726 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #726 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #726 (line in Coconut source)
        if not _coconut_match_check_10:  #728 (line in Coconut source)
            if TYPE_CHECKING:  #728 (line in Coconut source)
                _coconut_match_set_name_on_step = _coconut_sentinel  #728 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #728 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #728 (line in Coconut source)
                on_step = _coconut_sentinel  #728 (line in Coconut source)
                x = _coconut_sentinel  #728 (line in Coconut source)
                rest = _coconut_sentinel  #728 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_step" not in _coconut_match_kwargs):  #728 (line in Coconut source)
                _coconut_match_set_name_on_step = _coconut_match_args[1]  #728 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[2]  #728 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, Step):  #728 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, Step, 'Step', 1)  # type: _coconut_matched_fields  #728 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #728 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_temp_69[0]  #728 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_70, Of):  #728 (line in Coconut source)
                            _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, Of, 'Of', 2)  # type: _coconut_matched_fields  #728 (line in Coconut source)
                            if _coconut_match_temp_71 is not None:  #728 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_71[0]  #728 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_71[1]  #728 (line in Coconut source)
                                if not _coconut_match_kwargs:  #728 (line in Coconut source)
                                    _coconut_match_check_10 = True  #728 (line in Coconut source)
            if _coconut_match_check_10:  #728 (line in Coconut source)
                on_step = _coconut_match_set_name_on_step  #728 (line in Coconut source)
                x = _coconut_match_set_name_x  #728 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #728 (line in Coconut source)

                return _coconut_tail_call_of(on_step)(x, rest)  #728 (line in Coconut source)

        if not _coconut_match_check_10:  #729 (line in Coconut source)
            if TYPE_CHECKING:  #729 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #729 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #729 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #729 (line in Coconut source)
                rec = _coconut_sentinel  #729 (line in Coconut source)
                m = _coconut_sentinel  #729 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("rec" not in _coconut_match_kwargs):  #729 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_args[0]  #729 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2]  #729 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, Effect):  #729 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #729 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #729 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_73[0]  #729 (line in Coconut source)
                        if not _coconut_match_kwargs:  #729 (line in Coconut source)
                            _coconut_match_check_10 = True  #729 (line in Coconut source)
            if _coconut_match_check_10:  #729 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #729 (line in Coconut source)
                m = _coconut_match_set_name_m  #729 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(rec, m))  #729 (line in Coconut source)

        if not _coconut_match_check_10:  #730 (line in Coconut source)
            if TYPE_CHECKING:  #730 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #730 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #730 (line in Coconut source)
                done = _coconut_sentinel  #730 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #730 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #730 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_74  #730 (line in Coconut source)
                if not _coconut_match_kwargs:  #730 (line in Coconut source)
                    _coconut_match_check_10 = True  #730 (line in Coconut source)
            if _coconut_match_check_10:  #730 (line in Coconut source)
                done = _coconut_match_set_name_done  #730 (line in Coconut source)

                return done  #730 (line in Coconut source)



        if _coconut_match_check_10 is False:  #726 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_rest:', _coconut_match_args, _coconut_match_kwargs)  #726 (line in Coconut source)




@_coconut_tco  #733 (line in Coconut source)
def next(stream: T.Any) -> T.Any:  #733 (line in Coconut source)
    """
    next :: Monad m => Stream (Of a) m r -> m (Either r (a, Stream (Of a) m r))
    -- the first element, and the rest, or the result if there aren't any
    """  #737 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(fmap, lazily), inspect(stream))  #738 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next)  #733 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def uncons(stream: T.Any) -> T.Any:  #741 (line in Coconut source)
    """
    uncons :: Monad m => Stream (Of a) m r -> m (Maybe (a, Stream (Of a) m r))
    """  #744 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda result: Just(result.x) if (isinstance)(result, Right) else nothing, next(stream))  #745 (line in Coconut source)


# Streams of streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #741 (line in Coconut source)


@_coconut_tco  #751 (line in Coconut source)
def groupBy(equals: _coconut.typing.Callable[[T.Any, T.Any], bool], stream: T.Any) -> _Any:  #751 (line in Coconut source)
    """
    groupBy :: Monad m => (a -> a -> Bool) -> Stream (Of a) m r -> Stream (Stream (Of a) m) m r
    -- a stream for each group of consecutive elements that are equal
    """  #755 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(  #756 (line in Coconut source)
        _coconut_partial(groupBy, equals), lambda x, rest: Step(fmap(_coconut_partial(groupBy, equals), _step(x, span(_coconut_partial(equals, x), rest)))), stream)  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #751 (line in Coconut source)


@_coconut_tco  #761 (line in Coconut source)
def group(stream: T.Any) -> _Any:  #761 (line in Coconut source)
    """
    group :: (Monad m, Eq a) => Stream (Of a) m r -> Stream (Stream (Of a) m) m r
    """  #764 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), stream)  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #761 (line in Coconut source)


@_coconut_tco  #768 (line in Coconut source)
def breaks(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #768 (line in Coconut source)
    """
    breaks :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Stream (Of a) m) m r
    -- the parts between the elements that pred is true of, without the empty ones
    """  #772 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(breaks, pred), lambda x, rest: (  #773 (line in Coconut source)
        breaks(pred, rest) if pred(x) else Step(fmap(_coconut_partial(breaks, pred), _step(x, break_(pred, rest)))))  #774 (line in Coconut source)
        , stream)  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breaks)  #768 (line in Coconut source)


@_coconut_tco  #778 (line in Coconut source)
def split(x: T.Any, stream: T.Any) -> _Any:  #778 (line in Coconut source)
    """
    split :: (Eq a, Monad m) => a -> Stream (Of a) m r -> Stream (Stream (Of a) m) m r
    """  #781 (line in Coconut source)
    return _coconut_tail_call_of(breaks)(_coconut_partial((_coconut.operator.eq), x), stream)  #782 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #778 (line in Coconut source)


@_coconut_tco  #785 (line in Coconut source)
def breakWhen(  #785 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any  #786 (line in Coconut source)
    ) -> _Any:  #787 (line in Coconut source)
    """
    breakWhen :: Monad m => (x -> a -> x) -> x -> (x -> b) -> (b -> Bool) -> Stream (Of a) m r -> Stream (Of a) m (Stream (Of a) m r)
    -- the elements before pred is true of what a fold makes of them
    """  #791 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _break_when(step, begin, done, pred, expose(stream)))  #792 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakWhen)  #785 (line in Coconut source)


if TYPE_CHECKING:  #795 (line in Coconut source)
    @_coconut_tco  #795 (line in Coconut source)
    def _break_when(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], pred: _coconut.typing.Callable[[T.Any], bool], stream: _Any) -> _Any:  #795 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #795 (line in Coconut source)
else:  #795 (line in Coconut source)
    @_coconut_tco  #795 (line in Coconut source)
    @_coconut_match_params('0 step, acc, done, pred, stream', {"step": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "acc": 'T.Any', "done": '_coconut.typing.Callable[[T.Any], T.Any]', "pred": '_coconut.typing.Callable[[T.Any], bool]', "stream": '_Any', "return": '_Any'})  #796 (line in Coconut source)
    def _break_when(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #795 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #795 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #795 (line in Coconut source)

        if TYPE_CHECKING:  #795 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #795 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #795 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #795 (line in Coconut source)
        if not _coconut_match_check_11:  #799 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #799 (line in Coconut source)
            if TYPE_CHECKING:  #799 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #799 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #799 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #799 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #799 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_sentinel  #799 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #799 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #799 (line in Coconut source)
                step = _coconut_sentinel  #799 (line in Coconut source)
                acc = _coconut_sentinel  #799 (line in Coconut source)
                done = _coconut_sentinel  #799 (line in Coconut source)
                pred = _coconut_sentinel  #799 (line in Coconut source)
                stream = _coconut_sentinel  #799 (line in Coconut source)
                x = _coconut_sentinel  #799 (line in Coconut source)
                rest = _coconut_sentinel  #799 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("step" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("stream" in _coconut_match_kwargs)):  #799 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("step")  #799 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #799 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #799 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("pred")  #799 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("stream")  #799 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, Step):  #799 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_75  #799 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_76  #799 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_77  #799 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_78  #799 (line in Coconut source)
                    _coconut_match_set_name_stream = _coconut_match_temp_79  #799 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_79, Step, 'Step', 1)  # type: _coconut_matched_fields  #799 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #799 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_match_temp_80[0]  #799 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_81, Of):  #799 (line in Coconut source)
                            _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, Of, 'Of', 2)  # type: _coconut_matched_fields  #799 (line in Coconut source)
                            if _coconut_match_temp_82 is not None:  #799 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_82[0]  #799 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_82[1]  #799 (line in Coconut source)
                                if not _coconut_match_kwargs:  #799 (line in Coconut source)
                                    _coconut_match_check_11 = True  #799 (line in Coconut source)
            if _coconut_match_check_11:  #799 (line in Coconut source)
                step = _coconut_match_set_name_step  #799 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #799 (line in Coconut source)
                done = _coconut_match_set_name_done  #799 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #799 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #799 (line in Coconut source)
                x = _coconut_match_set_name_x  #799 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #799 (line in Coconut source)

                after = step(acc, x)  #800 (line in Coconut source)
                if pred(done(after)):  #801 (line in Coconut source)
                    return _coconut_tail_call_of(Return)(stream)  #801 (line in Coconut source)
                return _coconut_tail_call_of(_step)(x, breakWhen(step, after, done, pred, rest))  #801 (line in Coconut source)

        if not _coconut_match_check_11:  #802 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #802 (line in Coconut source)
            if TYPE_CHECKING:  #802 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #802 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #802 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #802 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #802 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #802 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #802 (line in Coconut source)
                step = _coconut_sentinel  #802 (line in Coconut source)
                acc = _coconut_sentinel  #802 (line in Coconut source)
                done = _coconut_sentinel  #802 (line in Coconut source)
                pred = _coconut_sentinel  #802 (line in Coconut source)
                m = _coconut_sentinel  #802 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("step" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("pred" not in _coconut_match_kwargs):  #802 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #802 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[1]  #802 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[2]  #802 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[3]  #802 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[4]  #802 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_83, Effect):  #802 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #802 (line in Coconut source)
                    if _coconut_match_temp_84 is not None:  #802 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_84[0]  #802 (line in Coconut source)
                        if not _coconut_match_kwargs:  #802 (line in Coconut source)
                            _coconut_match_check_11 = True  #802 (line in Coconut source)
            if _coconut_match_check_11:  #802 (line in Coconut source)
                step = _coconut_match_set_name_step  #802 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #802 (line in Coconut source)
                done = _coconut_match_set_name_done  #802 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #802 (line in Coconut source)
                m = _coconut_match_set_name_m  #802 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_partial(breakWhen, step, acc, done, pred), m))  #802 (line in Coconut source)

        if not _coconut_match_check_11:  #803 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #803 (line in Coconut source)
            if TYPE_CHECKING:  #803 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #803 (line in Coconut source)
                _coconut_match_set_name_finished = _coconut_sentinel  #803 (line in Coconut source)
                finished = _coconut_sentinel  #803 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 4) != ("finished" in _coconut_match_kwargs)):  #803 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("finished")  #803 (line in Coconut source)
                _coconut_match_set_name_finished = _coconut_match_temp_85  #803 (line in Coconut source)
                if not _coconut_match_kwargs:  #803 (line in Coconut source)
                    _coconut_match_check_11 = True  #803 (line in Coconut source)
            if _coconut_match_check_11:  #803 (line in Coconut source)
                finished = _coconut_match_set_name_finished  #803 (line in Coconut source)

                return _coconut_tail_call_of(Return)(finished)  #803 (line in Coconut source)


# Without duplicates:



        if _coconut_match_check_11 is False:  #795 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _break_when:', _coconut_match_args, _coconut_match_kwargs)  #795 (line in Coconut source)




@_coconut_tco  #809 (line in Coconut source)
def nubOrdOn(key: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #809 (line in Coconut source)
    """
    nubOrdOn :: (Monad m, Ord b) => (a -> b) -> Stream (Of a) m r -> Stream (Of a) m r
    -- only the first element with each key, which are all remembered (they
    --  only have to be hashable here)
    """  #814 (line in Coconut source)
    return _coconut_tail_call_of(_nub)(key, None, stream)  #815 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrdOn)  #809 (line in Coconut source)


def _slot(k: T.Any) -> int:  #818 (line in Coconut source)
    return hash(k) % 2**40  #818 (line in Coconut source)


# (seen is a persistent map from hashes to the keys with them, since adding to
# a frozenset would copy all of it)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slot)  #818 (line in Coconut source)


@_coconut_tco  #823 (line in Coconut source)
def _nub(key: _coconut.typing.Callable[[T.Any], T.Any], seen: _inttree.Tree, stream: T.Any) -> _Any:  #823 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(_nub, key, seen), lambda x, rest: _nub_seen(key, seen, x, key(x), rest), stream)  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nub)  #823 (line in Coconut source)


@_coconut_tco  #827 (line in Coconut source)
def _nub_seen(key: _coconut.typing.Callable[[T.Any], T.Any], seen: _inttree.Tree, x: T.Any, k: T.Any, rest: T.Any) -> _Any:  #827 (line in Coconut source)
    return _coconut_tail_call_of(_nub_step)(key, seen, x, k, _inttree.lookup(_slot(k), seen, ()), rest)  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nub_seen)  #827 (line in Coconut source)


if TYPE_CHECKING:  #831 (line in Coconut source)
    @_coconut_tco  #831 (line in Coconut source)
    def _nub_step(key: _coconut.typing.Callable[[T.Any], T.Any], seen: _inttree.Tree, x: T.Any, k: T.Any, same_hash: T.Tuple[T.Any, ...], rest: T.Any) -> _Any:  #831 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #831 (line in Coconut source)
else:  #831 (line in Coconut source)
    @_coconut_tco  #831 (line in Coconut source)
    @_coconut_match_params('0 key, seen, x, k, same_hash, rest', {"key": '_coconut.typing.Callable[[T.Any], T.Any]', "seen": '_inttree.Tree', "x": 'T.Any', "k": 'T.Any', "same_hash": 'T.Tuple[T.Any, ...]', "rest": 'T.Any', "return": '_Any'})  #832 (line in Coconut source)
    def _nub_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #831 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #831 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #831 (line in Coconut source)

        if TYPE_CHECKING:  #831 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #831 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #831 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #831 (line in Coconut source)
        if not _coconut_match_check_12:  #835 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #835 (line in Coconut source)
            if TYPE_CHECKING:  #835 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #835 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_sentinel  #835 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #835 (line in Coconut source)
                _coconut_match_set_name_same_hash = _coconut_sentinel  #835 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #835 (line in Coconut source)
                key = _coconut_sentinel  #835 (line in Coconut source)
                seen = _coconut_sentinel  #835 (line in Coconut source)
                k = _coconut_sentinel  #835 (line in Coconut source)
                same_hash = _coconut_sentinel  #835 (line in Coconut source)
                rest = _coconut_sentinel  #835 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 6) and ("key" not in _coconut_match_kwargs) and ("seen" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("same_hash" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("rest" in _coconut_match_kwargs)):  #835 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #835 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_args[1]  #835 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("k")  #835 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("same_hash")  #835 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("rest")  #835 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_86  #835 (line in Coconut source)
                _coconut_match_set_name_same_hash = _coconut_match_temp_87  #835 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_88  #835 (line in Coconut source)
                if not _coconut_match_kwargs:  #835 (line in Coconut source)
                    _coconut_match_check_12 = True  #835 (line in Coconut source)
            if _coconut_match_check_12:  #835 (line in Coconut source)
                key = _coconut_match_set_name_key  #835 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #835 (line in Coconut source)
                k = _coconut_match_set_name_k  #835 (line in Coconut source)
                same_hash = _coconut_match_set_name_same_hash  #835 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #835 (line in Coconut source)
                if k in same_hash:  #835 (line in Coconut source)

                    return _coconut_tail_call_of(_nub)(key, seen, rest)  #835 (line in Coconut source)
                else:  #835 (line in Coconut source)
                    _coconut_match_check_12 = False  #835 (line in Coconut source)

        if not _coconut_match_check_12:  #836 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #836 (line in Coconut source)
            if TYPE_CHECKING:  #836 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #836 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #836 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_sentinel  #836 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #836 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #836 (line in Coconut source)
                _coconut_match_set_name_same_hash = _coconut_sentinel  #836 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #836 (line in Coconut source)
                key = _coconut_sentinel  #836 (line in Coconut source)
                seen = _coconut_sentinel  #836 (line in Coconut source)
                x = _coconut_sentinel  #836 (line in Coconut source)
                k = _coconut_sentinel  #836 (line in Coconut source)
                same_hash = _coconut_sentinel  #836 (line in Coconut source)
                rest = _coconut_sentinel  #836 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len <= 6) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("seen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("same_hash" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("rest" in _coconut_match_kwargs)):  #836 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #836 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("seen")  #836 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #836 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("k")  #836 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("same_hash")  #836 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("rest")  #836 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_89  #836 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_90  #836 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_91  #836 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_92  #836 (line in Coconut source)
                _coconut_match_set_name_same_hash = _coconut_match_temp_93  #836 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_94  #836 (line in Coconut source)
                if not _coconut_match_kwargs:  #836 (line in Coconut source)
                    _coconut_match_check_12 = True  #836 (line in Coconut source)
            if _coconut_match_check_12:  #836 (line in Coconut source)
                key = _coconut_match_set_name_key  #836 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #836 (line in Coconut source)
                x = _coconut_match_set_name_x  #836 (line in Coconut source)
                k = _coconut_match_set_name_k  #836 (line in Coconut source)
                same_hash = _coconut_match_set_name_same_hash  #836 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #836 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, _nub(key, _inttree.insert(_slot(k), (*same_hash, k), seen), rest))  #837 (line in Coconut source)



        if _coconut_match_check_12 is False:  #831 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nub_step:', _coconut_match_args, _coconut_match_kwargs)  #831 (line in Coconut source)




nubOrd = _coconut_partial(nubOrdOn, ident)  #840 (line in Coconut source)
nubIntOn = nubOrdOn  #841 (line in Coconut source)
nubInt = nubOrd  #842 (line in Coconut source)


# Windows:


@_coconut_tco  #848 (line in Coconut source)
def slidingWindow(n: int, stream: T.Any) -> _Any:  #848 (line in Coconut source)
    """
    slidingWindow :: Monad m => Int -> Stream (Of a) m b -> Stream (Of (Seq a)) m b
    -- each n consecutive elements, as a tuple (or, if there aren't n, all of them)
    """  #852 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _fill_window(max(1, n), (), stream))  #853 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindow)  #848 (line in Coconut source)


@_coconut_tco  #856 (line in Coconut source)
def _fill_window(n: int, window: T.Tuple[T.Any, ...], stream: T.Any) -> _Any:  #856 (line in Coconut source)
    return _coconut_tail_call_of(_window_step)(n, window, expose(stream))  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill_window)  #856 (line in Coconut source)


if TYPE_CHECKING:  #860 (line in Coconut source)
    @_coconut_tco  #860 (line in Coconut source)
    def _window_step(n: int, window: T.Tuple[T.Any, ...], stream: _Any) -> _Any:  #860 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #860 (line in Coconut source)
else:  #860 (line in Coconut source)
    @_coconut_tco  #860 (line in Coconut source)
    @_coconut_match_params('3 n, window, stream', {"n": 'int', "window": 'T.Tuple[T.Any, ...]', "stream": '_Any', "return": '_Any'})  #861 (line in Coconut source)
    def _window_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #860 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #860 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #860 (line in Coconut source)

        if TYPE_CHECKING:  #860 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #860 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #860 (line in Coconut source)
        if not _coconut_match_check_13:  #862 (line in Coconut source)
            if TYPE_CHECKING:  #862 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #862 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_sentinel  #862 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #862 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #862 (line in Coconut source)
                n = _coconut_sentinel  #862 (line in Coconut source)
                window = _coconut_sentinel  #862 (line in Coconut source)
                x = _coconut_sentinel  #862 (line in Coconut source)
                rest = _coconut_sentinel  #862 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("window" not in _coconut_match_kwargs):  #862 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #862 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_args[1]  #862 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[2]  #862 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, Step):  #862 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_fields(_coconut_match_temp_95, Step, 'Step', 1)  # type: _coconut_matched_fields  #862 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #862 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut_match_temp_96[0]  #862 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_97, Of):  #862 (line in Coconut source)
                            _coconut_match_temp_98 = _coconut_match_fields(_coconut_match_temp_97, Of, 'Of', 2)  # type: _coconut_matched_fields  #862 (line in Coconut source)
                            if _coconut_match_temp_98 is not None:  #862 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_98[0]  #862 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_98[1]  #862 (line in Coconut source)
                                if not _coconut_match_kwargs:  #862 (line in Coconut source)
                                    _coconut_match_check_13 = True  #862 (line in Coconut source)
            if _coconut_match_check_13:  #862 (line in Coconut source)
                n = _coconut_match_set_name_n  #862 (line in Coconut source)
                window = _coconut_match_set_name_window  #862 (line in Coconut source)
                x = _coconut_match_set_name_x  #862 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #862 (line in Coconut source)
                if len(window) + 1 == n:  #862 (line in Coconut source)

                    return _coconut_tail_call_of(_step)((*window, x), _slide((*window, x), rest))  #862 (line in Coconut source)
                else:  #862 (line in Coconut source)
                    _coconut_match_check_13 = False  #862 (line in Coconut source)

        if not _coconut_match_check_13:  #863 (line in Coconut source)
            if TYPE_CHECKING:  #863 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #863 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #863 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_sentinel  #863 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #863 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #863 (line in Coconut source)
                n = _coconut_sentinel  #863 (line in Coconut source)
                window = _coconut_sentinel  #863 (line in Coconut source)
                x = _coconut_sentinel  #863 (line in Coconut source)
                rest = _coconut_sentinel  #863 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("window" not in _coconut_match_kwargs):  #863 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #863 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_args[1]  #863 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[2]  #863 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_99, Step):  #863 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_fields(_coconut_match_temp_99, Step, 'Step', 1)  # type: _coconut_matched_fields  #863 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #863 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_match_temp_100[0]  #863 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_101, Of):  #863 (line in Coconut source)
                            _coconut_match_temp_102 = _coconut_match_fields(_coconut_match_temp_101, Of, 'Of', 2)  # type: _coconut_matched_fields  #863 (line in Coconut source)
                            if _coconut_match_temp_102 is not None:  #863 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_102[0]  #863 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_102[1]  #863 (line in Coconut source)
                                if not _coconut_match_kwargs:  #863 (line in Coconut source)
                                    _coconut_match_check_13 = True  #863 (line in Coconut source)
            if _coconut_match_check_13:  #863 (line in Coconut source)
                n = _coconut_match_set_name_n  #863 (line in Coconut source)
                window = _coconut_match_set_name_window  #863 (line in Coconut source)
                x = _coconut_match_set_name_x  #863 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #863 (line in Coconut source)

                return _coconut_tail_call_of(_fill_window)(n, (*window, x), rest)  #863 (line in Coconut source)

        if not _coconut_match_check_13:  #864 (line in Coconut source)
            if TYPE_CHECKING:  #864 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #864 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #864 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_sentinel  #864 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #864 (line in Coconut source)
                n = _coconut_sentinel  #864 (line in Coconut source)
                window = _coconut_sentinel  #864 (line in Coconut source)
                m = _coconut_sentinel  #864 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("window" not in _coconut_match_kwargs):  #864 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #864 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_args[1]  #864 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[2]  #864 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_103, Effect):  #864 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_fields(_coconut_match_temp_103, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #864 (line in Coconut source)
                    if _coconut_match_temp_104 is not None:  #864 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_104[0]  #864 (line in Coconut source)
                        if not _coconut_match_kwargs:  #864 (line in Coconut source)
                            _coconut_match_check_13 = True  #864 (line in Coconut source)
            if _coconut_match_check_13:  #864 (line in Coconut source)
                n = _coconut_match_set_name_n  #864 (line in Coconut source)
                window = _coconut_match_set_name_window  #864 (line in Coconut source)
                m = _coconut_match_set_name_m  #864 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(lambda s: Delay(lambda: _fill_window(n, window, s)), m))  #864 (line in Coconut source)

        if not _coconut_match_check_13:  #865 (line in Coconut source)
            if TYPE_CHECKING:  #865 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #865 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_sentinel  #865 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #865 (line in Coconut source)
                window = _coconut_sentinel  #865 (line in Coconut source)
                done = _coconut_sentinel  #865 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("window" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #865 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("window")  #865 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #865 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_temp_105  #865 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_106  #865 (line in Coconut source)
                if not _coconut_match_kwargs:  #865 (line in Coconut source)
                    _coconut_match_check_13 = True  #865 (line in Coconut source)
            if _coconut_match_check_13:  #865 (line in Coconut source)
                window = _coconut_match_set_name_window  #865 (line in Coconut source)
                done = _coconut_match_set_name_done  #865 (line in Coconut source)

                return _coconut_tail_call_of(_step)(window, done)  #865 (line in Coconut source)



        if _coconut_match_check_13 is False:  #860 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _window_step:', _coconut_match_args, _coconut_match_kwargs)  #860 (line in Coconut source)




@_coconut_tco  #868 (line in Coconut source)
def _slide(window: T.Tuple[T.Any, ...], stream: T.Any) -> _Any:  #868 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(  #868 (line in Coconut source)
        _coconut_partial(_slide, window), lambda x, rest: _step((*window[1:], x), _slide((*window[1:], x), rest)), stream)  #869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slide)  #868 (line in Coconut source)


@_coconut_tco  #873 (line in Coconut source)
def _best_of_window(better: _coconut.typing.Callable[[T.Any, T.Any], bool], n: int, stream: T.Any) -> _Any:  #873 (line in Coconut source)
    """Of each window, the element that nothing after it is better than."""  #874 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(  #875 (line in Coconut source)
        lambda window: Just(reduce(lambda x, y: y if better(y, x) else x, window)) if window else nothing,  #876 (line in Coconut source)
        slidingWindow(n, stream))  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_of_window)  #873 (line in Coconut source)


@_coconut_tco  #881 (line in Coconut source)
def slidingWindowMinBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], n: int, stream: T.Any) -> _Any:  #881 (line in Coconut source)
    """
    slidingWindowMinBy :: Monad m => (a -> a -> Ordering) -> Int -> Stream (Of a) m b -> Stream (Of a) m b
    """  #884 (line in Coconut source)
    return _coconut_tail_call_of(_best_of_window)(lambda new, old: cmp(old, new) == GT(), n, stream)  #885 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMinBy)  #881 (line in Coconut source)


@_coconut_tco  #888 (line in Coconut source)
def slidingWindowMaxBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], n: int, stream: T.Any) -> _Any:  #888 (line in Coconut source)
    """
    slidingWindowMaxBy :: Monad m => (a -> a -> Ordering) -> Int -> Stream (Of a) m b -> Stream (Of a) m b
    -- the last of them, if several are the greatest
    """  #892 (line in Coconut source)
    return _coconut_tail_call_of(_best_of_window)(lambda new, old: cmp(old, new) != GT(), n, stream)  #893 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMaxBy)  #888 (line in Coconut source)


@_coconut_tco  #896 (line in Coconut source)
def slidingWindowMinOn(key: _coconut.typing.Callable[[T.Any], T.Any], n: int, stream: T.Any) -> _Any:  #896 (line in Coconut source)
    """
    slidingWindowMinOn :: (Monad m, Ord p) => (a -> p) -> Int -> Stream (Of a) m b -> Stream (Of a) m b
    """  #899 (line in Coconut source)
    return _coconut_tail_call_of(slidingWindowMinBy)(lambda x, y: compare(key(x), key(y)), n, stream)  #900 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMinOn)  #896 (line in Coconut source)


@_coconut_tco  #903 (line in Coconut source)
def slidingWindowMaxOn(key: _coconut.typing.Callable[[T.Any], T.Any], n: int, stream: T.Any) -> _Any:  #903 (line in Coconut source)
    """
    slidingWindowMaxOn :: (Monad m, Ord p) => (a -> p) -> Int -> Stream (Of a) m b -> Stream (Of a) m b
    """  #906 (line in Coconut source)
    return _coconut_tail_call_of(slidingWindowMaxBy)(lambda x, y: compare(key(x), key(y)), n, stream)  #907 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMaxOn)  #903 (line in Coconut source)


@_coconut_tco  #910 (line in Coconut source)
def slidingWindowMin(n: int, stream: T.Any) -> _Any:  #910 (line in Coconut source)
    """
    slidingWindowMin :: (Monad m, Ord a) => Int -> Stream (Of a) m b -> Stream (Of a) m b
    -- the least of each n consecutive elements
    """  #914 (line in Coconut source)
    return _coconut_tail_call_of(slidingWindowMinBy)(compare, n, stream)  #915 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMin)  #910 (line in Coconut source)


@_coconut_tco  #918 (line in Coconut source)
def slidingWindowMax(n: int, stream: T.Any) -> _Any:  #918 (line in Coconut source)
    """
    slidingWindowMax :: (Monad m, Ord a) => Int -> Stream (Of a) m b -> Stream (Of a) m b
    """  #921 (line in Coconut source)
    return _coconut_tail_call_of(slidingWindowMaxBy)(compare, n, stream)  #922 (line in Coconut source)


# Two kinds of elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMax)  #918 (line in Coconut source)


if TYPE_CHECKING:  #928 (line in Coconut source)
    @_coconut_tco  #928 (line in Coconut source)
    def _side(is_right: bool, x: T.Any) -> Sum:  #928 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #928 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_5(is_right: bool, x: T.Any) -> None:  #928 (line in Coconut source)
        if is_right is True or is_right is False:  #928 (line in Coconut source)
            pass  #928 (line in Coconut source)
        else:  #928 (line in Coconut source)
            _coconut.match_must_be_total(is_right)  #928 (line in Coconut source)

else:  #928 (line in Coconut source)
    @_coconut_tco  #928 (line in Coconut source)
    @_coconut_match_params('1 is_right, x', {"is_right": 'bool', "x": 'T.Any', "return": 'Sum'})  #929 (line in Coconut source)
    def _side(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #928 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #928 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #928 (line in Coconut source)

        if TYPE_CHECKING:  #928 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #928 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #928 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #928 (line in Coconut source)
        if not _coconut_match_check_14:  #930 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #930 (line in Coconut source)
            if TYPE_CHECKING:  #930 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #930 (line in Coconut source)
                x = _coconut_sentinel  #930 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #930 (line in Coconut source)
                if _coconut_match_args[0] is True:  #930 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #930 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_107  #930 (line in Coconut source)
                    if not _coconut_match_kwargs:  #930 (line in Coconut source)
                        _coconut_match_check_14 = True  #930 (line in Coconut source)
            if _coconut_match_check_14:  #930 (line in Coconut source)
                x = _coconut_match_set_name_x  #930 (line in Coconut source)

                return _coconut_tail_call_of(InR)(x)  #930 (line in Coconut source)

        if not _coconut_match_check_14:  #931 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #931 (line in Coconut source)
            if TYPE_CHECKING:  #931 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #931 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #931 (line in Coconut source)
                x = _coconut_sentinel  #931 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #931 (line in Coconut source)
                if _coconut_match_args[0] is False:  #931 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #931 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_108  #931 (line in Coconut source)
                    if not _coconut_match_kwargs:  #931 (line in Coconut source)
                        _coconut_match_check_14 = True  #931 (line in Coconut source)
            if _coconut_match_check_14:  #931 (line in Coconut source)
                x = _coconut_match_set_name_x  #931 (line in Coconut source)

                return _coconut_tail_call_of(InL)(x)  #931 (line in Coconut source)



        if _coconut_match_check_14 is False:  #928 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _side:', _coconut_match_args, _coconut_match_kwargs)  #928 (line in Coconut source)




@_coconut_tco  #934 (line in Coconut source)
def distinguish(pred: _coconut.typing.Callable[[T.Any], bool], pair: Of[T.Any, T.Any]) -> Sum:  #934 (line in Coconut source)
    """
    distinguish :: (a -> Bool) -> Of a r -> Sum (Of a) (Of a) r
    -- for use with maps, and then separate or groups
    """  #938 (line in Coconut source)
    return _coconut_tail_call_of(_side)(bool(pred(pair.elem)), pair)  #939 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinguish)  #934 (line in Coconut source)


if TYPE_CHECKING:  #942 (line in Coconut source)
    @_coconut_tco  #942 (line in Coconut source)
    def eitherToSum(pair: Of[Either[T.Any, T.Any], T.Any]) -> Sum:  #942 (line in Coconut source)
        """
    eitherToSum :: Of (Either a b) r -> Sum (Of a) (Of b) r
    """  #942 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #942 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_6(pair: Of[Either[T.Any, T.Any], T.Any]) -> None:  #942 (line in Coconut source)
        if _coconut.isinstance(pair, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #942 (line in Coconut source)
            _coconut_exhaustiveness_field_4 = _coconut.fields_of(Of)(pair)[0]  #942 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #942 (line in Coconut source)
                pass  #942 (line in Coconut source)
            else:  #942 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #942 (line in Coconut source)
        else:  #942 (line in Coconut source)
            _coconut.match_must_be_total(pair)  #942 (line in Coconut source)

else:  #942 (line in Coconut source)
    @_coconut_tco  #942 (line in Coconut source)
    @_coconut_match_params('1 pair', {"pair": 'Of[Either[T.Any, T.Any], T.Any]', "return": 'Sum'})  #945 (line in Coconut source)
    def eitherToSum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #942 (line in Coconut source)
        """
    eitherToSum :: Of (Either a b) r -> Sum (Of a) (Of b) r
    """  #942 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #942 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #942 (line in Coconut source)

        if TYPE_CHECKING:  #942 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #942 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #942 (line in Coconut source)
        if not _coconut_match_check_15:  #947 (line in Coconut source)
            if TYPE_CHECKING:  #947 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #947 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #947 (line in Coconut source)
                x = _coconut_sentinel  #947 (line in Coconut source)
                rest = _coconut_sentinel  #947 (line in Coconut source)
            if _coconut_match_args_len == 1:  #947 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0]  #947 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_109, Of):  #947 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_fields(_coconut_match_temp_109, Of, 'Of', 2)  # type: _coconut_matched_fields  #947 (line in Coconut source)
                    if _coconut_match_temp_110 is not None:  #947 (line in Coconut source)
                        _coconut_match_temp_111 = _coconut_match_temp_110[0]  #947 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_110[1]  #947 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_111, Left):  #947 (line in Coconut source)
                            _coconut_match_temp_112 = _coconut_match_fields(_coconut_match_temp_111, Left, 'Left', 1)  # type: _coconut_matched_fields  #947 (line in Coconut source)
                            if _coconut_match_temp_112 is not None:  #947 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_112[0]  #947 (line in Coconut source)
                                if not _coconut_match_kwargs:  #947 (line in Coconut source)
                                    _coconut_match_check_15 = True  #947 (line in Coconut source)
            if _coconut_match_check_15:  #947 (line in Coconut source)
                x = _coconut_match_set_name_x  #947 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #947 (line in Coconut source)

                return _coconut_tail_call_of(InL)(Of(x, rest))  #947 (line in Coconut source)

        if not _coconut_match_check_15:  #948 (line in Coconut source)
            if TYPE_CHECKING:  #948 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #948 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #948 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #948 (line in Coconut source)
                x = _coconut_sentinel  #948 (line in Coconut source)
                rest = _coconut_sentinel  #948 (line in Coconut source)
            if _coconut_match_args_len == 1:  #948 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[0]  #948 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_113, Of):  #948 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_fields(_coconut_match_temp_113, Of, 'Of', 2)  # type: _coconut_matched_fields  #948 (line in Coconut source)
                    if _coconut_match_temp_114 is not None:  #948 (line in Coconut source)
                        _coconut_match_temp_115 = _coconut_match_temp_114[0]  #948 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_114[1]  #948 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_115, Right):  #948 (line in Coconut source)
                            _coconut_match_temp_116 = _coconut_match_fields(_coconut_match_temp_115, Right, 'Right', 1)  # type: _coconut_matched_fields  #948 (line in Coconut source)
                            if _coconut_match_temp_116 is not None:  #948 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_116[0]  #948 (line in Coconut source)
                                if not _coconut_match_kwargs:  #948 (line in Coconut source)
                                    _coconut_match_check_15 = True  #948 (line in Coconut source)
            if _coconut_match_check_15:  #948 (line in Coconut source)
                x = _coconut_match_set_name_x  #948 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #948 (line in Coconut source)

                return _coconut_tail_call_of(InR)(Of(x, rest))  #948 (line in Coconut source)



        if _coconut_match_check_15 is False:  #942 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherToSum:', _coconut_match_args, _coconut_match_kwargs)  #942 (line in Coconut source)




if TYPE_CHECKING:  #951 (line in Coconut source)
    @_coconut_tco  #951 (line in Coconut source)
    def sumToEither(pair: Sum) -> Of[Either[T.Any, T.Any], T.Any]:  #951 (line in Coconut source)
        """
    sumToEither :: Sum (Of a) (Of b) r -> Of (Either a b) r
    """  #951 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #951 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_7(pair: Sum) -> None:  #951 (line in Coconut source)
        if _coconut.isinstance(pair, _coconut.unhandled_data_type(InL, 1)[0] or InL) and _coconut.isinstance(pair, _coconut.unhandled_data_type(InR, 1)[0] or InR):  #951 (line in Coconut source)
            pass  #951 (line in Coconut source)
        elif _coconut.isinstance(pair, _coconut.unhandled_data_type(InL, 1)[0] or InL):  #951 (line in Coconut source)
            _coconut.match_unhandled(pair)  #951 (line in Coconut source)
            _coconut_exhaustiveness_field_5 = _coconut.fields_of(InL)(pair)[0]  #951 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #951 (line in Coconut source)
                pass  #951 (line in Coconut source)
            else:  #951 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_5)  #951 (line in Coconut source)
        elif _coconut.isinstance(pair, _coconut.unhandled_data_type(InR, 1)[0] or InR):  #951 (line in Coconut source)
            _coconut.match_unhandled(pair)  #951 (line in Coconut source)
            _coconut_exhaustiveness_field_6 = _coconut.fields_of(InR)(pair)[0]  #951 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_6, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #951 (line in Coconut source)
                pass  #951 (line in Coconut source)
            else:  #951 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_6)  #951 (line in Coconut source)
        else:  #951 (line in Coconut source)
            _coconut.match_must_be_total(pair)  #951 (line in Coconut source)

else:  #951 (line in Coconut source)
    @_coconut_tco  #951 (line in Coconut source)
    @_coconut_match_params('1 pair', {"pair": 'Sum', "return": 'Of[Either[T.Any, T.Any], T.Any]'})  #954 (line in Coconut source)
    def sumToEither(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #951 (line in Coconut source)
        """
    sumToEither :: Sum (Of a) (Of b) r -> Of (Either a b) r
    """  #951 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #951 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #951 (line in Coconut source)

        if TYPE_CHECKING:  #951 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #951 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #951 (line in Coconut source)
        if not _coconut_match_check_16:  #956 (line in Coconut source)
            if TYPE_CHECKING:  #956 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #956 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #956 (line in Coconut source)
                x = _coconut_sentinel  #956 (line in Coconut source)
                rest = _coconut_sentinel  #956 (line in Coconut source)
            if _coconut_match_args_len == 1:  #956 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[0]  #956 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_117, InL):  #956 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_fields(_coconut_match_temp_117, InL, 'InL', 1)  # type: _coconut_matched_fields  #956 (line in Coconut source)
                    if _coconut_match_temp_118 is not None:  #956 (line in Coconut source)
                        _coconut_match_temp_119 = _coconut_match_temp_118[0]  #956 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_119, Of):  #956 (line in Coconut source)
                            _coconut_match_temp_120 = _coconut_match_fields(_coconut_match_temp_119, Of, 'Of', 2)  # type: _coconut_matched_fields  #956 (line in Coconut source)
                            if _coconut_match_temp_120 is not None:  #956 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_120[0]  #956 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_120[1]  #956 (line in Coconut source)
                                if not _coconut_match_kwargs:  #956 (line in Coconut source)
                                    _coconut_match_check_16 = True  #956 (line in Coconut source)
            if _coconut_match_check_16:  #956 (line in Coconut source)
                x = _coconut_match_set_name_x  #956 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #956 (line in Coconut source)

                return _coconut_tail_call_of(Of)(Left(x), rest)  #956 (line in Coconut source)

        if not _coconut_match_check_16:  #957 (line in Coconut source)
            if TYPE_CHECKING:  #957 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #957 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #957 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #957 (line in Coconut source)
                x = _coconut_sentinel  #957 (line in Coconut source)
                rest = _coconut_sentinel  #957 (line in Coconut source)
            if _coconut_match_args_len == 1:  #957 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[0]  #957 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_121, InR):  #957 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_fields(_coconut_match_temp_121, InR, 'InR', 1)  # type: _coconut_matched_fields  #957 (line in Coconut source)
                    if _coconut_match_temp_122 is not None:  #957 (line in Coconut source)
                        _coconut_match_temp_123 = _coconut_match_temp_122[0]  #957 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_123, Of):  #957 (line in Coconut source)
                            _coconut_match_temp_124 = _coconut_match_fields(_coconut_match_temp_123, Of, 'Of', 2)  # type: _coconut_matched_fields  #957 (line in Coconut source)
                            if _coconut_match_temp_124 is not None:  #957 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_124[0]  #957 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_124[1]  #957 (line in Coconut source)
                                if not _coconut_match_kwargs:  #957 (line in Coconut source)
                                    _coconut_match_check_16 = True  #957 (line in Coconut source)
            if _coconut_match_check_16:  #957 (line in Coconut source)
                x = _coconut_match_set_name_x  #957 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #957 (line in Coconut source)

                return _coconut_tail_call_of(Of)(Right(x), rest)  #957 (line in Coconut source)



        if _coconut_match_check_16 is False:  #951 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sumToEither:', _coconut_match_args, _coconut_match_kwargs)  #951 (line in Coconut source)




@_coconut_tco  #960 (line in Coconut source)
def composeToSum(pair: Compose) -> Sum:  #960 (line in Coconut source)
    """
    composeToSum :: Compose (Of Bool) f r -> Sum f f r
    """  #963 (line in Coconut source)
    return _coconut_tail_call_of(_side)(pair.getCompose.elem, pair.getCompose.rest)  #964 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composeToSum)  #960 (line in Coconut source)


if TYPE_CHECKING:  #967 (line in Coconut source)
    @_coconut_tco  #967 (line in Coconut source)
    def sumToCompose(side: Sum) -> Compose:  #967 (line in Coconut source)
        """
    sumToCompose :: Sum f f r -> Compose (Of Bool) f r
    """  #967 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #967 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_8(side: Sum) -> None:  #967 (line in Coconut source)
        if _coconut.isinstance(side, _coconut.unhandled_data_type(InL, 1)[0] or InL) or _coconut.isinstance(side, _coconut.unhandled_data_type(InR, 1)[0] or InR):  #967 (line in Coconut source)
            pass  #967 (line in Coconut source)
        else:  #967 (line in Coconut source)
            _coconut.match_must_be_total(side)  #967 (line in Coconut source)

else:  #967 (line in Coconut source)
    @_coconut_tco  #967 (line in Coconut source)
    @_coconut_match_params('1 side', {"side": 'Sum', "return": 'Compose'})  #970 (line in Coconut source)
    def sumToCompose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #967 (line in Coconut source)
        """
    sumToCompose :: Sum f f r -> Compose (Of Bool) f r
    """  #967 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #967 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #967 (line in Coconut source)

        if TYPE_CHECKING:  #967 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #967 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #967 (line in Coconut source)
        if not _coconut_match_check_17:  #972 (line in Coconut source)
            if TYPE_CHECKING:  #972 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_sentinel  #972 (line in Coconut source)
                layer = _coconut_sentinel  #972 (line in Coconut source)
            if _coconut_match_args_len == 1:  #972 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[0]  #972 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_125, InL):  #972 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_fields(_coconut_match_temp_125, InL, 'InL', 1)  # type: _coconut_matched_fields  #972 (line in Coconut source)
                    if _coconut_match_temp_126 is not None:  #972 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_126[0]  #972 (line in Coconut source)
                        if not _coconut_match_kwargs:  #972 (line in Coconut source)
                            _coconut_match_check_17 = True  #972 (line in Coconut source)
            if _coconut_match_check_17:  #972 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #972 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(Of(False, layer))  #972 (line in Coconut source)

        if not _coconut_match_check_17:  #973 (line in Coconut source)
            if TYPE_CHECKING:  #973 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #973 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_sentinel  #973 (line in Coconut source)
                layer = _coconut_sentinel  #973 (line in Coconut source)
            if _coconut_match_args_len == 1:  #973 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[0]  #973 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_127, InR):  #973 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_fields(_coconut_match_temp_127, InR, 'InR', 1)  # type: _coconut_matched_fields  #973 (line in Coconut source)
                    if _coconut_match_temp_128 is not None:  #973 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_128[0]  #973 (line in Coconut source)
                        if not _coconut_match_kwargs:  #973 (line in Coconut source)
                            _coconut_match_check_17 = True  #973 (line in Coconut source)
            if _coconut_match_check_17:  #973 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #973 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(Of(True, layer))  #973 (line in Coconut source)



        if _coconut_match_check_17 is False:  #967 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sumToCompose:', _coconut_match_args, _coconut_match_kwargs)  #967 (line in Coconut source)




@_coconut_tco  #976 (line in Coconut source)
def partitionEithers(stream: T.Any) -> _Any:  #976 (line in Coconut source)
    """
    partitionEithers :: Monad m => Stream (Of (Either a b)) m r -> Stream (Of a) (Stream (Of b) m) r
    -- a stream of what's in the Lefts, over one of what's in the Rights:
    --  S.partitionEithers(xs) |> S.toList |> S.toList
    """  #981 (line in Coconut source)
    return _coconut_tail_call_of(separate)(maps(eitherToSum, stream))  #982 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionEithers)  #976 (line in Coconut source)


@_coconut_tco  #985 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #985 (line in Coconut source)
    """
    partition :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) (Stream (Of a) m) r
    -- a stream of the elements that pred is true of, over one of the rest
    """  #989 (line in Coconut source)
    return _coconut_tail_call_of(separate)(maps(_coconut_partial(distinguish, _coconut_base_compose(pred, ((_coconut.operator.not_), 0, False))), stream))  #990 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #985 (line in Coconut source)


@_coconut_tco  #993 (line in Coconut source)
def unzip(stream: T.Any) -> _Any:  #993 (line in Coconut source)
    """
    unzip :: Monad m => Stream (Of (a, b)) m r -> Stream (Of a) (Stream (Of b) m) r
    """  #996 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(lambda layer: _step(layer.elem[0], Effect(_step(layer.elem[1], Return(layer.rest)))), stream)  #997 (line in Coconut source)


# Several streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #993 (line in Coconut source)


@_coconut_tco  #1003 (line in Coconut source)
def zipWith3(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any, zs: T.Any) -> _Any:  #1003 (line in Coconut source)
    """
    zipWith3 :: Monad m => (a -> b -> c -> d) -> Stream (Of a) m r -> Stream (Of b) m r -> Stream (Of c) m r -> Stream (Of d) m r
    """  #1006 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)(lambda both, z: func(both[0], both[1], z), zip(xs, ys), zs)  #1007 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #1003 (line in Coconut source)


@_coconut_tco  #1010 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> _Any:  #1010 (line in Coconut source)
    """
    zipWith :: Monad m => (a -> b -> c) -> Stream (Of a) m r -> Stream (Of b) m r -> Stream (Of c) m r
    -- as long as the shorter one, whose result it has
    """  #1014 (line in Coconut source)
    return _coconut_tail_call_of(zipsWith_)(lambda after, x, y: Of(func(x.elem, y.elem), after(x.rest, y.rest)), xs, ys)  #1015 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #1010 (line in Coconut source)


@_coconut_tco  #1018 (line in Coconut source)
def zip(xs: T.Any, ys: T.Any) -> _Any:  #1018 (line in Coconut source)
    """
    zip :: Monad m => Stream (Of a) m r -> Stream (Of b) m r -> Stream (Of (a, b)) m r
    """  #1021 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)(lambda x, y: (x, y), xs, ys)  #1022 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #1018 (line in Coconut source)


@_coconut_tco  #1025 (line in Coconut source)
def zip3(xs: T.Any, ys: T.Any, zs: T.Any) -> _Any:  #1025 (line in Coconut source)
    """
    zip3 :: Monad m => Stream (Of a) m r -> Stream (Of b) m r -> Stream (Of c) m r -> Stream (Of (a, b, c)) m r
    """  #1028 (line in Coconut source)
    return _coconut_tail_call_of(zipWith3)(lambda x, y, z: (x, y, z), xs, ys, zs)  #1029 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #1025 (line in Coconut source)


@_coconut_tco  #1032 (line in Coconut source)
def mergeBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: T.Any, ys: T.Any) -> _Any:  #1032 (line in Coconut source)
    """
    mergeBy :: Monad m => (a -> a -> Ordering) -> Stream (Of a) m r -> Stream (Of a) m s -> Stream (Of a) m (r, s)
    -- the elements of two streams that are in order, in order, with the
    --  results of both
    """  #1037 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _merge_first(cmp, expose(xs), ys))  #1038 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeBy)  #1032 (line in Coconut source)


if TYPE_CHECKING:  #1041 (line in Coconut source)
    @_coconut_tco  #1041 (line in Coconut source)
    def _merge_first(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: _Any, ys: _Any) -> _Any:  #1041 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1041 (line in Coconut source)
else:  #1041 (line in Coconut source)
    @_coconut_tco  #1041 (line in Coconut source)
    @_coconut_match_params('0 cmp, xs, ys', {"cmp": '_coconut.typing.Callable[[T.Any, T.Any], Ordering]', "xs": '_Any', "ys": '_Any', "return": '_Any'})  #1042 (line in Coconut source)
    def _merge_first(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1041 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #1041 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1041 (line in Coconut source)

        if TYPE_CHECKING:  #1041 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1041 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1041 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1041 (line in Coconut source)
        if not _coconut_match_check_18:  #1043 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1043 (line in Coconut source)
            if TYPE_CHECKING:  #1043 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_sentinel  #1043 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #1043 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #1043 (line in Coconut source)
                cmp = _coconut_sentinel  #1043 (line in Coconut source)
                xs = _coconut_sentinel  #1043 (line in Coconut source)
                ys = _coconut_sentinel  #1043 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("cmp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #1043 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cmp")  #1043 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #1043 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #1043 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_130, Step):  #1043 (line in Coconut source)
                    _coconut_match_set_name_cmp = _coconut_match_temp_129  #1043 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_130  #1043 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_fields(_coconut_match_temp_130, Step, 'Step', 1)  # type: _coconut_matched_fields  #1043 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_131  #1043 (line in Coconut source)
                    if _coconut_match_temp_132 is not None:  #1043 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1043 (line in Coconut source)
                            _coconut_match_check_18 = True  #1043 (line in Coconut source)
            if _coconut_match_check_18:  #1043 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1043 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1043 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #1043 (line in Coconut source)

                return _coconut_tail_call_of(_merge_second)(cmp, xs, expose(ys))  #1043 (line in Coconut source)

        if not _coconut_match_check_18:  #1044 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1044 (line in Coconut source)
            if TYPE_CHECKING:  #1044 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1044 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_sentinel  #1044 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #1044 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #1044 (line in Coconut source)
                cmp = _coconut_sentinel  #1044 (line in Coconut source)
                m = _coconut_sentinel  #1044 (line in Coconut source)
                ys = _coconut_sentinel  #1044 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("cmp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #1044 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #1044 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[1]  #1044 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #1044 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_133, Effect):  #1044 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_fields(_coconut_match_temp_133, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1044 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_134  #1044 (line in Coconut source)
                    if _coconut_match_temp_135 is not None:  #1044 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_135[0]  #1044 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1044 (line in Coconut source)
                            _coconut_match_check_18 = True  #1044 (line in Coconut source)
            if _coconut_match_check_18:  #1044 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1044 (line in Coconut source)
                m = _coconut_match_set_name_m  #1044 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #1044 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_complex_partial(mergeBy, {0: cmp, 2: ys}, 3, ()), m))  #1044 (line in Coconut source)

        if not _coconut_match_check_18:  #1045 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1045 (line in Coconut source)
            if TYPE_CHECKING:  #1045 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1045 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #1045 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #1045 (line in Coconut source)
                done = _coconut_sentinel  #1045 (line in Coconut source)
                ys = _coconut_sentinel  #1045 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #1045 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #1045 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #1045 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_136  #1045 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_137  #1045 (line in Coconut source)
                if not _coconut_match_kwargs:  #1045 (line in Coconut source)
                    _coconut_match_check_18 = True  #1045 (line in Coconut source)
            if _coconut_match_check_18:  #1045 (line in Coconut source)
                done = _coconut_match_set_name_done  #1045 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #1045 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda s: (T.cast(T.Any, done).result, s), asStream(ys))  #1045 (line in Coconut source)



        if _coconut_match_check_18 is False:  #1041 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge_first:', _coconut_match_args, _coconut_match_kwargs)  #1041 (line in Coconut source)




if TYPE_CHECKING:  #1048 (line in Coconut source)
    @_coconut_tco  #1048 (line in Coconut source)
    def _merge_second(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: _Any, ys: _Any) -> _Any:  #1048 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1048 (line in Coconut source)
else:  #1048 (line in Coconut source)
    @_coconut_tco  #1048 (line in Coconut source)
    @_coconut_match_params('0 cmp, xs, ys', {"cmp": '_coconut.typing.Callable[[T.Any, T.Any], Ordering]', "xs": '_Any', "ys": '_Any', "return": '_Any'})  #1049 (line in Coconut source)
    def _merge_second(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1048 (line in Coconut source)

        _coconut_match_check_19 = False  # type: _coconut.bool  #1048 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1048 (line in Coconut source)

        if TYPE_CHECKING:  #1048 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1048 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1048 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1048 (line in Coconut source)
        if not _coconut_match_check_19:  #1050 (line in Coconut source)
            if TYPE_CHECKING:  #1050 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_sentinel  #1050 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #1050 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1050 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1050 (line in Coconut source)
                _coconut_match_set_name_later = _coconut_sentinel  #1050 (line in Coconut source)
                cmp = _coconut_sentinel  #1050 (line in Coconut source)
                xs = _coconut_sentinel  #1050 (line in Coconut source)
                x = _coconut_sentinel  #1050 (line in Coconut source)
                y = _coconut_sentinel  #1050 (line in Coconut source)
                later = _coconut_sentinel  #1050 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("cmp" not in _coconut_match_kwargs) and ("xs" not in _coconut_match_kwargs):  #1050 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #1050 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[1]  #1050 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[1]  #1050 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[2]  #1050 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_138, Step)) and (_coconut.isinstance(_coconut_match_temp_139, Step)):  #1050 (line in Coconut source)
                    _coconut_match_temp_140 = _coconut_match_fields(_coconut_match_temp_138, Step, 'Step', 1)  # type: _coconut_matched_fields  #1050 (line in Coconut source)
                    _coconut_match_temp_141 = _coconut_match_fields(_coconut_match_temp_139, Step, 'Step', 1)  # type: _coconut_matched_fields  #1050 (line in Coconut source)
                    if (_coconut_match_temp_140 is not None) and (_coconut_match_temp_141 is not None):  #1050 (line in Coconut source)
                        _coconut_match_temp_142 = _coconut_match_temp_140[0]  #1050 (line in Coconut source)
                        _coconut_match_temp_143 = _coconut_match_temp_141[0]  #1050 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_142, Of)) and (_coconut.isinstance(_coconut_match_temp_143, Of)):  #1050 (line in Coconut source)
                            _coconut_match_temp_144 = _coconut_match_fields(_coconut_match_temp_142, Of, 'Of', 2)  # type: _coconut_matched_fields  #1050 (line in Coconut source)
                            _coconut_match_temp_145 = _coconut_match_fields(_coconut_match_temp_143, Of, 'Of', 2)  # type: _coconut_matched_fields  #1050 (line in Coconut source)
                            if (_coconut_match_temp_144 is not None) and (_coconut_match_temp_145 is not None):  #1050 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_144[0]  #1050 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_145[0]  #1050 (line in Coconut source)
                                _coconut_match_set_name_later = _coconut_match_temp_145[1]  #1050 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1050 (line in Coconut source)
                                    _coconut_match_check_19 = True  #1050 (line in Coconut source)
            if _coconut_match_check_19:  #1050 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1050 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1050 (line in Coconut source)
                x = _coconut_match_set_name_x  #1050 (line in Coconut source)
                y = _coconut_match_set_name_y  #1050 (line in Coconut source)
                later = _coconut_match_set_name_later  #1050 (line in Coconut source)
                if cmp(x, y) == GT():  #1050 (line in Coconut source)

                    return _coconut_tail_call_of(_step)(y, mergeBy(cmp, xs, later))  #1050 (line in Coconut source)
                else:  #1050 (line in Coconut source)
                    _coconut_match_check_19 = False  #1050 (line in Coconut source)

        if not _coconut_match_check_19:  #1051 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1051 (line in Coconut source)
            if TYPE_CHECKING:  #1051 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1051 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_sentinel  #1051 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1051 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #1051 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #1051 (line in Coconut source)
                cmp = _coconut_sentinel  #1051 (line in Coconut source)
                x = _coconut_sentinel  #1051 (line in Coconut source)
                rest = _coconut_sentinel  #1051 (line in Coconut source)
                ys = _coconut_sentinel  #1051 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("cmp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #1051 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #1051 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[1]  #1051 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #1051 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_146, Step)) and (_coconut.isinstance(_coconut_match_temp_147, Step)):  #1051 (line in Coconut source)
                    _coconut_match_temp_148 = _coconut_match_fields(_coconut_match_temp_146, Step, 'Step', 1)  # type: _coconut_matched_fields  #1051 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_147  #1051 (line in Coconut source)
                    _coconut_match_temp_149 = _coconut_match_fields(_coconut_match_temp_147, Step, 'Step', 1)  # type: _coconut_matched_fields  #1051 (line in Coconut source)
                    if (_coconut_match_temp_148 is not None) and (_coconut_match_temp_149 is not None):  #1051 (line in Coconut source)
                        _coconut_match_temp_150 = _coconut_match_temp_148[0]  #1051 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_150, Of):  #1051 (line in Coconut source)
                            _coconut_match_temp_151 = _coconut_match_fields(_coconut_match_temp_150, Of, 'Of', 2)  # type: _coconut_matched_fields  #1051 (line in Coconut source)
                            if _coconut_match_temp_151 is not None:  #1051 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_151[0]  #1051 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_151[1]  #1051 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1051 (line in Coconut source)
                                    _coconut_match_check_19 = True  #1051 (line in Coconut source)
            if _coconut_match_check_19:  #1051 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1051 (line in Coconut source)
                x = _coconut_match_set_name_x  #1051 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1051 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #1051 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, mergeBy(cmp, rest, ys))  #1051 (line in Coconut source)

        if not _coconut_match_check_19:  #1052 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1052 (line in Coconut source)
            if TYPE_CHECKING:  #1052 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1052 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_sentinel  #1052 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #1052 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #1052 (line in Coconut source)
                cmp = _coconut_sentinel  #1052 (line in Coconut source)
                xs = _coconut_sentinel  #1052 (line in Coconut source)
                m = _coconut_sentinel  #1052 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("cmp" not in _coconut_match_kwargs) and ("xs" not in _coconut_match_kwargs):  #1052 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #1052 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[1]  #1052 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[2]  #1052 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_152, Effect):  #1052 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_fields(_coconut_match_temp_152, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1052 (line in Coconut source)
                    if _coconut_match_temp_153 is not None:  #1052 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_153[0]  #1052 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1052 (line in Coconut source)
                            _coconut_match_check_19 = True  #1052 (line in Coconut source)
            if _coconut_match_check_19:  #1052 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1052 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1052 (line in Coconut source)
                m = _coconut_match_set_name_m  #1052 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_partial(mergeBy, cmp, xs), m))  #1052 (line in Coconut source)

        if not _coconut_match_check_19:  #1053 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1053 (line in Coconut source)
            if TYPE_CHECKING:  #1053 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1053 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #1053 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #1053 (line in Coconut source)
                xs = _coconut_sentinel  #1053 (line in Coconut source)
                done = _coconut_sentinel  #1053 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #1053 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #1053 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #1053 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_154  #1053 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_155  #1053 (line in Coconut source)
                if not _coconut_match_kwargs:  #1053 (line in Coconut source)
                    _coconut_match_check_19 = True  #1053 (line in Coconut source)
            if _coconut_match_check_19:  #1053 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1053 (line in Coconut source)
                done = _coconut_match_set_name_done  #1053 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda r: (r, T.cast(T.Any, done).result), xs)  #1053 (line in Coconut source)



        if _coconut_match_check_19 is False:  #1048 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge_second:', _coconut_match_args, _coconut_match_kwargs)  #1048 (line in Coconut source)




@_coconut_tco  #1056 (line in Coconut source)
def mergeOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any, ys: T.Any) -> _Any:  #1056 (line in Coconut source)
    """
    mergeOn :: (Monad m, Ord b) => (a -> b) -> Stream (Of a) m r -> Stream (Of a) m s -> Stream (Of a) m (r, s)
    """  #1059 (line in Coconut source)
    return _coconut_tail_call_of(mergeBy)(lambda x, y: compare(key(x), key(y)), xs, ys)  #1060 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeOn)  #1056 (line in Coconut source)


@_coconut_tco  #1063 (line in Coconut source)
def merge(xs: T.Any, ys: T.Any) -> _Any:  #1063 (line in Coconut source)
    """
    merge :: (Monad m, Ord a) => Stream (Of a) m r -> Stream (Of a) m s -> Stream (Of a) m (r, s)
    """  #1066 (line in Coconut source)
    return _coconut_tail_call_of(mergeBy)(compare, xs, ys)  #1067 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #1063 (line in Coconut source)


@_coconut_tco  #1073 (line in Coconut source)
def _folding(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], done: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, stream: T.Any) -> T.Any:  #1073 (line in Coconut source)
    while True:  #1073 (line in Coconut source)
        _coconut_case_match_to_4 = expose(stream)  #1074 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #1075 (line in Coconut source)
        if TYPE_CHECKING:  #1075 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #1075 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #1075 (line in Coconut source)
            r = _coconut_sentinel  #1075 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Return):  #1075 (line in Coconut source)
            _coconut_match_temp_156 = _coconut_match_fields(_coconut_case_match_to_4, Return, 'Return', 1)  # type: _coconut_matched_fields  #1075 (line in Coconut source)
            if _coconut_match_temp_156 is not None:  #1075 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_156[0]  #1075 (line in Coconut source)
                _coconut_case_match_check_4 = True  #1075 (line in Coconut source)
        if _coconut_case_match_check_4:  #1075 (line in Coconut source)
            r = _coconut_match_set_name_r  #1075 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #1075 (line in Coconut source)
            return _coconut_tail_call_of(pure)(done(acc, r))  #1076 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #1077 (line in Coconut source)
            if TYPE_CHECKING:  #1077 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1077 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1077 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #1077 (line in Coconut source)
                x = _coconut_sentinel  #1077 (line in Coconut source)
                rest = _coconut_sentinel  #1077 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Step):  #1077 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_fields(_coconut_case_match_to_4, Step, 'Step', 1)  # type: _coconut_matched_fields  #1077 (line in Coconut source)
                if _coconut_match_temp_157 is not None:  #1077 (line in Coconut source)
                    _coconut_match_temp_158 = _coconut_match_temp_157[0]  #1077 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_158, Of):  #1077 (line in Coconut source)
                        _coconut_match_temp_159 = _coconut_match_fields(_coconut_match_temp_158, Of, 'Of', 2)  # type: _coconut_matched_fields  #1077 (line in Coconut source)
                        if _coconut_match_temp_159 is not None:  #1077 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_159[0]  #1077 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_159[1]  #1077 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #1077 (line in Coconut source)
            if _coconut_case_match_check_4:  #1077 (line in Coconut source)
                x = _coconut_match_set_name_x  #1077 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1077 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #1077 (line in Coconut source)
                try:  #1078 (line in Coconut source)
                    _coconut_tre_check_0 = _folding is _coconut_recursive_func_1  #1078 (line in Coconut source)
                except _coconut.NameError:  #1078 (line in Coconut source)
                    _coconut_tre_check_0 = False  #1078 (line in Coconut source)
                if _coconut_tre_check_0:  #1078 (line in Coconut source)
                    (step, done, acc, stream,) = (step, done, step(acc, x), rest,)  #1078 (line in Coconut source)
                    continue  #1078 (line in Coconut source)
                else:  #1078 (line in Coconut source)
                    return _coconut_tail_call_of(_folding)(step, done, step(acc, x), rest)  #1078 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #1079 (line in Coconut source)
            if TYPE_CHECKING:  #1079 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1079 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #1079 (line in Coconut source)
                m = _coconut_sentinel  #1079 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Effect):  #1079 (line in Coconut source)
                _coconut_match_temp_160 = _coconut_match_fields(_coconut_case_match_to_4, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1079 (line in Coconut source)
                if _coconut_match_temp_160 is not None:  #1079 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_160[0]  #1079 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #1079 (line in Coconut source)
            if _coconut_case_match_check_4:  #1079 (line in Coconut source)
                m = _coconut_match_set_name_m  #1079 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #1079 (line in Coconut source)
                return _coconut_tail_call_of(onwards)(m, _coconut_partial(_folding, step, done, acc))  #1080 (line in Coconut source)


        if _coconut_case_match_check_4 is False:  #1074 (line in Coconut source)
            if TYPE_CHECKING:  #1074 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1074 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1074 (line in Coconut source)
                    _coconut.match_already_handled()  #1074 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1074 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #1074 (line in Coconut source)
                    _coconut_exhaustiveness_field_7 = _coconut.fields_of(Step)(_coconut_case_match_to_4)[0]  #1074 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_7, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1074 (line in Coconut source)
                        _coconut.match_already_handled()  #1074 (line in Coconut source)
                    else:  #1074 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_7)  #1074 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_7)  #1074 (line in Coconut source)
                else:  #1074 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #1074 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #1074 (line in Coconut source)
        return None  #1073 (line in Coconut source)
_coconut_recursive_func_1 = _folding  #1073 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folding)  #1073 (line in Coconut source)


@_coconut_tco  #1083 (line in Coconut source)
def fold(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #1083 (line in Coconut source)
    """
    fold :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Stream (Of a) m r -> m (Of b r)
    """  #1086 (line in Coconut source)
    return _coconut_tail_call_of(_folding)(step, lambda acc, r: Of(done(acc), r), begin, stream)  #1087 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #1083 (line in Coconut source)


@_coconut_tco  #1090 (line in Coconut source)
def fold_(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #1090 (line in Coconut source)
    """
    fold_ :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Stream (Of a) m r -> m b
    """  #1093 (line in Coconut source)
    return _coconut_tail_call_of(_folding)(step, lambda acc, _: done(acc), begin, stream)  #1094 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold_)  #1090 (line in Coconut source)


@_coconut_tco  #1097 (line in Coconut source)
def _foldingM(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], done: _coconut.typing.Callable[[T.Any, T.Any], T.Any], stream: T.Any, acc: T.Any) -> T.Any:  #1097 (line in Coconut source)
    _coconut_case_match_to_5 = expose(stream)  #1098 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1099 (line in Coconut source)
    if TYPE_CHECKING:  #1099 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1099 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #1099 (line in Coconut source)
        r = _coconut_sentinel  #1099 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Return):  #1099 (line in Coconut source)
        _coconut_match_temp_161 = _coconut_match_fields(_coconut_case_match_to_5, Return, 'Return', 1)  # type: _coconut_matched_fields  #1099 (line in Coconut source)
        if _coconut_match_temp_161 is not None:  #1099 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_161[0]  #1099 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1099 (line in Coconut source)
    if _coconut_case_match_check_5:  #1099 (line in Coconut source)
        r = _coconut_match_set_name_r  #1099 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1099 (line in Coconut source)
        return _coconut_tail_call_of(done)(acc, r)  #1100 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1101 (line in Coconut source)
        if TYPE_CHECKING:  #1101 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1101 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1101 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #1101 (line in Coconut source)
            x = _coconut_sentinel  #1101 (line in Coconut source)
            rest = _coconut_sentinel  #1101 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Step):  #1101 (line in Coconut source)
            _coconut_match_temp_162 = _coconut_match_fields(_coconut_case_match_to_5, Step, 'Step', 1)  # type: _coconut_matched_fields  #1101 (line in Coconut source)
            if _coconut_match_temp_162 is not None:  #1101 (line in Coconut source)
                _coconut_match_temp_163 = _coconut_match_temp_162[0]  #1101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_163, Of):  #1101 (line in Coconut source)
                    _coconut_match_temp_164 = _coconut_match_fields(_coconut_match_temp_163, Of, 'Of', 2)  # type: _coconut_matched_fields  #1101 (line in Coconut source)
                    if _coconut_match_temp_164 is not None:  #1101 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_164[0]  #1101 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_164[1]  #1101 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #1101 (line in Coconut source)
        if _coconut_case_match_check_5:  #1101 (line in Coconut source)
            x = _coconut_match_set_name_x  #1101 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #1101 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1101 (line in Coconut source)
            return _coconut_tail_call_of((bind))(step(acc, x), _coconut_partial(_foldingM, step, done, rest))  #1102 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1103 (line in Coconut source)
        if TYPE_CHECKING:  #1103 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1103 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #1103 (line in Coconut source)
            m = _coconut_sentinel  #1103 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Effect):  #1103 (line in Coconut source)
            _coconut_match_temp_165 = _coconut_match_fields(_coconut_case_match_to_5, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1103 (line in Coconut source)
            if _coconut_match_temp_165 is not None:  #1103 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_165[0]  #1103 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1103 (line in Coconut source)
        if _coconut_case_match_check_5:  #1103 (line in Coconut source)
            m = _coconut_match_set_name_m  #1103 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1103 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, _coconut_complex_partial(_foldingM, {0: step, 1: done, 3: acc}, 4, ()))  #1104 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #1098 (line in Coconut source)
        if TYPE_CHECKING:  #1098 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1098 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1098 (line in Coconut source)
                _coconut.match_already_handled()  #1098 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1098 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1098 (line in Coconut source)
                _coconut_exhaustiveness_field_8 = _coconut.fields_of(Step)(_coconut_case_match_to_5)[0]  #1098 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_8, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1098 (line in Coconut source)
                    _coconut.match_already_handled()  #1098 (line in Coconut source)
                else:  #1098 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_8)  #1098 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_8)  #1098 (line in Coconut source)
            else:  #1098 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1098 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1098 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldingM)  #1097 (line in Coconut source)


@_coconut_tco  #1107 (line in Coconut source)
def foldM(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #1107 (line in Coconut source)
    """
    foldM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Stream (Of a) m r -> m (Of b r)
    """  #1110 (line in Coconut source)
    return _coconut_tail_call_of((bind))(begin, _coconut_lambda_partial(_foldingM, step, lambda acc, r: fmap(_coconut_complex_partial(Of, {1: r}, 2, ()), done(acc)), stream))  #1111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #1107 (line in Coconut source)


@_coconut_tco  #1114 (line in Coconut source)
def foldM_(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], begin: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #1114 (line in Coconut source)
    """
    foldM_ :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Stream (Of a) m r -> m b
    """  #1117 (line in Coconut source)
    return _coconut_tail_call_of((bind))(begin, _coconut_lambda_partial(_foldingM, step, lambda acc, _: done(acc), stream))  #1118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM_)  #1114 (line in Coconut source)


@_coconut_tco  #1121 (line in Coconut source)
def foldrM(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], stream: T.Any) -> T.Any:  #1121 (line in Coconut source)
    """
    foldrM :: Monad m => (a -> m r -> m r) -> Stream (Of a) m r -> m r
    """  #1124 (line in Coconut source)
    _coconut_case_match_to_6 = expose(stream)  #1125 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #1126 (line in Coconut source)
    if TYPE_CHECKING:  #1126 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #1126 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #1126 (line in Coconut source)
        r = _coconut_sentinel  #1126 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Return):  #1126 (line in Coconut source)
        _coconut_match_temp_166 = _coconut_match_fields(_coconut_case_match_to_6, Return, 'Return', 1)  # type: _coconut_matched_fields  #1126 (line in Coconut source)
        if _coconut_match_temp_166 is not None:  #1126 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_166[0]  #1126 (line in Coconut source)
            _coconut_case_match_check_6 = True  #1126 (line in Coconut source)
    if _coconut_case_match_check_6:  #1126 (line in Coconut source)
        r = _coconut_match_set_name_r  #1126 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #1126 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #1127 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1128 (line in Coconut source)
        if TYPE_CHECKING:  #1128 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1128 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1128 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #1128 (line in Coconut source)
            x = _coconut_sentinel  #1128 (line in Coconut source)
            rest = _coconut_sentinel  #1128 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Step):  #1128 (line in Coconut source)
            _coconut_match_temp_167 = _coconut_match_fields(_coconut_case_match_to_6, Step, 'Step', 1)  # type: _coconut_matched_fields  #1128 (line in Coconut source)
            if _coconut_match_temp_167 is not None:  #1128 (line in Coconut source)
                _coconut_match_temp_168 = _coconut_match_temp_167[0]  #1128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_168, Of):  #1128 (line in Coconut source)
                    _coconut_match_temp_169 = _coconut_match_fields(_coconut_match_temp_168, Of, 'Of', 2)  # type: _coconut_matched_fields  #1128 (line in Coconut source)
                    if _coconut_match_temp_169 is not None:  #1128 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_169[0]  #1128 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_169[1]  #1128 (line in Coconut source)
                        _coconut_case_match_check_6 = True  #1128 (line in Coconut source)
        if _coconut_case_match_check_6:  #1128 (line in Coconut source)
            x = _coconut_match_set_name_x  #1128 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #1128 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1128 (line in Coconut source)
            return _coconut_tail_call_of(step)(x, foldrM(step, rest))  #1129 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1130 (line in Coconut source)
        if TYPE_CHECKING:  #1130 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1130 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #1130 (line in Coconut source)
            m = _coconut_sentinel  #1130 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Effect):  #1130 (line in Coconut source)
            _coconut_match_temp_170 = _coconut_match_fields(_coconut_case_match_to_6, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1130 (line in Coconut source)
            if _coconut_match_temp_170 is not None:  #1130 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_170[0]  #1130 (line in Coconut source)
                _coconut_case_match_check_6 = True  #1130 (line in Coconut source)
        if _coconut_case_match_check_6:  #1130 (line in Coconut source)
            m = _coconut_match_set_name_m  #1130 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1130 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, _coconut_partial(foldrM, step))  #1131 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #1125 (line in Coconut source)
        if TYPE_CHECKING:  #1125 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1125 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1125 (line in Coconut source)
                _coconut.match_already_handled()  #1125 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1125 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1125 (line in Coconut source)
                _coconut_exhaustiveness_field_9 = _coconut.fields_of(Step)(_coconut_case_match_to_6)[0]  #1125 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_9, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1125 (line in Coconut source)
                    _coconut.match_already_handled()  #1125 (line in Coconut source)
                else:  #1125 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_9)  #1125 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_9)  #1125 (line in Coconut source)
            else:  #1125 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #1125 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrM)  #1121 (line in Coconut source)


@_coconut_tco  #1134 (line in Coconut source)
def foldrT(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], stream: T.Any) -> T.Any:  #1134 (line in Coconut source)
    """
    foldrT :: (Monad m, MonadTrans t, Monad (t m)) => (a -> t m r -> t m r) -> Stream (Of a) m r -> t m r
    -- a stream as something else that yields, such as a Producer, for
    --  (x, rest) => yield_(x) >>> rest
    """  #1139 (line in Coconut source)
    _coconut_case_match_to_7 = expose(stream)  #1140 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #1141 (line in Coconut source)
    if TYPE_CHECKING:  #1141 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1141 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #1141 (line in Coconut source)
        r = _coconut_sentinel  #1141 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Return):  #1141 (line in Coconut source)
        _coconut_match_temp_171 = _coconut_match_fields(_coconut_case_match_to_7, Return, 'Return', 1)  # type: _coconut_matched_fields  #1141 (line in Coconut source)
        if _coconut_match_temp_171 is not None:  #1141 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_171[0]  #1141 (line in Coconut source)
            _coconut_case_match_check_7 = True  #1141 (line in Coconut source)
    if _coconut_case_match_check_7:  #1141 (line in Coconut source)
        r = _coconut_match_set_name_r  #1141 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #1141 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #1142 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #1143 (line in Coconut source)
        if TYPE_CHECKING:  #1143 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1143 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1143 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #1143 (line in Coconut source)
            x = _coconut_sentinel  #1143 (line in Coconut source)
            rest = _coconut_sentinel  #1143 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Step):  #1143 (line in Coconut source)
            _coconut_match_temp_172 = _coconut_match_fields(_coconut_case_match_to_7, Step, 'Step', 1)  # type: _coconut_matched_fields  #1143 (line in Coconut source)
            if _coconut_match_temp_172 is not None:  #1143 (line in Coconut source)
                _coconut_match_temp_173 = _coconut_match_temp_172[0]  #1143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_173, Of):  #1143 (line in Coconut source)
                    _coconut_match_temp_174 = _coconut_match_fields(_coconut_match_temp_173, Of, 'Of', 2)  # type: _coconut_matched_fields  #1143 (line in Coconut source)
                    if _coconut_match_temp_174 is not None:  #1143 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_174[0]  #1143 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_174[1]  #1143 (line in Coconut source)
                        _coconut_case_match_check_7 = True  #1143 (line in Coconut source)
        if _coconut_case_match_check_7:  #1143 (line in Coconut source)
            x = _coconut_match_set_name_x  #1143 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #1143 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1143 (line in Coconut source)
            return _coconut_tail_call_of(step)(x, foldrT(step, rest))  #1144 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #1145 (line in Coconut source)
        if TYPE_CHECKING:  #1145 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1145 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #1145 (line in Coconut source)
            m = _coconut_sentinel  #1145 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Effect):  #1145 (line in Coconut source)
            _coconut_match_temp_175 = _coconut_match_fields(_coconut_case_match_to_7, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1145 (line in Coconut source)
            if _coconut_match_temp_175 is not None:  #1145 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_175[0]  #1145 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1145 (line in Coconut source)
        if _coconut_case_match_check_7:  #1145 (line in Coconut source)
            m = _coconut_match_set_name_m  #1145 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1145 (line in Coconut source)
            return _coconut_tail_call_of((bind))(lift(m), _coconut_partial(foldrT, step))  #1146 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #1140 (line in Coconut source)
        if TYPE_CHECKING:  #1140 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1140 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1140 (line in Coconut source)
                _coconut.match_already_handled()  #1140 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1140 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #1140 (line in Coconut source)
                _coconut_exhaustiveness_field_10 = _coconut.fields_of(Step)(_coconut_case_match_to_7)[0]  #1140 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_10, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1140 (line in Coconut source)
                    _coconut.match_already_handled()  #1140 (line in Coconut source)
                else:  #1140 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_10)  #1140 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_10)  #1140 (line in Coconut source)
            else:  #1140 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #1140 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #1140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrT)  #1134 (line in Coconut source)


@_coconut_tco  #1149 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #1149 (line in Coconut source)
    """
    foldMap :: (Monad m, Monoid w) => (a -> w) -> Stream (Of a) m r -> m (Of w r)
    """  #1152 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda acc, x: mappend(acc, func(x)), mempty, ident, stream)  #1153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #1149 (line in Coconut source)


@_coconut_tco  #1156 (line in Coconut source)
def foldMap_(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #1156 (line in Coconut source)
    """
    foldMap_ :: (Monad m, Monoid w) => (a -> w) -> Stream (Of a) m r -> m w
    """  #1159 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(lambda acc, x: mappend(acc, func(x)), mempty, ident, stream)  #1160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap_)  #1156 (line in Coconut source)


@_coconut_tco  #1163 (line in Coconut source)
def mconcat(stream: T.Any) -> T.Any:  #1163 (line in Coconut source)
    """
    mconcat :: (Monad m, Monoid w) => Stream (Of w) m r -> m (Of w r)
    """  #1166 (line in Coconut source)
    return _coconut_tail_call_of(fold)(mappend, mempty, ident, stream)  #1167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #1163 (line in Coconut source)


@_coconut_tco  #1170 (line in Coconut source)
def mconcat_(stream: T.Any) -> T.Any:  #1170 (line in Coconut source)
    """
    mconcat_ :: (Monad m, Monoid w) => Stream (Of w) m r -> m w
    """  #1173 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(mappend, mempty, ident, stream)  #1174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat_)  #1170 (line in Coconut source)


@_coconut_tco  #1177 (line in Coconut source)
def sum(stream: T.Any) -> T.Any:  #1177 (line in Coconut source)
    """
    sum :: (Monad m, Num a) => Stream (Of a) m r -> m (Of a r)
    """  #1180 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.add), 0, ident, stream)  #1181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #1177 (line in Coconut source)


@_coconut_tco  #1184 (line in Coconut source)
def sum_(stream: T.Any) -> T.Any:  #1184 (line in Coconut source)
    """
    sum_ :: (Monad m, Num a) => Stream (Of a) m r -> m a
    """  #1187 (line in Coconut source)
    return _coconut_tail_call_of(fold_)((_coconut.operator.add), 0, ident, stream)  #1188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum_)  #1184 (line in Coconut source)


@_coconut_tco  #1191 (line in Coconut source)
def product(stream: T.Any) -> T.Any:  #1191 (line in Coconut source)
    """
    product :: (Monad m, Num a) => Stream (Of a) m r -> m (Of a r)
    """  #1194 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.mul), 1, ident, stream)  #1195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #1191 (line in Coconut source)


@_coconut_tco  #1198 (line in Coconut source)
def product_(stream: T.Any) -> T.Any:  #1198 (line in Coconut source)
    """
    product_ :: (Monad m, Num a) => Stream (Of a) m r -> m a
    """  #1201 (line in Coconut source)
    return _coconut_tail_call_of(fold_)((_coconut.operator.mul), 1, ident, stream)  #1202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product_)  #1198 (line in Coconut source)


@_coconut_tco  #1205 (line in Coconut source)
def length(stream: T.Any) -> T.Any:  #1205 (line in Coconut source)
    """
    length :: Monad m => Stream (Of a) m r -> m (Of Int r)
    """  #1208 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda n, _: n + 1, 0, ident, stream)  #1209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #1205 (line in Coconut source)


@_coconut_tco  #1212 (line in Coconut source)
def length_(stream: T.Any) -> T.Any:  #1212 (line in Coconut source)
    """
    length_ :: Monad m => Stream (Of a) m r -> m Int
    """  #1215 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(lambda n, _: n + 1, 0, ident, stream)  #1216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length_)  #1212 (line in Coconut source)


@_coconut_tco  #1219 (line in Coconut source)
def last(stream: T.Any) -> T.Any:  #1219 (line in Coconut source)
    """
    last :: Monad m => Stream (Of a) m r -> m (Of (Maybe a) r)
    """  #1222 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda _, x: Just(x), nothing, ident, stream)  #1223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #1219 (line in Coconut source)


@_coconut_tco  #1226 (line in Coconut source)
def last_(stream: T.Any) -> T.Any:  #1226 (line in Coconut source)
    """
    last_ :: Monad m => Stream (Of a) m r -> m (Maybe a)
    """  #1229 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(lambda _, x: Just(x), nothing, ident, stream)  #1230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last_)  #1226 (line in Coconut source)


@_coconut_tco  #1233 (line in Coconut source)
def maximum(stream: T.Any) -> T.Any:  #1233 (line in Coconut source)
    """
    maximum :: (Monad m, Ord a) => Stream (Of a) m r -> m (Of (Maybe a) r)
    """  #1236 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_lambda_partial(_choose, lambda x, y: y if y >= x else x), nothing, ident, stream)  #1237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #1233 (line in Coconut source)


@_coconut_tco  #1240 (line in Coconut source)
def maximum_(stream: T.Any) -> T.Any:  #1240 (line in Coconut source)
    """
    maximum_ :: (Monad m, Ord a) => Stream (Of a) m r -> m (Maybe a)
    """  #1243 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(_coconut_lambda_partial(_choose, lambda x, y: y if y >= x else x), nothing, ident, stream)  #1244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum_)  #1240 (line in Coconut source)


@_coconut_tco  #1247 (line in Coconut source)
def minimum(stream: T.Any) -> T.Any:  #1247 (line in Coconut source)
    """
    minimum :: (Monad m, Ord a) => Stream (Of a) m r -> m (Of (Maybe a) r)
    """  #1250 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_lambda_partial(_choose, lambda x, y: x if x <= y else y), nothing, ident, stream)  #1251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #1247 (line in Coconut source)


@_coconut_tco  #1254 (line in Coconut source)
def minimum_(stream: T.Any) -> T.Any:  #1254 (line in Coconut source)
    """
    minimum_ :: (Monad m, Ord a) => Stream (Of a) m r -> m (Maybe a)
    """  #1257 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(_coconut_lambda_partial(_choose, lambda x, y: x if x <= y else y), nothing, ident, stream)  #1258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum_)  #1254 (line in Coconut source)


@_coconut_tco  #1261 (line in Coconut source)
def toList(stream: T.Any) -> T.Any:  #1261 (line in Coconut source)
    """
    toList :: Monad m => Stream (Of a) m r -> m (Of [a] r)
    -- everything that a stream yields, at once
    """  #1265 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda acc, x: (x, acc), (), _in_order, stream)  #1266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #1261 (line in Coconut source)


@_coconut_tco  #1269 (line in Coconut source)
def toList_(stream: T.Any) -> T.Any:  #1269 (line in Coconut source)
    """
    toList_ :: Monad m => Stream (Of a) m r -> m [a]
    """  #1272 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(lambda acc, x: (x, acc), (), _in_order, stream)  #1273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList_)  #1269 (line in Coconut source)


if TYPE_CHECKING:  #1276 (line in Coconut source)
    @_coconut_tco  #1276 (line in Coconut source)
    def _choose(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], best: Maybe[T.Any], x: T.Any) -> Maybe[T.Any]:  #1276 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1276 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_9(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], best: Maybe[T.Any], x: T.Any) -> None:  #1276 (line in Coconut source)
        if _coconut.isinstance(best, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(best, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1276 (line in Coconut source)
            pass  #1276 (line in Coconut source)
        else:  #1276 (line in Coconut source)
            _coconut.match_must_be_total(best)  #1276 (line in Coconut source)

else:  #1276 (line in Coconut source)
    @_coconut_tco  #1276 (line in Coconut source)
    @_coconut_match_params('2 func, best, x', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "best": 'Maybe[T.Any]', "x": 'T.Any', "return": 'Maybe[T.Any]'})  #1277 (line in Coconut source)
    def _choose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1276 (line in Coconut source)

        _coconut_match_check_20 = False  # type: _coconut.bool  #1276 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1276 (line in Coconut source)

        if TYPE_CHECKING:  #1276 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1276 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1276 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1276 (line in Coconut source)
        if not _coconut_match_check_20:  #1278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1278 (line in Coconut source)
            if TYPE_CHECKING:  #1278 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #1278 (line in Coconut source)
                _coconut_match_set_name_best = _coconut_sentinel  #1278 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1278 (line in Coconut source)
                func = _coconut_sentinel  #1278 (line in Coconut source)
                best = _coconut_sentinel  #1278 (line in Coconut source)
                x = _coconut_sentinel  #1278 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #1278 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #1278 (line in Coconut source)
                _coconut_match_temp_176 = _coconut_match_args[1]  #1278 (line in Coconut source)
                _coconut_match_temp_177 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #1278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_176, Just):  #1278 (line in Coconut source)
                    _coconut_match_temp_178 = _coconut_match_fields(_coconut_match_temp_176, Just, 'Just', 1)  # type: _coconut_matched_fields  #1278 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_177  #1278 (line in Coconut source)
                    if _coconut_match_temp_178 is not None:  #1278 (line in Coconut source)
                        _coconut_match_set_name_best = _coconut_match_temp_178[0]  #1278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1278 (line in Coconut source)
                            _coconut_match_check_20 = True  #1278 (line in Coconut source)
            if _coconut_match_check_20:  #1278 (line in Coconut source)
                func = _coconut_match_set_name_func  #1278 (line in Coconut source)
                best = _coconut_match_set_name_best  #1278 (line in Coconut source)
                x = _coconut_match_set_name_x  #1278 (line in Coconut source)

                return _coconut_tail_call_of(Just)(func(best, x))  #1278 (line in Coconut source)

        if not _coconut_match_check_20:  #1279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1279 (line in Coconut source)
            if TYPE_CHECKING:  #1279 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1279 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1279 (line in Coconut source)
                x = _coconut_sentinel  #1279 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #1279 (line in Coconut source)
                _coconut_match_temp_179 = _coconut_match_args[1]  #1279 (line in Coconut source)
                _coconut_match_temp_180 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #1279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_179, Nothing):  #1279 (line in Coconut source)
                    _coconut_match_temp_181 = _coconut_match_fields(_coconut_match_temp_179, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1279 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_180  #1279 (line in Coconut source)
                    if _coconut_match_temp_181 is not None:  #1279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1279 (line in Coconut source)
                            _coconut_match_check_20 = True  #1279 (line in Coconut source)
            if _coconut_match_check_20:  #1279 (line in Coconut source)
                x = _coconut_match_set_name_x  #1279 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #1279 (line in Coconut source)



        if _coconut_match_check_20 is False:  #1276 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _choose:', _coconut_match_args, _coconut_match_kwargs)  #1276 (line in Coconut source)




@_coconut_tco  #1282 (line in Coconut source)
def _in_order(linked: T.Any) -> T.List[T.Any]:  #1282 (line in Coconut source)
    """The elements of (last, (..., (first, ()))) from first to last."""  #1283 (line in Coconut source)
    return _coconut_tail_call_of(_reversed_list)(list(_linked(linked)))  #1284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #1282 (line in Coconut source)


@_coconut_tco  #1287 (line in Coconut source)
def _linked(linked: T.Any) -> _coconut.typing.Iterable[T.Any]:  #1287 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda rest: (rest[0], rest[1]) if rest else None, linked)  #1288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_linked)  #1287 (line in Coconut source)


def _reversed_list(xs: T.List[T.Any]) -> T.List[T.Any]:  #1291 (line in Coconut source)
    return xs[::-1]  #1291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed_list)  #1291 (line in Coconut source)


@_coconut_tco  #1294 (line in Coconut source)
def _first_of(pick: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], default: T.Any, stream: T.Any) -> T.Any:  #1294 (line in Coconut source)
    """What pick finds in the first element that it finds something in, going on to the stream's result."""  #1295 (line in Coconut source)
    while True:  #1294 (line in Coconut source)
        _coconut_case_match_to_8 = expose(stream)  #1295 (line in Coconut source)
        _coconut_case_match_check_8 = False  # type: _coconut.bool  #1297 (line in Coconut source)
        if TYPE_CHECKING:  #1297 (line in Coconut source)
            _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #1297 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #1297 (line in Coconut source)
            r = _coconut_sentinel  #1297 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Return):  #1297 (line in Coconut source)
            _coconut_match_temp_182 = _coconut_match_fields(_coconut_case_match_to_8, Return, 'Return', 1)  # type: _coconut_matched_fields  #1297 (line in Coconut source)
            if _coconut_match_temp_182 is not None:  #1297 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_182[0]  #1297 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1297 (line in Coconut source)
        if _coconut_case_match_check_8:  #1297 (line in Coconut source)
            r = _coconut_match_set_name_r  #1297 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1297 (line in Coconut source)
            return _coconut_tail_call_of(pure)(Of(default, r))  #1298 (line in Coconut source)
        if _coconut_case_match_check_8 is False:  #1299 (line in Coconut source)
            if TYPE_CHECKING:  #1299 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1299 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1299 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #1299 (line in Coconut source)
                x = _coconut_sentinel  #1299 (line in Coconut source)
                rest = _coconut_sentinel  #1299 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, Step):  #1299 (line in Coconut source)
                _coconut_match_temp_183 = _coconut_match_fields(_coconut_case_match_to_8, Step, 'Step', 1)  # type: _coconut_matched_fields  #1299 (line in Coconut source)
                if _coconut_match_temp_183 is not None:  #1299 (line in Coconut source)
                    _coconut_match_temp_184 = _coconut_match_temp_183[0]  #1299 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_184, Of):  #1299 (line in Coconut source)
                        _coconut_match_temp_185 = _coconut_match_fields(_coconut_match_temp_184, Of, 'Of', 2)  # type: _coconut_matched_fields  #1299 (line in Coconut source)
                        if _coconut_match_temp_185 is not None:  #1299 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_185[0]  #1299 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_185[1]  #1299 (line in Coconut source)
                            _coconut_case_match_check_8 = True  #1299 (line in Coconut source)
            if _coconut_case_match_check_8:  #1299 (line in Coconut source)
                x = _coconut_match_set_name_x  #1299 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1299 (line in Coconut source)
            if _coconut_case_match_check_8 is True:  #1299 (line in Coconut source)
                _coconut_case_match_to_9 = pick(x)  #1300 (line in Coconut source)
                _coconut_case_match_check_9 = False  # type: _coconut.bool  #1301 (line in Coconut source)
                if TYPE_CHECKING:  #1301 (line in Coconut source)
                    _coconut_case_match_to_9_orig = _coconut_case_match_to_9  #1301 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_sentinel  #1301 (line in Coconut source)
                    found = _coconut_sentinel  #1301 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_9, Just):  #1301 (line in Coconut source)
                    _coconut_match_temp_186 = _coconut_match_fields(_coconut_case_match_to_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #1301 (line in Coconut source)
                    if _coconut_match_temp_186 is not None:  #1301 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_186[0]  #1301 (line in Coconut source)
                        _coconut_case_match_check_9 = True  #1301 (line in Coconut source)
                if _coconut_case_match_check_9:  #1301 (line in Coconut source)
                    found = _coconut_match_set_name_found  #1301 (line in Coconut source)
                if _coconut_case_match_check_9 is True:  #1301 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(_coconut_partial(Of, found), effects(rest))  #1302 (line in Coconut source)
                if _coconut_case_match_check_9 is False:  #1303 (line in Coconut source)
                    if TYPE_CHECKING:  #1303 (line in Coconut source)
                        _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #1303 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_9, Nothing):  #1303 (line in Coconut source)
                        _coconut_match_temp_187 = _coconut_match_fields(_coconut_case_match_to_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1303 (line in Coconut source)
                        if _coconut_match_temp_187 is not None:  #1303 (line in Coconut source)
                            _coconut_case_match_check_9 = True  #1303 (line in Coconut source)
                    if _coconut_case_match_check_9 is True:  #1303 (line in Coconut source)
                        try:  #1304 (line in Coconut source)
                            _coconut_tre_check_0 = _first_of is _coconut_recursive_func_2  #1304 (line in Coconut source)
                        except _coconut.NameError:  #1304 (line in Coconut source)
                            _coconut_tre_check_0 = False  #1304 (line in Coconut source)
                        if _coconut_tre_check_0:  #1304 (line in Coconut source)
                            (pick, default, stream,) = (pick, default, rest,)  #1304 (line in Coconut source)
                            continue  #1304 (line in Coconut source)
                        else:  #1304 (line in Coconut source)
                            return _coconut_tail_call_of(_first_of)(pick, default, rest)  #1304 (line in Coconut source)

                if _coconut_case_match_check_9 is False:  #1300 (line in Coconut source)
                    if TYPE_CHECKING:  #1300 (line in Coconut source)
                        _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #1300 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_9, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_9, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1300 (line in Coconut source)
                            _coconut.match_already_handled()  #1300 (line in Coconut source)
                        else:  #1300 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_9)  #1300 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_9)  #1300 (line in Coconut source)

            else:  #1305 (line in Coconut source)
                if TYPE_CHECKING:  #1305 (line in Coconut source)
                    _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1305 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #1305 (line in Coconut source)
                    m = _coconut_sentinel  #1305 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_8, Effect):  #1305 (line in Coconut source)
                    _coconut_match_temp_188 = _coconut_match_fields(_coconut_case_match_to_8, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1305 (line in Coconut source)
                    if _coconut_match_temp_188 is not None:  #1305 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_188[0]  #1305 (line in Coconut source)
                        _coconut_case_match_check_8 = True  #1305 (line in Coconut source)
                if _coconut_case_match_check_8:  #1305 (line in Coconut source)
                    m = _coconut_match_set_name_m  #1305 (line in Coconut source)
                if _coconut_case_match_check_8 is True:  #1305 (line in Coconut source)
                    return _coconut_tail_call_of(onwards)(m, _coconut_partial(_first_of, pick, default))  #1306 (line in Coconut source)


                if _coconut_case_match_check_8 is False:  #1296 (line in Coconut source)
                    if TYPE_CHECKING:  #1296 (line in Coconut source)
                        _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1296 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1296 (line in Coconut source)
                            _coconut.match_already_handled()  #1296 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1296 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_8)  #1296 (line in Coconut source)
                            _coconut_exhaustiveness_field_11 = _coconut.fields_of(Step)(_coconut_case_match_to_8)[0]  #1296 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_11, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1296 (line in Coconut source)
                                _coconut.match_already_handled()  #1296 (line in Coconut source)
                            else:  #1296 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_11)  #1296 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_11)  #1296 (line in Coconut source)
                        else:  #1296 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_8)  #1296 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_8)  #1296 (line in Coconut source)
        return None  #1294 (line in Coconut source)
_coconut_recursive_func_2 = _first_of  #1294 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_of)  #1294 (line in Coconut source)


@_coconut_tco  #1309 (line in Coconut source)
def _first_of_(pick: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], default: T.Any, stream: T.Any) -> T.Any:  #1309 (line in Coconut source)
    """_first_of, stopping as soon as it's found."""  #1310 (line in Coconut source)
    while True:  #1309 (line in Coconut source)
        _coconut_case_match_to_10 = expose(stream)  #1310 (line in Coconut source)
        _coconut_case_match_check_10 = False  # type: _coconut.bool  #1312 (line in Coconut source)
        if TYPE_CHECKING:  #1312 (line in Coconut source)
            _coconut_case_match_to_10_orig = _coconut_case_match_to_10  #1312 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_10, Return):  #1312 (line in Coconut source)
            _coconut_match_temp_189 = _coconut_match_fields(_coconut_case_match_to_10, Return, 'Return', 1)  # type: _coconut_matched_fields  #1312 (line in Coconut source)
            if _coconut_match_temp_189 is not None:  #1312 (line in Coconut source)
                _coconut_case_match_check_10 = True  #1312 (line in Coconut source)
        if _coconut_case_match_check_10 is True:  #1312 (line in Coconut source)
            return _coconut_tail_call_of(pure)(default)  #1313 (line in Coconut source)
        if _coconut_case_match_check_10 is False:  #1314 (line in Coconut source)
            if TYPE_CHECKING:  #1314 (line in Coconut source)
                _coconut_case_match_to_10 = _coconut_case_match_to_10_orig  #1314 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1314 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #1314 (line in Coconut source)
                x = _coconut_sentinel  #1314 (line in Coconut source)
                rest = _coconut_sentinel  #1314 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_10, Step):  #1314 (line in Coconut source)
                _coconut_match_temp_190 = _coconut_match_fields(_coconut_case_match_to_10, Step, 'Step', 1)  # type: _coconut_matched_fields  #1314 (line in Coconut source)
                if _coconut_match_temp_190 is not None:  #1314 (line in Coconut source)
                    _coconut_match_temp_191 = _coconut_match_temp_190[0]  #1314 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_191, Of):  #1314 (line in Coconut source)
                        _coconut_match_temp_192 = _coconut_match_fields(_coconut_match_temp_191, Of, 'Of', 2)  # type: _coconut_matched_fields  #1314 (line in Coconut source)
                        if _coconut_match_temp_192 is not None:  #1314 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_192[0]  #1314 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_192[1]  #1314 (line in Coconut source)
                            _coconut_case_match_check_10 = True  #1314 (line in Coconut source)
            if _coconut_case_match_check_10:  #1314 (line in Coconut source)
                x = _coconut_match_set_name_x  #1314 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1314 (line in Coconut source)
            if _coconut_case_match_check_10 is True:  #1314 (line in Coconut source)
                _coconut_case_match_to_11 = pick(x)  #1315 (line in Coconut source)
                _coconut_case_match_check_11 = False  # type: _coconut.bool  #1316 (line in Coconut source)
                if TYPE_CHECKING:  #1316 (line in Coconut source)
                    _coconut_case_match_to_11_orig = _coconut_case_match_to_11  #1316 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_sentinel  #1316 (line in Coconut source)
                    found = _coconut_sentinel  #1316 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_11, Just):  #1316 (line in Coconut source)
                    _coconut_match_temp_193 = _coconut_match_fields(_coconut_case_match_to_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #1316 (line in Coconut source)
                    if _coconut_match_temp_193 is not None:  #1316 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_193[0]  #1316 (line in Coconut source)
                        _coconut_case_match_check_11 = True  #1316 (line in Coconut source)
                if _coconut_case_match_check_11:  #1316 (line in Coconut source)
                    found = _coconut_match_set_name_found  #1316 (line in Coconut source)
                if _coconut_case_match_check_11 is True:  #1316 (line in Coconut source)
                    return _coconut_tail_call_of(pure)(found)  #1317 (line in Coconut source)
                if _coconut_case_match_check_11 is False:  #1318 (line in Coconut source)
                    if TYPE_CHECKING:  #1318 (line in Coconut source)
                        _coconut_case_match_to_11 = _coconut_case_match_to_11_orig  #1318 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_11, Nothing):  #1318 (line in Coconut source)
                        _coconut_match_temp_194 = _coconut_match_fields(_coconut_case_match_to_11, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1318 (line in Coconut source)
                        if _coconut_match_temp_194 is not None:  #1318 (line in Coconut source)
                            _coconut_case_match_check_11 = True  #1318 (line in Coconut source)
                    if _coconut_case_match_check_11 is True:  #1318 (line in Coconut source)
                        try:  #1319 (line in Coconut source)
                            _coconut_tre_check_0 = _first_of_ is _coconut_recursive_func_3  #1319 (line in Coconut source)
                        except _coconut.NameError:  #1319 (line in Coconut source)
                            _coconut_tre_check_0 = False  #1319 (line in Coconut source)
                        if _coconut_tre_check_0:  #1319 (line in Coconut source)
                            (pick, default, stream,) = (pick, default, rest,)  #1319 (line in Coconut source)
                            continue  #1319 (line in Coconut source)
                        else:  #1319 (line in Coconut source)
                            return _coconut_tail_call_of(_first_of_)(pick, default, rest)  #1319 (line in Coconut source)

                if _coconut_case_match_check_11 is False:  #1315 (line in Coconut source)
                    if TYPE_CHECKING:  #1315 (line in Coconut source)
                        _coconut_case_match_to_11 = _coconut_case_match_to_11_orig  #1315 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_11, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_11, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1315 (line in Coconut source)
                            _coconut.match_already_handled()  #1315 (line in Coconut source)
                        else:  #1315 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_11)  #1315 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_11)  #1315 (line in Coconut source)

            else:  #1320 (line in Coconut source)
                if TYPE_CHECKING:  #1320 (line in Coconut source)
                    _coconut_case_match_to_10 = _coconut_case_match_to_10_orig  #1320 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #1320 (line in Coconut source)
                    m = _coconut_sentinel  #1320 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_10, Effect):  #1320 (line in Coconut source)
                    _coconut_match_temp_195 = _coconut_match_fields(_coconut_case_match_to_10, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1320 (line in Coconut source)
                    if _coconut_match_temp_195 is not None:  #1320 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_195[0]  #1320 (line in Coconut source)
                        _coconut_case_match_check_10 = True  #1320 (line in Coconut source)
                if _coconut_case_match_check_10:  #1320 (line in Coconut source)
                    m = _coconut_match_set_name_m  #1320 (line in Coconut source)
                if _coconut_case_match_check_10 is True:  #1320 (line in Coconut source)
                    return _coconut_tail_call_of(onwards)(m, _coconut_partial(_first_of_, pick, default))  #1321 (line in Coconut source)


                if _coconut_case_match_check_10 is False:  #1311 (line in Coconut source)
                    if TYPE_CHECKING:  #1311 (line in Coconut source)
                        _coconut_case_match_to_10 = _coconut_case_match_to_10_orig  #1311 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_10, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_10, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1311 (line in Coconut source)
                            _coconut.match_already_handled()  #1311 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_case_match_to_10, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1311 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_10)  #1311 (line in Coconut source)
                            _coconut_exhaustiveness_field_12 = _coconut.fields_of(Step)(_coconut_case_match_to_10)[0]  #1311 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_12, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1311 (line in Coconut source)
                                _coconut.match_already_handled()  #1311 (line in Coconut source)
                            else:  #1311 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_12)  #1311 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_12)  #1311 (line in Coconut source)
                        else:  #1311 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_10)  #1311 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_10)  #1311 (line in Coconut source)
        return None  #1309 (line in Coconut source)
_coconut_recursive_func_3 = _first_of_  #1309 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_of_)  #1309 (line in Coconut source)


@_coconut_tco  #1324 (line in Coconut source)
def head(stream: T.Any) -> T.Any:  #1324 (line in Coconut source)
    """
    head :: Monad m => Stream (Of a) m r -> m (Of (Maybe a) r)
    """  #1327 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda x: Just(Just(x)), nothing, stream)  #1328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #1324 (line in Coconut source)


@_coconut_tco  #1331 (line in Coconut source)
def head_(stream: T.Any) -> T.Any:  #1331 (line in Coconut source)
    """
    head_ :: Monad m => Stream (Of a) m r -> m (Maybe a)
    """  #1334 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda x: Just(Just(x)), nothing, stream)  #1335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head_)  #1331 (line in Coconut source)


@_coconut_tco  #1338 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> T.Any:  #1338 (line in Coconut source)
    """
    all :: Monad m => (a -> Bool) -> Stream (Of a) m r -> m (Of Bool r)
    """  #1341 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda x: nothing if pred(x) else Just(False), True, stream)  #1342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #1338 (line in Coconut source)


@_coconut_tco  #1345 (line in Coconut source)
def all_(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> T.Any:  #1345 (line in Coconut source)
    """
    all_ :: Monad m => (a -> Bool) -> Stream (Of a) m r -> m Bool
    """  #1348 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda x: nothing if pred(x) else Just(False), True, stream)  #1349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all_)  #1345 (line in Coconut source)


@_coconut_tco  #1352 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> T.Any:  #1352 (line in Coconut source)
    """
    any :: Monad m => (a -> Bool) -> Stream (Of a) m r -> m (Of Bool r)
    """  #1355 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda x: Just(True) if pred(x) else nothing, False, stream)  #1356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #1352 (line in Coconut source)


@_coconut_tco  #1359 (line in Coconut source)
def any_(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> T.Any:  #1359 (line in Coconut source)
    """
    any_ :: Monad m => (a -> Bool) -> Stream (Of a) m r -> m Bool
    """  #1362 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda x: Just(True) if pred(x) else nothing, False, stream)  #1363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any_)  #1359 (line in Coconut source)


@_coconut_tco  #1366 (line in Coconut source)
def elem(x: T.Any, stream: T.Any) -> T.Any:  #1366 (line in Coconut source)
    """
    elem :: (Monad m, Eq a) => a -> Stream (Of a) m r -> m (Of Bool r)
    """  #1369 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda y: Just(True) if x == y else nothing, False, stream)  #1370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #1366 (line in Coconut source)


@_coconut_tco  #1373 (line in Coconut source)
def elem_(x: T.Any, stream: T.Any) -> T.Any:  #1373 (line in Coconut source)
    """
    elem_ :: (Monad m, Eq a) => a -> Stream (Of a) m r -> m Bool
    """  #1376 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda y: Just(True) if x == y else nothing, False, stream)  #1377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem_)  #1373 (line in Coconut source)


@_coconut_tco  #1380 (line in Coconut source)
def notElem(x: T.Any, stream: T.Any) -> T.Any:  #1380 (line in Coconut source)
    """
    notElem :: (Monad m, Eq a) => a -> Stream (Of a) m r -> m (Of Bool r)
    """  #1383 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda y: Just(False) if x == y else nothing, True, stream)  #1384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #1380 (line in Coconut source)


@_coconut_tco  #1387 (line in Coconut source)
def notElem_(x: T.Any, stream: T.Any) -> T.Any:  #1387 (line in Coconut source)
    """
    notElem_ :: (Monad m, Eq a) => a -> Stream (Of a) m r -> m Bool
    """  #1390 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda y: Just(False) if x == y else nothing, True, stream)  #1391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem_)  #1387 (line in Coconut source)


__all__ = [  #1394 (line in Coconut source)
    "Of",  #1395 (line in Coconut source)
    "Stream",  #1396 (line in Coconut source)
    "mapped",  #1397 (line in Coconut source)
    "mappedPost",  #1398 (line in Coconut source)
    "maps",  #1399 (line in Coconut source)
    "mapsPost",  #1400 (line in Coconut source)
    "separate",  #1401 (line in Coconut source)
    "switch",  #1402 (line in Coconut source)
    "unseparate",  #1403 (line in Coconut source)
    "fst_",  #1404 (line in Coconut source)
    "snd_",  #1405 (line in Coconut source)
    "mapOf",  #1406 (line in Coconut source)
    "lazily",  #1407 (line in Coconut source)
    "strictly",  #1408 (line in Coconut source)
    "yield_",  #1409 (line in Coconut source)
    "each",  #1410 (line in Coconut source)
    "cons",  #1411 (line in Coconut source)
    "fromHandle",  #1412 (line in Coconut source)
    "stdinLn",  #1413 (line in Coconut source)
    "iterate",  #1414 (line in Coconut source)
    "iterateM",  #1415 (line in Coconut source)
    "repeat",  #1416 (line in Coconut source)
    "repeatM",  #1417 (line in Coconut source)
    "replicate",  #1418 (line in Coconut source)
    "replicateM",  #1419 (line in Coconut source)
    "untilLeft",  #1420 (line in Coconut source)
    "untilRight",  #1421 (line in Coconut source)
    "unfoldr",  #1422 (line in Coconut source)
    "reread",  #1423 (line in Coconut source)
    "cycle",  #1424 (line in Coconut source)
    "enumFrom",  #1425 (line in Coconut source)
    "enumFromThen",  #1426 (line in Coconut source)
    "readLn",  #1427 (line in Coconut source)
    "mapM_",  #1428 (line in Coconut source)
    "effects",  #1429 (line in Coconut source)
    "erase",  #1430 (line in Coconut source)
    "drained",  #1431 (line in Coconut source)
    "toHandle",  #1432 (line in Coconut source)
    "stdoutLn",  #1433 (line in Coconut source)
    "stdoutLn_",  #1434 (line in Coconut source)
    "print",  #1435 (line in Coconut source)
    "readFile",  #1436 (line in Coconut source)
    "writeFile",  #1437 (line in Coconut source)
    "map",  #1438 (line in Coconut source)
    "mapM",  #1439 (line in Coconut source)
    "sequence",  #1440 (line in Coconut source)
    "chain",  #1441 (line in Coconut source)
    "for_",  #1442 (line in Coconut source)
    "with_",  #1443 (line in Coconut source)
    "subst",  #1444 (line in Coconut source)
    "copy",  #1445 (line in Coconut source)
    "duplicate",  #1446 (line in Coconut source)
    "store",  #1447 (line in Coconut source)
    "filter",  #1448 (line in Coconut source)
    "filterM",  #1449 (line in Coconut source)
    "mapMaybe",  #1450 (line in Coconut source)
    "mapMaybeM",  #1451 (line in Coconut source)
    "catMaybes",  #1452 (line in Coconut source)
    "concat",  #1453 (line in Coconut source)
    "delay",  #1454 (line in Coconut source)
    "intersperse",  #1455 (line in Coconut source)
    "show",  #1456 (line in Coconut source)
    "read",  #1457 (line in Coconut source)
    "wrapEffect",  #1458 (line in Coconut source)
    "scan",  #1459 (line in Coconut source)
    "scanM",  #1460 (line in Coconut source)
    "scanned",  #1461 (line in Coconut source)
    "take",  #1462 (line in Coconut source)
    "splitAt",  #1463 (line in Coconut source)
    "span",  #1464 (line in Coconut source)
    "break_",  #1465 (line in Coconut source)
    "takeWhile",  #1466 (line in Coconut source)
    "takeWhileM",  #1467 (line in Coconut source)
    "drop",  #1468 (line in Coconut source)
    "dropWhile",  #1469 (line in Coconut source)
    "next",  #1470 (line in Coconut source)
    "uncons",  #1471 (line in Coconut source)
    "groupBy",  #1472 (line in Coconut source)
    "group",  #1473 (line in Coconut source)
    "breaks",  #1474 (line in Coconut source)
    "split",  #1475 (line in Coconut source)
    "breakWhen",  #1476 (line in Coconut source)
    "nubOrdOn",  #1477 (line in Coconut source)
    "nubOrd",  #1478 (line in Coconut source)
    "nubIntOn",  #1479 (line in Coconut source)
    "nubInt",  #1480 (line in Coconut source)
    "slidingWindow",  #1481 (line in Coconut source)
    "slidingWindowMinBy",  #1482 (line in Coconut source)
    "slidingWindowMaxBy",  #1483 (line in Coconut source)
    "slidingWindowMinOn",  #1484 (line in Coconut source)
    "slidingWindowMaxOn",  #1485 (line in Coconut source)
    "slidingWindowMin",  #1486 (line in Coconut source)
    "slidingWindowMax",  #1487 (line in Coconut source)
    "distinguish",  #1488 (line in Coconut source)
    "eitherToSum",  #1489 (line in Coconut source)
    "sumToEither",  #1490 (line in Coconut source)
    "composeToSum",  #1491 (line in Coconut source)
    "sumToCompose",  #1492 (line in Coconut source)
    "partitionEithers",  #1493 (line in Coconut source)
    "partition",  #1494 (line in Coconut source)
    "unzip",  #1495 (line in Coconut source)
    "zipWith3",  #1496 (line in Coconut source)
    "zipWith",  #1497 (line in Coconut source)
    "zip",  #1498 (line in Coconut source)
    "zip3",  #1499 (line in Coconut source)
    "mergeBy",  #1500 (line in Coconut source)
    "mergeOn",  #1501 (line in Coconut source)
    "merge",  #1502 (line in Coconut source)
    "fold",  #1503 (line in Coconut source)
    "fold_",  #1504 (line in Coconut source)
    "foldM",  #1505 (line in Coconut source)
    "foldM_",  #1506 (line in Coconut source)
    "foldrM",  #1507 (line in Coconut source)
    "foldrT",  #1508 (line in Coconut source)
    "foldMap",  #1509 (line in Coconut source)
    "foldMap_",  #1510 (line in Coconut source)
    "mconcat",  #1511 (line in Coconut source)
    "mconcat_",  #1512 (line in Coconut source)
    "sum",  #1513 (line in Coconut source)
    "sum_",  #1514 (line in Coconut source)
    "product",  #1515 (line in Coconut source)
    "product_",  #1516 (line in Coconut source)
    "length",  #1517 (line in Coconut source)
    "length_",  #1518 (line in Coconut source)
    "last",  #1519 (line in Coconut source)
    "last_",  #1520 (line in Coconut source)
    "maximum",  #1521 (line in Coconut source)
    "maximum_",  #1522 (line in Coconut source)
    "minimum",  #1523 (line in Coconut source)
    "minimum_",  #1524 (line in Coconut source)
    "toList",  #1525 (line in Coconut source)
    "toList_",  #1526 (line in Coconut source)
    "head",  #1527 (line in Coconut source)
    "head_",  #1528 (line in Coconut source)
    "all",  #1529 (line in Coconut source)
    "all_",  #1530 (line in Coconut source)
    "any",  #1531 (line in Coconut source)
    "any_",  #1532 (line in Coconut source)
    "elem",  #1533 (line in Coconut source)
    "elem_",  #1534 (line in Coconut source)
    "notElem",  #1535 (line in Coconut source)
    "notElem_"]  #1536 (line in Coconut source)
