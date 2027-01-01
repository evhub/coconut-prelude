#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe4ab95b5

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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
from prelude.base.windows import is_closed  #34 (line in Coconut source)
from prelude.base.show import show as _show  #35 (line in Coconut source)
from prelude.base.types import GT  #36 (line in Coconut source)
from prelude.base.types import Either  #36 (line in Coconut source)
from prelude.base.types import Just  #36 (line in Coconut source)
from prelude.base.types import Left  #36 (line in Coconut source)
from prelude.base.types import Maybe  #36 (line in Coconut source)
from prelude.base.types import Nothing  #36 (line in Coconut source)
from prelude.base.types import Ordering  #36 (line in Coconut source)
from prelude.base.types import Right  #36 (line in Coconut source)
from prelude.base.types import Unit  #36 (line in Coconut source)
from prelude.base.types import compare  #36 (line in Coconut source)
from prelude.base.types import nothing  #36 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #49 (line in Coconut source)
from prelude.Control.Exception import catch  #50 (line in Coconut source)
from prelude.Control.Exception import throwIO  #50 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #51 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #52 (line in Coconut source)
from prelude.Data.Functor.Of import Of  #53 (line in Coconut source)
from prelude.Data.Functor.Sum import InL  #54 (line in Coconut source)
from prelude.Data.Functor.Sum import InR  #54 (line in Coconut source)
from prelude.Data.Functor.Sum import Sum  #54 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import allocate  #55 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import release  #55 (line in Coconut source)
from prelude.Streaming.Internal import Delay  #56 (line in Coconut source)
from prelude.Streaming.Internal import Effect  #56 (line in Coconut source)
from prelude.Streaming.Internal import Return  #56 (line in Coconut source)
from prelude.Streaming.Internal import Step  #56 (line in Coconut source)
from prelude.Streaming.Internal import Stream  #56 (line in Coconut source)
from prelude.Streaming.Internal import _split_layers  #56 (line in Coconut source)
from prelude.Streaming.Internal import asStream  #56 (line in Coconut source)
from prelude.Streaming.Internal import cycles  #56 (line in Coconut source)
from prelude.Streaming.Internal import expose  #56 (line in Coconut source)
from prelude.Streaming.Internal import inspect  #56 (line in Coconut source)
from prelude.Streaming.Internal import mapped  #56 (line in Coconut source)
from prelude.Streaming.Internal import maps  #56 (line in Coconut source)
from prelude.Streaming.Internal import onwards  #56 (line in Coconut source)
from prelude.Streaming.Internal import repeats  #56 (line in Coconut source)
from prelude.Streaming.Internal import separate  #56 (line in Coconut source)
from prelude.Streaming.Internal import splitsAt  #56 (line in Coconut source)
from prelude.Streaming.Internal import takes  #56 (line in Coconut source)
from prelude.Streaming.Internal import through  #56 (line in Coconut source)
from prelude.Streaming.Internal import zipsWith_  #56 (line in Coconut source)
from prelude.Streaming.Internal import mappedPost  #77 (line in Coconut source)
from prelude.Streaming.Internal import mapsPost  #77 (line in Coconut source)
from prelude.Streaming.Internal import switch  #77 (line in Coconut source)
from prelude.Streaming.Internal import unseparate  #77 (line in Coconut source)
from prelude.System.IO import Handle  #87 (line in Coconut source)
from prelude.System.IO import ReadMode  #87 (line in Coconut source)
from prelude.System.IO import WriteMode  #87 (line in Coconut source)
from prelude.System.IO import hClose  #87 (line in Coconut source)
from prelude.System.IO import openFile  #87 (line in Coconut source)
from prelude.System.IO import hGetLine  #87 (line in Coconut source)
from prelude.System.IO import hIsEOF  #87 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #87 (line in Coconut source)
from prelude.System.IO import stdin  #87 (line in Coconut source)
from prelude.System.IO import stdout  #87 (line in Coconut source)
from prelude.System.IO import withFile  #87 (line in Coconut source)
from prelude.Text.Read import readMaybe  #100 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #102 (line in Coconut source)
if TYPE_CHECKING:  #102 (line in Coconut source)
    _Of = _coconut.TypeAliasType("_Of", 'Stream[Of[_coconut_typevar_A_0, T.Any], T.Any]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    _Of = _coconut_type_alias('_Of', 'Stream[Of[_coconut_typevar_A_0, T.Any], T.Any]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #102 (line in Coconut source)

if TYPE_CHECKING:  #103 (line in Coconut source)
    _Any = _coconut.TypeAliasType("_Any", 'Stream[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    _Any = _coconut_type_alias('_Any', 'Stream[T.Any, T.Any]', _coconut.globals())  #103 (line in Coconut source)



@_coconut_tco  #106 (line in Coconut source)
def _step(x: T.Any, rest: T.Any) -> _Any:  #106 (line in Coconut source)
    return _coconut_tail_call_of(Step)(Of(x, rest))  #106 (line in Coconut source)


# Pairs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #106 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #112 (line in Coconut source)

def fst_(pair: Of[_coconut_typevar_A_1, T.Any]) -> _coconut_typevar_A_1:  #112 (line in Coconut source)
    """fst' :: Of a b -> a"""  #113 (line in Coconut source)
    return pair.elem  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fst_)  #112 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #117 (line in Coconut source)

def snd_(pair: Of[T.Any, _coconut_typevar_B_0]) -> _coconut_typevar_B_0:  #117 (line in Coconut source)
    """snd' :: Of a b -> b"""  #118 (line in Coconut source)
    return pair.rest  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snd_)  #117 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def mapOf(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1], pair: Of[_coconut_typevar_A_2, _coconut_typevar_R_0]) -> Of[_coconut_typevar_B_1, _coconut_typevar_R_0]:  #122 (line in Coconut source)
    """mapOf :: (a -> b) -> Of a r -> Of b r"""  #123 (line in Coconut source)
    return _coconut_tail_call_of(Of)(func(pair.elem), pair.rest)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapOf)  #122 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def _first(func: _coconut.typing.Callable[[T.Any], T.Any], pair: Of[T.Any, T.Any]) -> T.Any:  #127 (line in Coconut source)
    """
    _first :: Functor f => (a -> f a') -> Of a b -> f (Of a' b)
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(Of, {1: pair.rest}, 2, ()), func(pair.elem))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _second(func: _coconut.typing.Callable[[T.Any], T.Any], pair: Of[T.Any, T.Any]) -> T.Any:  #134 (line in Coconut source)
    """
    _second :: Functor f => (b -> f b') -> Of a b -> f (Of a b')
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(Of, pair.elem), func(pair.rest))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_second)  #134 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #141 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #141 (line in Coconut source)

def lazily(pair: Of[_coconut_typevar_A_3, _coconut_typevar_B_2]) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_B_2]):  #141 (line in Coconut source)
    """lazily :: Of a b -> (a, b)"""  #142 (line in Coconut source)
    return (pair.elem, pair.rest)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazily)  #141 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #146 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def strictly(pair: (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_3])) -> Of[_coconut_typevar_A_4, _coconut_typevar_B_3]:  #146 (line in Coconut source)
    """strictly :: (a, b) -> Of a b"""  #147 (line in Coconut source)
    return _coconut_tail_call_of(Of)(*pair)  #148 (line in Coconut source)


# Making streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strictly)  #146 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #154 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def yield_(x: _coconut_typevar_A_5) -> Stream[Of[_coconut_typevar_A_5, T.Any], Unit]:  #154 (line in Coconut source)
    """
    yield :: Monad m => a -> Stream (Of a) m ()
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(_step)(x, Return(()))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yield_)  #154 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def each(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> Stream[Of[_coconut_typevar_A_6, T.Any], Unit]:  #161 (line in Coconut source)
    """
    each :: (Monad m, Foldable f) => f a -> Stream (Of a) m ()
    -- xs can be infinite, and is only iterated over as far as it's needed
    """  #165 (line in Coconut source)
    items: T.Any = _items(xs)  #166 (line in Coconut source)
    if iter(items) is items:  #167 (line in Coconut source)
        return _coconut_tail_call_of(_each)(items)  #167 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _each(iter(items)))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(each)  #161 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _each(it: T.Iterator[T.Any]) -> _Any:  #170 (line in Coconut source)
    # (what's been taken from an iterator is remembered, as long as there's a
    # stream that begins there)
    return _coconut_tail_call_of(Delay)(memoize()(lambda: _pull(it)))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #170 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _pull(it: T.Iterator[T.Any]) -> _Any:  #176 (line in Coconut source)
    _coconut_case_match_to_0 = tuple(_coconut_iter_getitem(it, _coconut.slice(None, 1)))  #177 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #178 (line in Coconut source)
    if TYPE_CHECKING:  #178 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #178 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #178 (line in Coconut source)
        x = _coconut.unmatched  #178 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #178 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #178 (line in Coconut source)
        _coconut_case_match_check_0 = True  #178 (line in Coconut source)
    if _coconut_case_match_check_0:  #178 (line in Coconut source)
        x = _coconut_match_set_name_x  #178 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #178 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (x,)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #178 (line in Coconut source)
        return _coconut_tail_call_of(_step)(x, _each(it))  #179 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #180 (line in Coconut source)
        return _coconut_tail_call_of(Return)(())  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull)  #176 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def cons(x: _coconut_typevar_A_7, stream: T.Any) -> _Of[_coconut_typevar_A_7]:  #184 (line in Coconut source)
    """
    cons :: Monad m => a -> Stream (Of a) m r -> Stream (Of a) m r
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(_step)(x, stream)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def fromHandle(handle: Handle) -> Stream[Of[str, T.Any], Unit]:  #191 (line in Coconut source)
    """
    fromHandle :: MonadIO m => Handle -> Stream (Of String) m ()
    -- the lines of a handle, without their newlines
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(untilLeft)(liftIO(_next_line(handle)))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromHandle)  #191 (line in Coconut source)


@do  #199 (line in Coconut source)
@_coconut_lazy_annotated  #200 (line in Coconut source)
async def _next_line(handle: Handle) -> IO[Either[Unit, str]]:  #200 (line in Coconut source)
    if await hIsEOF(handle):  #201 (line in Coconut source)
        return pure(Left(()))  #202 (line in Coconut source)
    return (fmap)(Right, hGetLine(handle))  #203 (line in Coconut source)



_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def iterate(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_A_8], x: _coconut_typevar_A_8) -> _Of[_coconut_typevar_A_8]:  #206 (line in Coconut source)
    """
    iterate :: Monad m => (a -> a) -> a -> Stream (Of a) m r
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(_step)(x, Delay(lambda: iterate(func, func(x))))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterate)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def iterateM(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> _Any:  #213 (line in Coconut source)
    """
    iterateM :: Monad m => (a -> m a) -> m a -> Stream (Of a) m r
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(Effect)(fmap(lambda x: _step(x, Delay(lambda: iterateM(func, func(x)))), m))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateM)  #213 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #220 (line in Coconut source)

@_coconut_tco  #223 (line in Coconut source)
def repeat(x: _coconut_typevar_A_9) -> _Of[_coconut_typevar_A_9]:  #220 (line in Coconut source)
    """
    repeat :: Monad m => a -> Stream (Of a) m r
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(repeats)(Of(x, ()))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #220 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def repeatM(m: T.Any) -> _Any:  #227 (line in Coconut source)
    """
    repeatM :: Monad m => m a -> Stream (Of a) m r
    -- runs an action again and again, yielding its results
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(Effect)(fmap(lambda x: _step(x, Delay(lambda: repeatM(m))), m))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatM)  #227 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def replicate(n: int, x: _coconut_typevar_A_10) -> Stream[Of[_coconut_typevar_A_10, T.Any], Unit]:  #235 (line in Coconut source)
    """
    replicate :: Monad m => Int -> a -> Stream (Of a) m ()
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(takes)(n, repeat(x))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #235 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def replicateM(n: int, m: T.Any) -> _Any:  #242 (line in Coconut source)
    """
    replicateM :: Monad m => Int -> m a -> Stream (Of a) m ()
    """  #245 (line in Coconut source)
    if n > 0:  #246 (line in Coconut source)
        return _coconut_tail_call_of(takes)(n, repeatM(m))  #246 (line in Coconut source)
    return _coconut_tail_call_of(Return)(())  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def untilLeft(m: T.Any) -> _Any:  #249 (line in Coconut source)
    """
    untilLeft :: Monad m => m (Either r a) -> Stream (Of a) m r
    -- yields what an action gives in a Right, until it gives a Left
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(unfoldr)(lambda _: fmap(_coconut_lambda_partial(fmap, lambda x: (x, ())), m), ())  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilLeft)  #249 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def untilRight(m: T.Any) -> _Any:  #257 (line in Coconut source)
    """
    untilRight :: Monad m => m (Either a r) -> Stream (Of a) m r
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(untilLeft)(fmap(_flipped, m))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilRight)  #257 (line in Coconut source)


if TYPE_CHECKING:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def _flipped(result: Either[T.Any, T.Any]) -> Either[T.Any, T.Any]:  #264 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #264 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #264 (line in Coconut source)
                pass  #264 (line in Coconut source)
            else:  #264 (line in Coconut source)
                _coconut.match_must_be_total(result)  #264 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #266 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #266 (line in Coconut source)
            return Right(_coconut_case_x_0)  #266 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #267 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #267 (line in Coconut source)
            return Left(_coconut_case_x_1)  #267 (line in Coconut source)


        raise _coconut.NotImplementedError  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[T.Any, T.Any]', "return": 'Either[T.Any, T.Any]'})  #264 (line in Coconut source)
    def _flipped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #264 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
        if not _coconut_match_check_0:  #266 (line in Coconut source)
            if _coconut_match_args_len == 1:  #266 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #266 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #266 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_0 = True  #266 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #266 (line in Coconut source)
                        _coconut_match_check_0 = None  #266 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #266 (line in Coconut source)
            if _coconut_match_check_0:  #266 (line in Coconut source)
                x = _coconut_match_set_name_x  #266 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #266 (line in Coconut source)

        if not _coconut_match_check_0:  #267 (line in Coconut source)
            if _coconut_match_args_len == 1:  #267 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #267 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #267 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_0 = True  #267 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #267 (line in Coconut source)
                        _coconut_match_check_0 = None  #267 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #267 (line in Coconut source)
            if _coconut_match_check_0:  #267 (line in Coconut source)
                x = _coconut_match_set_name_x  #267 (line in Coconut source)

                return _coconut_tail_call_of(Left)(x)  #267 (line in Coconut source)



        if not _coconut_match_check_0:  #264 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flipped', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #264 (line in Coconut source)




@_coconut_tco  #270 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> _Any:  #270 (line in Coconut source)
    """
    unfoldr :: Monad m => (s -> m (Either r (a, s))) -> s -> Stream (Of a) m r
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: Effect(fmap(_coconut_partial(_unfolded, func), func(seed))))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #270 (line in Coconut source)


if TYPE_CHECKING:  #277 (line in Coconut source)
    @_coconut_tco  #277 (line in Coconut source)
    def _unfolded(func: _coconut.typing.Callable[[T.Any], T.Any], result: Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]) -> _Any:  #277 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #277 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #277 (line in Coconut source)
                pass  #277 (line in Coconut source)
            elif _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #277 (line in Coconut source)
                _coconut.match_unhandled(result)  #277 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #277 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #277 (line in Coconut source)
                    pass  #277 (line in Coconut source)
                else:  #277 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #277 (line in Coconut source)
            else:  #277 (line in Coconut source)
                _coconut.match_must_be_total(result)  #277 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #280 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #279 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #279 (line in Coconut source)
            return Return(r)  #279 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #280 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #280 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #280 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #280 (line in Coconut source)
            x = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #280 (line in Coconut source)
            seed = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #280 (line in Coconut source)
            return _step(x, unfoldr(func, seed))  #280 (line in Coconut source)


        raise _coconut.NotImplementedError  #277 (line in Coconut source)
else:  #277 (line in Coconut source)
    @_coconut_tco  #277 (line in Coconut source)
    @_coconut_match_params('2 func, result', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]', "return": '_Any'})  #277 (line in Coconut source)
    def _unfolded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #277 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #277 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #277 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #277 (line in Coconut source)
        if not _coconut_match_check_1:  #279 (line in Coconut source)
            if _coconut_match_args_len == 2:  #279 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #279 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #279 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_5[0]  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_1 = True  #279 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #279 (line in Coconut source)
                        _coconut_match_check_1 = None  #279 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Left, 'Left', 1, ())  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)
                r = _coconut_match_set_name_r  #279 (line in Coconut source)

                return _coconut_tail_call_of(Return)(r)  #279 (line in Coconut source)

        if not _coconut_match_check_1:  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #280 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #280 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #280 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #280 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #280 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2):  #280 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #280 (line in Coconut source)
                            _coconut_match_set_name_seed = _coconut_match_temp_8[1]  #280 (line in Coconut source)
                            if not _coconut_match_kwargs:  #280 (line in Coconut source)
                                _coconut_match_check_1 = True  #280 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #280 (line in Coconut source)
                        _coconut_match_check_1 = None  #280 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Right, 'Right', 1, ())  #280 (line in Coconut source)
            if _coconut_match_check_1:  #280 (line in Coconut source)
                func = _coconut_match_set_name_func  #280 (line in Coconut source)
                x = _coconut_match_set_name_x  #280 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #280 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #280 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, Right((x, seed)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #280 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, unfoldr(func, seed))  #280 (line in Coconut source)



        if not _coconut_match_check_1:  #277 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unfolded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #277 (line in Coconut source)




@_coconut_tco  #283 (line in Coconut source)
def reread(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> _Any:  #283 (line in Coconut source)
    """
    reread :: Monad m => (s -> m (Maybe a)) -> s -> Stream (Of a) m ()
    -- yields what func(x) gives, such as by reading from x, until it's Nothing
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(unfoldr)(lambda _: fmap(_reread, func(x)), ())  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reread)  #283 (line in Coconut source)


if TYPE_CHECKING:  #291 (line in Coconut source)
    @_coconut_tco  #291 (line in Coconut source)
    def _reread(found: Maybe[T.Any]) -> Either[T.Any, T.Any]:  #291 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #291 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #291 (line in Coconut source)
                pass  #291 (line in Coconut source)
            else:  #291 (line in Coconut source)
                _coconut.match_must_be_total(found)  #291 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #294 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #293 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #293 (line in Coconut source)
            return Right((x, ()))  #293 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #294 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_0):  #294 (line in Coconut source)
            return Left(())  #294 (line in Coconut source)


        #: cycle :: (Monad m, Functor f) => Stream f m r -> Stream f m s
        raise _coconut.NotImplementedError  #291 (line in Coconut source)
else:  #291 (line in Coconut source)
    @_coconut_tco  #291 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Maybe[T.Any]', "return": 'Either[T.Any, T.Any]'})  #291 (line in Coconut source)
    def _reread(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #291 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #291 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #291 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #291 (line in Coconut source)
        if not _coconut_match_check_2:  #293 (line in Coconut source)
            if _coconut_match_args_len == 1:  #293 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #293 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #293 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #293 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #293 (line in Coconut source)
                        if not _coconut_match_kwargs:  #293 (line in Coconut source)
                            _coconut_match_check_2 = True  #293 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #293 (line in Coconut source)
                        _coconut_match_check_2 = None  #293 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #293 (line in Coconut source)
            if _coconut_match_check_2:  #293 (line in Coconut source)
                x = _coconut_match_set_name_x  #293 (line in Coconut source)

                return _coconut_tail_call_of(Right)((x, ()))  #293 (line in Coconut source)

        if not _coconut_match_check_2:  #294 (line in Coconut source)
            if _coconut_match_args_len == 1:  #294 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #294 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #294 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #294 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_2 = True  #294 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #294 (line in Coconut source)
                        _coconut_match_check_2 = None  #294 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_11, Nothing, 'Nothing', 0, ())  #294 (line in Coconut source)
            if _coconut_match_check_2:  #294 (line in Coconut source)

                return _coconut_tail_call_of(Left)(())  #294 (line in Coconut source)




        if not _coconut_match_check_2:  #291 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reread', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #291 (line in Coconut source)




cycle = cycles  #298 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #301 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def enumFrom(x: _coconut_typevar_A_11) -> _Of[_coconut_typevar_A_11]:  #301 (line in Coconut source)
    """
    enumFrom :: (Monad m, Enum n) => n -> Stream (Of n) m r
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(each)(_enumFrom(x))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFrom)  #301 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def enumFromThen(x: _coconut_typevar_A_12, y: _coconut_typevar_A_12) -> _Of[_coconut_typevar_A_12]:  #308 (line in Coconut source)
    """
    enumFromThen :: (Monad m, Enum a) => a -> a -> Stream (Of a) m r
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(each)(_enumFromThen(x, y))  #312 (line in Coconut source)


#: stdinLn :: MonadIO m => Stream (Of String) m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromThen)  #308 (line in Coconut source)


stdinLn: Stream[Of[str, T.Any], Unit] = fromHandle(stdin)  #316 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #316 (line in Coconut source)


#: readLn :: (MonadIO m, Read a) => Stream (Of a) m ()
#: -- the values on each line of stdin, skipping any that can't be read
readLn: _Any = Delay(lambda: read(stdinLn))  #321 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #321 (line in Coconut source)


# Running streams:


@_coconut_tco  #327 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #327 (line in Coconut source)
    """
    mapM_ :: Monad m => (a -> m x) -> Stream (Of a) m r -> m r
    -- runs an action on each element
    """  #331 (line in Coconut source)
    _coconut_case_match_to_1 = expose(stream)  #332 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #333 (line in Coconut source)
    if TYPE_CHECKING:  #333 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #333 (line in Coconut source)
        _coconut_match_set_name_r = _coconut.unmatched  #333 (line in Coconut source)
        r = _coconut.unmatched  #333 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Return if TYPE_CHECKING or _coconut_type(Return) is _coconut_type else _coconut_checkable(Return)):  #333 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, Return, 'Return', 1)  # type: _coconut_matched_fields  #333 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #333 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_13[0]  #333 (line in Coconut source)
            _coconut_case_match_check_1 = True  #333 (line in Coconut source)
    if _coconut_case_match_check_1:  #333 (line in Coconut source)
        r = _coconut_match_set_name_r  #333 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #333 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #334 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #335 (line in Coconut source)
        if TYPE_CHECKING:  #335 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #335 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #335 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #335 (line in Coconut source)
            x = _coconut.unmatched  #335 (line in Coconut source)
            rest = _coconut.unmatched  #335 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #335 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Step, 'Step', 1)  # type: _coconut_matched_fields  #335 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #335 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_temp_14[0]  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #335 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Of, 'Of', 2)  # type: _coconut_matched_fields  #335 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #335 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #335 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #335 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #335 (line in Coconut source)
        if _coconut_case_match_check_1:  #335 (line in Coconut source)
            x = _coconut_match_set_name_x  #335 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #335 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #335 (line in Coconut source)
            return _coconut_tail_call_of((bind))(func(x), (lambda _: mapM_(func, rest)))  #336 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #337 (line in Coconut source)
        if TYPE_CHECKING:  #337 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #337 (line in Coconut source)
            _coconut_match_set_name_m = _coconut.unmatched  #337 (line in Coconut source)
            m = _coconut.unmatched  #337 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #337 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_1, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #337 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #337 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_17[0]  #337 (line in Coconut source)
                _coconut_case_match_check_1 = True  #337 (line in Coconut source)
        if _coconut_case_match_check_1:  #337 (line in Coconut source)
            m = _coconut_match_set_name_m  #337 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #337 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, _coconut_partial(mapM_, func))  #338 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #332 (line in Coconut source)
        if TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #332 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #332 (line in Coconut source)
                _coconut.match_already_handled()  #332 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #332 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #332 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_1))[0]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #332 (line in Coconut source)
                    _coconut.match_already_handled()  #332 (line in Coconut source)
                else:  #332 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #332 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #332 (line in Coconut source)
            else:  #332 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #332 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #327 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def effects(stream: T.Any) -> T.Any:  #341 (line in Coconut source)
    """
    effects :: Monad m => Stream (Of a) m r -> m r
    -- runs the actions in a stream, ignoring its elements
    """  #345 (line in Coconut source)
    while True:  #341 (line in Coconut source)
        _coconut_case_match_to_2 = expose(stream)  #345 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #347 (line in Coconut source)
        if TYPE_CHECKING:  #347 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #347 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #347 (line in Coconut source)
            r = _coconut.unmatched  #347 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Return if TYPE_CHECKING or _coconut_type(Return) is _coconut_type else _coconut_checkable(Return)):  #347 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_2, Return, 'Return', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #347 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_18[0]  #347 (line in Coconut source)
                _coconut_case_match_check_2 = True  #347 (line in Coconut source)
        if _coconut_case_match_check_2:  #347 (line in Coconut source)
            r = _coconut_match_set_name_r  #347 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #347 (line in Coconut source)
            return _coconut_tail_call_of(pure)(r)  #348 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #349 (line in Coconut source)
            if TYPE_CHECKING:  #349 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #349 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #349 (line in Coconut source)
                rest = _coconut.unmatched  #349 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #349 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_2, Step, 'Step', 1)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #349 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19[0]  #349 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #349 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Of, 'Of', 2)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #349 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_21[1]  #349 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #349 (line in Coconut source)
            if _coconut_case_match_check_2:  #349 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #349 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #349 (line in Coconut source)
                try:  #350 (line in Coconut source)
                    _coconut_tre_check_0 = effects is _coconut_recursive_func_0  #350 (line in Coconut source)
                except _coconut.NameError:  #350 (line in Coconut source)
                    _coconut_tre_check_0 = False  #350 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #350 (line in Coconut source)
                    (stream,) = (rest,)  #350 (line in Coconut source)
                    continue  #350 (line in Coconut source)
                else:  #350 (line in Coconut source)
                    return _coconut_tail_call_of(effects)(rest)  #350 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #351 (line in Coconut source)
                _coconut_match_set_name_m = _coconut.unmatched  #351 (line in Coconut source)
                m = _coconut.unmatched  #351 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #351 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_2, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #351 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #351 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_22[0]  #351 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #351 (line in Coconut source)
            if _coconut_case_match_check_2:  #351 (line in Coconut source)
                m = _coconut_match_set_name_m  #351 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #351 (line in Coconut source)
                return _coconut_tail_call_of(onwards)(m, effects)  #352 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #346 (line in Coconut source)
            if TYPE_CHECKING:  #346 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #346 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #346 (line in Coconut source)
                    _coconut.match_already_handled()  #346 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #346 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #346 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_2))[0]  #346 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #346 (line in Coconut source)
                        _coconut.match_already_handled()  #346 (line in Coconut source)
                    else:  #346 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #346 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #346 (line in Coconut source)
                else:  #346 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #346 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #346 (line in Coconut source)
        return None  #341 (line in Coconut source)
_coconut_recursive_func_0 = effects  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(effects)  #341 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def erase(stream: T.Any) -> _Any:  #355 (line in Coconut source)
    """
    erase :: Monad m => Stream (Of a) m r -> Stream Identity m r
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(maps)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.rest) if TYPE_CHECKING else _coconut.operator.attrgetter("rest")), (Identity, 0, False)), stream)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(erase)  #355 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def drained(m: T.Any) -> T.Any:  #362 (line in Coconut source)
    """
    drained :: (Monad m, Monad (t m), MonadTrans t) => t m (Stream (Of a) m r) -> t m r
    -- runs the rest of a stream, after something like take:
    --  S.break_(even, xs) |> S.toList |> S.drained
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (_coconut_base_compose(effects, (lift, 0, False))))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drained)  #362 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def toHandle(handle: Handle, stream: T.Any) -> T.Any:  #371 (line in Coconut source)
    """
    toHandle :: MonadIO m => Handle -> Stream (Of String) m r -> m r
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(lambda line: liftIO(hPutStrLn(handle, line)), stream)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHandle)  #371 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def _wrote_line(line: str) -> IO[bool]:  #378 (line in Coconut source)
    """Writes a line, and whether there was somebody to read it."""  #379 (line in Coconut source)
    @_coconut_tco  #380 (line in Coconut source)
    def _coconut_lambda_0(err: OSError):  #382 (line in Coconut source)
        if is_closed(err):  #382 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(False)  #382 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(err)  #382 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #380 (line in Coconut source)
        lambda: {"OSError": lambda: OSError})  #382 (line in Coconut source)



    return _coconut_tail_call_of(catch)(  #380 (line in Coconut source)
        putStrLn(line).__fmap__(const(True)),  #381 (line in Coconut source)
        (_coconut_lambda_0))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrote_line)  #378 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def stdoutLn(stream: T.Any) -> T.Any:  #386 (line in Coconut source)
    """
    stdoutLn :: MonadIO m => Stream (Of String) m () -> m ()
    -- writes each element on a line, until there's nobody to read them
    """  #390 (line in Coconut source)
    _coconut_case_match_to_3 = expose(stream)  #391 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #392 (line in Coconut source)
    if TYPE_CHECKING:  #392 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #392 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Return if TYPE_CHECKING or _coconut_type(Return) is _coconut_type else _coconut_checkable(Return)):  #392 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_3, Return, 'Return', 1)  # type: _coconut_matched_fields  #392 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #392 (line in Coconut source)
            _coconut_case_match_check_3 = True  #392 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #392 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #393 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #394 (line in Coconut source)
        if TYPE_CHECKING:  #394 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #394 (line in Coconut source)
            _coconut_match_set_name_line = _coconut.unmatched  #394 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #394 (line in Coconut source)
            line = _coconut.unmatched  #394 (line in Coconut source)
            rest = _coconut.unmatched  #394 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #394 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_3, Step, 'Step', 1)  # type: _coconut_matched_fields  #394 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #394 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_temp_24[0]  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #394 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Of, 'Of', 2)  # type: _coconut_matched_fields  #394 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #394 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_26[0]  #394 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_26[1]  #394 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #394 (line in Coconut source)
        if _coconut_case_match_check_3:  #394 (line in Coconut source)
            line = _coconut_match_set_name_line  #394 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #394 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #394 (line in Coconut source)
            return _coconut_tail_call_of((bind))(liftIO(_wrote_line(line)),  #395 (line in Coconut source)
                (lambda wrote: stdoutLn(rest) if wrote else pure(())))  #396 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #398 (line in Coconut source)
        if TYPE_CHECKING:  #398 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #398 (line in Coconut source)
            _coconut_match_set_name_m = _coconut.unmatched  #398 (line in Coconut source)
            m = _coconut.unmatched  #398 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #398 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_3, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #398 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #398 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_27[0]  #398 (line in Coconut source)
                _coconut_case_match_check_3 = True  #398 (line in Coconut source)
        if _coconut_case_match_check_3:  #398 (line in Coconut source)
            m = _coconut_match_set_name_m  #398 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #398 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, stdoutLn)  #399 (line in Coconut source)


    #: stdoutLn' :: MonadIO m => Stream (Of String) m r -> m r
    if _coconut_case_match_check_3 is False:  #391 (line in Coconut source)
        if TYPE_CHECKING:  #391 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #391 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #391 (line in Coconut source)
                _coconut.match_already_handled()  #391 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #391 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #391 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_3))[0]  #391 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #391 (line in Coconut source)
                    _coconut.match_already_handled()  #391 (line in Coconut source)
                else:  #391 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #391 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #391 (line in Coconut source)
            else:  #391 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #391 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #391 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stdoutLn)  #386 (line in Coconut source)


stdoutLn_ = _coconut_partial(toHandle, stdout)  #403 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def print(stream: T.Any) -> T.Any:  #406 (line in Coconut source)
    """
    print :: (MonadIO m, Show a) => Stream (Of a) m r -> m r
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(_coconut_base_compose(_print, (liftIO, 0, False)), stream)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(print)  #406 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def readFile(path: str, use: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> IO[T.Any]:  #413 (line in Coconut source)
    """
    readFile :: FilePath -> (Stream (Of String) IO () -> IO a) -> IO a
    -- the file is only open while use is being run
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(withFile)(path, ReadMode(), _coconut_base_compose(fromHandle, (use, 0, False)))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #413 (line in Coconut source)


if TYPE_CHECKING:  #421 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    def _write_at(path: str, stream: T.Any, example: T.Any) -> T.Any:  #421 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, IO, 'IO', 1)  # type: _coconut_matched_fields  #423 (line in Coconut source)
        if _coconut.isinstance(example, IO):  #423 (line in Coconut source)
            return withFile(path, WriteMode(), _coconut_complex_partial(toHandle, {1: stream}, 2, ()))  #423 (line in Coconut source)
        return (bind)(allocate(openFile(path, WriteMode()), hClose), (lambda opened: ((bind)(  #425 (line in Coconut source)
            toHandle(opened[1], stream),  #426 (line in Coconut source)
            (lambda r: (bind)(release(opened[0]), const(pure(r))))))))  #427 (line in Coconut source)


else:  #421 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    @_coconut_match_params('3 path, stream, example', {"path": 'str', "stream": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #421 (line in Coconut source)
    def _write_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #421 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #421 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #421 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #421 (line in Coconut source)
        if not _coconut_match_check_3:  #423 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("path" not in _coconut_match_kwargs) and ("stream" not in _coconut_match_kwargs):  #423 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #423 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_match_args[1]  #423 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2]  #423 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, IO if TYPE_CHECKING or _coconut_type(IO) is _coconut_type else _coconut_checkable(IO)):  #423 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, IO, 'IO', 1)  # type: _coconut_matched_fields  #423 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #423 (line in Coconut source)
                        if not _coconut_match_kwargs:  #423 (line in Coconut source)
                            _coconut_match_check_3 = True  #423 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #423 (line in Coconut source)
                        _coconut_match_check_3 = None  #423 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_28, IO, 'IO', 1, ())  #423 (line in Coconut source)
            if _coconut_match_check_3:  #423 (line in Coconut source)
                path = _coconut_match_set_name_path  #423 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #423 (line in Coconut source)

                return _coconut_tail_call_of(withFile)(path, WriteMode(), _coconut_complex_partial(toHandle, {1: stream}, 2, ()))  #423 (line in Coconut source)

        if not _coconut_match_check_3:  #424 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("path" not in _coconut_match_kwargs) and ("stream" not in _coconut_match_kwargs):  #424 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #424 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_match_args[1]  #424 (line in Coconut source)
                if not _coconut_match_kwargs:  #424 (line in Coconut source)
                    _coconut_match_check_3 = True  #424 (line in Coconut source)
            if _coconut_match_check_3:  #424 (line in Coconut source)
                path = _coconut_match_set_name_path  #424 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #424 (line in Coconut source)

                return _coconut_tail_call_of((bind))(  #427 (line in Coconut source)
                    allocate(openFile(path, WriteMode()), hClose), (lambda opened: ((bind)(  #425 (line in Coconut source)
                    toHandle(opened[1], stream),  #426 (line in Coconut source)
                    (lambda r: (bind)(release(opened[0]), const(pure(r))))))))  #427 (line in Coconut source)



        if not _coconut_match_check_3:  #421 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_at', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #421 (line in Coconut source)




@_coconut_tco  #431 (line in Coconut source)
def writeFile(path: str, stream: T.Any) -> T.Any:  #431 (line in Coconut source)
    """
    writeFile :: MonadResource m => FilePath -> Stream (Of String) m r -> m r
    -- in IO, or in any monad over a ResourceT, such as another stream:
    --  xs |> S.store$(S.writeFile$("a.txt")) |> S.writeFile$("b.txt") |> runResourceT
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("writeFile", _coconut_partial(_write_at, path, stream))  #437 (line in Coconut source)


# Changing streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #431 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def _elementwise(  #443 (line in Coconut source)
    on_step: _coconut.typing.Callable[[T.Any, T.Any], _Any],  #444 (line in Coconut source)
    rec: _coconut.typing.Callable[[T.Any], _Any],  #445 (line in Coconut source)
    stream: T.Any  #446 (line in Coconut source)
    ) -> _Any:  #447 (line in Coconut source)
    """through, for elements: on_step gets one, and the rest of the stream after rec."""  #448 (line in Coconut source)
    return _coconut_tail_call_of(through)(rec, lambda layer: on_step(layer.elem, layer.rest), stream)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elementwise)  #443 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #452 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #452 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #452 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def map(  #452 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_B_4],  #453 (line in Coconut source)
    stream: Stream[Of[_coconut_typevar_A_13, T.Any], _coconut_typevar_R_1]  #454 (line in Coconut source)
    ) -> Stream[Of[_coconut_typevar_B_4, T.Any], _coconut_typevar_R_1]:  #455 (line in Coconut source)
    """
    map :: Monad m => (a -> b) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(maps)(_coconut_partial(mapOf, func), stream)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #452 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #462 (line in Coconut source)
    """
    mapM :: Monad m => (a -> m b) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #466 (line in Coconut source)
        lambda x, rest: Effect(fmap(_coconut_complex_partial(_step, {1: rest}, 2, ()), func(x))), _coconut_partial(mapM, func), stream)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #462 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def sequence(stream: T.Any) -> _Any:  #471 (line in Coconut source)
    """
    sequence :: Monad m => Stream (Of (m a)) m r -> Stream (Of a) m r
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(ident, stream)  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence)  #471 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def chain(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #478 (line in Coconut source)
    """
    chain :: Monad m => (a -> m y) -> Stream (Of a) m r -> Stream (Of a) m r
    -- runs an action on each element as it goes past
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(lambda x: fmap(const(x), func(x)), stream)  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chain)  #478 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def for_(stream: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _Any:  #486 (line in Coconut source)
    """
    for :: (Monad m, Functor f) => Stream (Of a) m r -> (a -> Stream f m x) -> Stream f m r
    -- replaces each element with a stream
    """  #490 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #491 (line in Coconut source)
        lambda x, rest: (bind)(asStream(func(x)), const(rest)), _coconut_complex_partial(for_, {1: func}, 2, ()), stream)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_)  #486 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def with_(stream: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _Any:  #496 (line in Coconut source)
    """
    with :: (Monad m, Functor f) => Stream (Of a) m r -> (a -> f x) -> Stream f m r
    -- replaces each element with a step of another kind
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(maps)(lambda layer: fmap(const(layer.rest), func(layer.elem)), stream)  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #496 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def subst(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #504 (line in Coconut source)
    """
    subst :: (Monad m, Functor f) => (a -> f x) -> Stream (Of a) m r -> Stream f m r
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(with_)(stream, func)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subst)  #504 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def copy(stream: T.Any) -> _Any:  #511 (line in Coconut source)
    """
    copy :: Monad m => Stream (Of a) m r -> Stream (Of a) (Stream (Of a) m) r
    -- a stream whose actions are in a copy of it, so that two folds can go
    --  through it at once: S.each(xs) |> S.copy |> S.sum |> S.length
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(lambda layer: Effect(_step(layer.elem, Return(Step(layer)))), stream)  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copy)  #511 (line in Coconut source)


duplicate = copy  #520 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def store(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #523 (line in Coconut source)
    """
    store :: Monad m => (Stream (Of a) (Stream (Of a) m) r -> t) -> Stream (Of a) m r -> t
    -- folds a stream, leaving it to be used again:
    --  S.each(xs) |> S.store$(S.sum) |> S.store$(S.length) |> S.toList
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(func)(copy(stream))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(store)  #523 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #532 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #532 (line in Coconut source)

@_coconut_tco  #538 (line in Coconut source)
def filter(  #532 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut_typevar_A_14], bool],  #533 (line in Coconut source)
    stream: Stream[Of[_coconut_typevar_A_14, T.Any], _coconut_typevar_R_2]  #534 (line in Coconut source)
    ) -> Stream[Of[_coconut_typevar_A_14, T.Any], _coconut_typevar_R_2]:  #535 (line in Coconut source)
    """
    filter :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m r
    """  #538 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #539 (line in Coconut source)
        lambda x, rest: _step(x, rest) if pred(x) else rest, _coconut_builtin_partial(filter, pred), stream)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #532 (line in Coconut source)


@_coconut_tco  #544 (line in Coconut source)
def filterM(pred: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #544 (line in Coconut source)
    """
    filterM :: Monad m => (a -> m Bool) -> Stream (Of a) m r -> Stream (Of a) m r
    """  #547 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #548 (line in Coconut source)
        lambda x, rest: Effect(fmap(lambda keep: _step(x, rest) if keep else rest, pred(x))),  #549 (line in Coconut source)
        _coconut_partial(filterM, pred),  #550 (line in Coconut source)
        stream)  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #544 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], stream: T.Any) -> _Any:  #555 (line in Coconut source)
    """
    mapMaybe :: Monad m => (a -> Maybe b) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #558 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(lambda x, rest: _maybe_step(func(x), rest), _coconut_partial(mapMaybe, func), stream)  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #555 (line in Coconut source)


if TYPE_CHECKING:  #562 (line in Coconut source)
    @_coconut_tco  #562 (line in Coconut source)
    def _maybe_step(found: Maybe[T.Any], rest: T.Any) -> T.Any:  #562 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #562 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #562 (line in Coconut source)
                pass  #562 (line in Coconut source)
            else:  #562 (line in Coconut source)
                _coconut.match_must_be_total(found)  #562 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #565 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #564 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #564 (line in Coconut source)
            return _step(x, rest)  #564 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #565 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_1):  #565 (line in Coconut source)
            return rest  #565 (line in Coconut source)


        raise _coconut.NotImplementedError  #562 (line in Coconut source)
else:  #562 (line in Coconut source)
    @_coconut_tco  #562 (line in Coconut source)
    @_coconut_match_params('1 found, rest', {"found": 'Maybe[T.Any]', "rest": 'T.Any', "return": 'T.Any'})  #562 (line in Coconut source)
    def _maybe_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #562 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #562 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #562 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #562 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #562 (line in Coconut source)
        if not _coconut_match_check_4:  #564 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #564 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #564 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #564 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #564 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #564 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_31  #564 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #564 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32[0]  #564 (line in Coconut source)
                        if not _coconut_match_kwargs:  #564 (line in Coconut source)
                            _coconut_match_check_4 = True  #564 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #564 (line in Coconut source)
                        _coconut_match_check_4 = None  #564 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_30, Just, 'Just', 1, ())  #564 (line in Coconut source)
            if _coconut_match_check_4:  #564 (line in Coconut source)
                x = _coconut_match_set_name_x  #564 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #564 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, rest)  #564 (line in Coconut source)

        if not _coconut_match_check_4:  #565 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #565 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #565 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #565 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #565 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #565 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #565 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_34  #565 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #565 (line in Coconut source)
                        if not _coconut_match_kwargs:  #565 (line in Coconut source)
                            _coconut_match_check_4 = True  #565 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #565 (line in Coconut source)
                        _coconut_match_check_4 = None  #565 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_33, Nothing, 'Nothing', 0, ())  #565 (line in Coconut source)
            if _coconut_match_check_4:  #565 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #565 (line in Coconut source)

                return rest  #565 (line in Coconut source)



        if not _coconut_match_check_4:  #562 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maybe_step', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #562 (line in Coconut source)




@_coconut_tco  #568 (line in Coconut source)
def mapMaybeM(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #568 (line in Coconut source)
    """
    mapMaybeM :: Monad m => (a -> m (Maybe b)) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #571 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #572 (line in Coconut source)
        lambda x, rest: Effect(fmap(_coconut_complex_partial(_maybe_step, {1: rest}, 2, ()), func(x))),  #573 (line in Coconut source)
        _coconut_partial(mapMaybeM, func),  #574 (line in Coconut source)
        stream)  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeM)  #568 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def catMaybes(stream: T.Any) -> _Any:  #579 (line in Coconut source)
    """
    catMaybes :: Monad m => Stream (Of (Maybe a)) m r -> Stream (Of a) m r
    """  #582 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(ident, stream)  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catMaybes)  #579 (line in Coconut source)


@_coconut_tco  #586 (line in Coconut source)
def concat(stream: T.Any) -> _Any:  #586 (line in Coconut source)
    """
    concat :: (Monad m, Foldable f) => Stream (Of (f a)) m r -> Stream (Of a) m r
    """  #589 (line in Coconut source)
    return _coconut_tail_call_of(for_)(stream, each)  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #586 (line in Coconut source)


@_coconut_tco  #593 (line in Coconut source)
def delay(seconds: float, stream: T.Any) -> _Any:  #593 (line in Coconut source)
    """
    delay :: MonadIO m => Double -> Stream (Of a) m r -> Stream (Of a) m r
    -- waits after each element
    """  #597 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(  #598 (line in Coconut source)
        lambda x, rest: _step(  #599 (line in Coconut source)
            x, Effect(fmap(const(rest), liftIO(threadDelay(int(seconds * 10**6)))))),  #600 (line in Coconut source)
        _coconut_partial(delay, seconds),  #602 (line in Coconut source)
        stream)  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #593 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def intersperse(x: T.Any, stream: T.Any) -> _Any:  #607 (line in Coconut source)
    """
    intersperse :: Monad m => a -> Stream (Of a) m r -> Stream (Of a) m r
    """  #610 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _intersperse(x, expose(stream)))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #607 (line in Coconut source)


if TYPE_CHECKING:  #614 (line in Coconut source)
    @_coconut_tco  #614 (line in Coconut source)
    def _intersperse(sep: T.Any, stream: _Any) -> _Any:  #614 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #616 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #616 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #617 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #616 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #616 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Of)  #616 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_1))[0]  #616 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_1))[1]  #616 (line in Coconut source)
            return _step(x, _prefixed(sep, rest))  #616 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #617 (line in Coconut source)
            m = _coconut_sentinel  #617 (line in Coconut source)
            return Effect(fmap(_coconut_partial(intersperse, sep), m))  #617 (line in Coconut source)
        done = _coconut_sentinel  #618 (line in Coconut source)
        return done  #618 (line in Coconut source)


else:  #614 (line in Coconut source)
    @_coconut_tco  #614 (line in Coconut source)
    @_coconut_match_params('2 sep, stream', {"sep": 'T.Any', "stream": '_Any', "return": '_Any'})  #614 (line in Coconut source)
    def _intersperse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #614 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #614 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #614 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #614 (line in Coconut source)
        if not _coconut_match_check_5:  #616 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("sep" not in _coconut_match_kwargs):  #616 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_args[0]  #616 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #616 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #616 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Step, 'Step', 1)  # type: _coconut_matched_fields  #616 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #616 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_37[0]  #616 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_38, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #616 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Of, 'Of', 2)  # type: _coconut_matched_fields  #616 (line in Coconut source)
                            if _coconut_match_temp_39 is not None:  #616 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_39[0]  #616 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_39[1]  #616 (line in Coconut source)
                                if not _coconut_match_kwargs:  #616 (line in Coconut source)
                                    _coconut_match_check_5 = True  #616 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #616 (line in Coconut source)
                                _coconut_match_check_5 = None  #616 (line in Coconut source)
                                _coconut_match_left_out_5 = (_coconut_match_temp_38, Of, 'Of', 2, ())  #616 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #616 (line in Coconut source)
                        _coconut_match_check_5 = None  #616 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_36, Step, 'Step', 1, ())  #616 (line in Coconut source)
            if _coconut_match_check_5:  #616 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #616 (line in Coconut source)
                x = _coconut_match_set_name_x  #616 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #616 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, _prefixed(sep, rest))  #616 (line in Coconut source)

        if not _coconut_match_check_5:  #617 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("sep" not in _coconut_match_kwargs):  #617 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_args[0]  #617 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #617 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #617 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #617 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #617 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_41[0]  #617 (line in Coconut source)
                        if not _coconut_match_kwargs:  #617 (line in Coconut source)
                            _coconut_match_check_5 = True  #617 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #617 (line in Coconut source)
                        _coconut_match_check_5 = None  #617 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_40, Effect, 'Effect', 1, ())  #617 (line in Coconut source)
            if _coconut_match_check_5:  #617 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #617 (line in Coconut source)
                m = _coconut_match_set_name_m  #617 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_partial(intersperse, sep), m))  #617 (line in Coconut source)

        if not _coconut_match_check_5:  #618 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #618 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #618 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_42  #618 (line in Coconut source)
                if not _coconut_match_kwargs:  #618 (line in Coconut source)
                    _coconut_match_check_5 = True  #618 (line in Coconut source)
            if _coconut_match_check_5:  #618 (line in Coconut source)
                done = _coconut_match_set_name_done  #618 (line in Coconut source)

                return done  #618 (line in Coconut source)



        if not _coconut_match_check_5:  #614 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _intersperse', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #614 (line in Coconut source)




@_coconut_tco  #621 (line in Coconut source)
def _prefixed(sep: T.Any, stream: T.Any) -> _Any:  #621 (line in Coconut source)
    """A stream with sep before every element."""  #622 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise)(lambda x, rest: _step(sep, _step(x, rest)), _coconut_partial(_prefixed, sep), stream)  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefixed)  #621 (line in Coconut source)


@_coconut_tco  #626 (line in Coconut source)
def show(stream: T.Any) -> Stream[Of[str, T.Any], T.Any]:  #626 (line in Coconut source)
    """
    show :: (Monad m, Show a) => Stream (Of a) m r -> Stream (Of String) m r
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of(map)(_show, stream)  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show)  #626 (line in Coconut source)


@_coconut_tco  #633 (line in Coconut source)
def read(stream: T.Any) -> _Any:  #633 (line in Coconut source)
    """
    read :: (Monad m, Read a) => Stream (Of String) m r -> Stream (Of a) m r
    -- skips what can't be read
    """  #637 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(readMaybe, stream)  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #633 (line in Coconut source)


@_coconut_tco  #641 (line in Coconut source)
def wrapEffect(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #641 (line in Coconut source)
    """
    wrapEffect :: (Monad m, Functor f) => m a -> (a -> m y) -> Stream f m r -> Stream f m r
    -- runs m before the actions that lead to each step, and func on its
    --  result after them
    """  #646 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: Effect((bind)(m, (lambda x: (bind)(inspect(stream), (lambda result:  #647 (line in Coconut source)
        ((bind)(func(x), (lambda _: pure(_wrapped(m, func, result)))))))))))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapEffect)  #641 (line in Coconut source)


if TYPE_CHECKING:  #652 (line in Coconut source)
    @_coconut_tco  #652 (line in Coconut source)
    def _wrapped(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], result: Either[T.Any, T.Any]) -> _Any:  #652 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #652 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #652 (line in Coconut source)
                pass  #652 (line in Coconut source)
            else:  #652 (line in Coconut source)
                _coconut.match_must_be_total(result)  #652 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #654 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #655 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #654 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #654 (line in Coconut source)
            return Return(r)  #654 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #655 (line in Coconut source)
            layer = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #655 (line in Coconut source)
            return Step(fmap(_coconut_partial(wrapEffect, m, func), layer))  #655 (line in Coconut source)


        # Scans:


        raise _coconut.NotImplementedError  #652 (line in Coconut source)
else:  #652 (line in Coconut source)
    @_coconut_tco  #652 (line in Coconut source)
    @_coconut_match_params('3 m, func, result', {"m": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'Either[T.Any, T.Any]', "return": '_Any'})  #652 (line in Coconut source)
    def _wrapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #652 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #652 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #652 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #652 (line in Coconut source)
        if not _coconut_match_check_6:  #654 (line in Coconut source)
            if _coconut_match_args_len == 3:  #654 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2]  #654 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #654 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Left, 'Left', 1)  # type: _coconut_matched_fields  #654 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #654 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_44[0]  #654 (line in Coconut source)
                        if not _coconut_match_kwargs:  #654 (line in Coconut source)
                            _coconut_match_check_6 = True  #654 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #654 (line in Coconut source)
                        _coconut_match_check_6 = None  #654 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_43, Left, 'Left', 1, ())  #654 (line in Coconut source)
            if _coconut_match_check_6:  #654 (line in Coconut source)
                r = _coconut_match_set_name_r  #654 (line in Coconut source)

                return _coconut_tail_call_of(Return)(r)  #654 (line in Coconut source)

        if not _coconut_match_check_6:  #655 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs) and ("func" not in _coconut_match_kwargs):  #655 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #655 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #655 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2]  #655 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #655 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Right, 'Right', 1)  # type: _coconut_matched_fields  #655 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #655 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_46[0]  #655 (line in Coconut source)
                        if not _coconut_match_kwargs:  #655 (line in Coconut source)
                            _coconut_match_check_6 = True  #655 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #655 (line in Coconut source)
                        _coconut_match_check_6 = None  #655 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_45, Right, 'Right', 1, ())  #655 (line in Coconut source)
            if _coconut_match_check_6:  #655 (line in Coconut source)
                m = _coconut_match_set_name_m  #655 (line in Coconut source)
                func = _coconut_match_set_name_func  #655 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #655 (line in Coconut source)

                return _coconut_tail_call_of(Step)(fmap(_coconut_partial(wrapEffect, m, func), layer))  #655 (line in Coconut source)






        if not _coconut_match_check_6:  #652 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _wrapped', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #652 (line in Coconut source)




@_coconut_tco  #661 (line in Coconut source)
def scan(  #661 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #662 (line in Coconut source)
    begin: T.Any,  #663 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #664 (line in Coconut source)
    stream: T.Any  #665 (line in Coconut source)
    ) -> _Any:  #666 (line in Coconut source)
    """
    scan :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Stream (Of a) m r -> Stream (Of b) m r
    -- the results of a fold so far, beginning with that of nothing;
    --  Control.Foldl's purely turns a Fold into the arguments of this and fold
    """  #671 (line in Coconut source)
    return _coconut_tail_call_of(_step)(done(begin), _scanning(step, done, begin, stream))  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #661 (line in Coconut source)


@_coconut_tco  #675 (line in Coconut source)
def _scanning(  #675 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #676 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #677 (line in Coconut source)
    acc: T.Any,  #678 (line in Coconut source)
    stream: T.Any  #679 (line in Coconut source)
    ) -> _Any:  #680 (line in Coconut source)
    # (what's after an element depends on it, so that's left for _scanned)
    return _coconut_tail_call_of(Delay)(lambda: _scanned(step, done, acc, expose(stream)))  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scanning)  #675 (line in Coconut source)


if TYPE_CHECKING:  #685 (line in Coconut source)
    @_coconut_tco  #685 (line in Coconut source)
    def _scanned(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any], acc: T.Any, stream: _Any) -> _Any:  #685 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #692 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #692 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #695 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #692 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #692 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Of)  #692 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_2))[0]  #692 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_2))[1]  #692 (line in Coconut source)
            after = step(acc, x)  #693 (line in Coconut source)
            return _step(done(after), _scanning(step, done, after, rest))  #694 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #695 (line in Coconut source)
            m = _coconut_sentinel  #695 (line in Coconut source)
            return Effect(fmap(_coconut_partial(_scanning, step, done, acc), m))  #695 (line in Coconut source)
        finished = _coconut_sentinel  #696 (line in Coconut source)
        return finished  #696 (line in Coconut source)


else:  #685 (line in Coconut source)
    @_coconut_tco  #685 (line in Coconut source)
    @_coconut_match_params('4 step, done, acc, stream', {"step": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "done": '_coconut.typing.Callable[[T.Any], T.Any]', "acc": 'T.Any', "stream": '_Any', "return": '_Any'})  #685 (line in Coconut source)
    def _scanned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #685 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #685 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #685 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #685 (line in Coconut source)
        if not _coconut_match_check_7:  #692 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("step" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs):  #692 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #692 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #692 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[2]  #692 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[3]  #692 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #692 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Step, 'Step', 1)  # type: _coconut_matched_fields  #692 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #692 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48[0]  #692 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_49, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #692 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Of, 'Of', 2)  # type: _coconut_matched_fields  #692 (line in Coconut source)
                            if _coconut_match_temp_50 is not None:  #692 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_50[0]  #692 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_50[1]  #692 (line in Coconut source)
                                if not _coconut_match_kwargs:  #692 (line in Coconut source)
                                    _coconut_match_check_7 = True  #692 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #692 (line in Coconut source)
                                _coconut_match_check_7 = None  #692 (line in Coconut source)
                                _coconut_match_left_out_7 = (_coconut_match_temp_49, Of, 'Of', 2, ())  #692 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #692 (line in Coconut source)
                        _coconut_match_check_7 = None  #692 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_47, Step, 'Step', 1, ())  #692 (line in Coconut source)
            if _coconut_match_check_7:  #692 (line in Coconut source)
                step = _coconut_match_set_name_step  #692 (line in Coconut source)
                done = _coconut_match_set_name_done  #692 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #692 (line in Coconut source)
                x = _coconut_match_set_name_x  #692 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #692 (line in Coconut source)

                after = step(acc, x)  #693 (line in Coconut source)
                return _coconut_tail_call_of(_step)(done(after), _scanning(step, done, after, rest))  #694 (line in Coconut source)

        if not _coconut_match_check_7:  #695 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("step" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs):  #695 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #695 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #695 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[2]  #695 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[3]  #695 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #695 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #695 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #695 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_52[0]  #695 (line in Coconut source)
                        if not _coconut_match_kwargs:  #695 (line in Coconut source)
                            _coconut_match_check_7 = True  #695 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #695 (line in Coconut source)
                        _coconut_match_check_7 = None  #695 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_51, Effect, 'Effect', 1, ())  #695 (line in Coconut source)
            if _coconut_match_check_7:  #695 (line in Coconut source)
                step = _coconut_match_set_name_step  #695 (line in Coconut source)
                done = _coconut_match_set_name_done  #695 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #695 (line in Coconut source)
                m = _coconut_match_set_name_m  #695 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_partial(_scanning, step, done, acc), m))  #695 (line in Coconut source)

        if not _coconut_match_check_7:  #696 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("finished" in _coconut_match_kwargs)):  #696 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("finished")  #696 (line in Coconut source)
                _coconut_match_set_name_finished = _coconut_match_temp_53  #696 (line in Coconut source)
                if not _coconut_match_kwargs:  #696 (line in Coconut source)
                    _coconut_match_check_7 = True  #696 (line in Coconut source)
            if _coconut_match_check_7:  #696 (line in Coconut source)
                finished = _coconut_match_set_name_finished  #696 (line in Coconut source)

                return finished  #696 (line in Coconut source)



        if not _coconut_match_check_7:  #685 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scanned', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_7)  #685 (line in Coconut source)




@_coconut_tco  #699 (line in Coconut source)
def scanM(  #699 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #700 (line in Coconut source)
    begin: T.Any,  #701 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #702 (line in Coconut source)
    stream: T.Any  #703 (line in Coconut source)
    ) -> _Any:  #704 (line in Coconut source)
    """
    scanM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Stream (Of a) m r -> Stream (Of b) m r
    """  #707 (line in Coconut source)
    return _coconut_tail_call_of(Effect)((bind)(begin, _coconut_partial(_yield_scan, step, done, stream)))  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanM)  #699 (line in Coconut source)


@_coconut_tco  #711 (line in Coconut source)
def _yield_scan(  #711 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #712 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #713 (line in Coconut source)
    rest: T.Any,  #714 (line in Coconut source)
    acc: T.Any  #715 (line in Coconut source)
    ) -> T.Any:  #716 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_complex_partial(_step, {1: Delay(lambda: _scan_after(step, done, acc, expose(rest)))}, 2, ()), done(acc))  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_yield_scan)  #711 (line in Coconut source)


if TYPE_CHECKING:  #720 (line in Coconut source)
    @_coconut_tco  #720 (line in Coconut source)
    def _scan_after(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any], acc: T.Any, stream: _Any) -> _Any:  #720 (line in Coconut source)

        _coconut_case_fields_17 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #727 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #727 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #730 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #727 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #727 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Of)  #727 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_3))[0]  #727 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_3))[1]  #727 (line in Coconut source)
            return Effect(  #727 (line in Coconut source)
                (bind)(step(acc, x), _coconut_partial(_yield_scan, step, done, rest)))  #728 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #730 (line in Coconut source)
            m = _coconut_sentinel  #730 (line in Coconut source)
            return Effect(  #730 (line in Coconut source)
                fmap(lambda s: _scan_after(step, done, acc, expose(s)), m))  #731 (line in Coconut source)
        finished = _coconut_sentinel  #733 (line in Coconut source)
        return finished  #733 (line in Coconut source)


else:  #720 (line in Coconut source)
    @_coconut_tco  #720 (line in Coconut source)
    @_coconut_match_params('4 step, done, acc, stream', {"step": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "done": '_coconut.typing.Callable[[T.Any], T.Any]', "acc": 'T.Any', "stream": '_Any', "return": '_Any'})  #720 (line in Coconut source)
    def _scan_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #720 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #720 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #720 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #720 (line in Coconut source)
        if not _coconut_match_check_8:  #727 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("step" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs):  #727 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #727 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #727 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[2]  #727 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[3]  #727 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #727 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Step, 'Step', 1)  # type: _coconut_matched_fields  #727 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #727 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_55[0]  #727 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_56, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #727 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, Of, 'Of', 2)  # type: _coconut_matched_fields  #727 (line in Coconut source)
                            if _coconut_match_temp_57 is not None:  #727 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_57[0]  #727 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_57[1]  #727 (line in Coconut source)
                                if not _coconut_match_kwargs:  #727 (line in Coconut source)
                                    _coconut_match_check_8 = True  #727 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #727 (line in Coconut source)
                                _coconut_match_check_8 = None  #727 (line in Coconut source)
                                _coconut_match_left_out_8 = (_coconut_match_temp_56, Of, 'Of', 2, ())  #727 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #727 (line in Coconut source)
                        _coconut_match_check_8 = None  #727 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_54, Step, 'Step', 1, ())  #727 (line in Coconut source)
            if _coconut_match_check_8:  #727 (line in Coconut source)
                step = _coconut_match_set_name_step  #727 (line in Coconut source)
                done = _coconut_match_set_name_done  #727 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #727 (line in Coconut source)
                x = _coconut_match_set_name_x  #727 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #727 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(  #727 (line in Coconut source)
                    (bind)  #728 (line in Coconut source)
                    (  #727 (line in Coconut source)
                    step(acc, x), _coconut_partial(_yield_scan, step, done, rest)))  #728 (line in Coconut source)

        if not _coconut_match_check_8:  #730 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("step" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs):  #730 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #730 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #730 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[2]  #730 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3]  #730 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #730 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #730 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #730 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_59[0]  #730 (line in Coconut source)
                        if not _coconut_match_kwargs:  #730 (line in Coconut source)
                            _coconut_match_check_8 = True  #730 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #730 (line in Coconut source)
                        _coconut_match_check_8 = None  #730 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_58, Effect, 'Effect', 1, ())  #730 (line in Coconut source)
            if _coconut_match_check_8:  #730 (line in Coconut source)
                step = _coconut_match_set_name_step  #730 (line in Coconut source)
                done = _coconut_match_set_name_done  #730 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #730 (line in Coconut source)
                m = _coconut_match_set_name_m  #730 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(  #730 (line in Coconut source)
                    fmap(lambda s: _scan_after(step, done, acc, expose(s)), m))  #731 (line in Coconut source)

        if not _coconut_match_check_8:  #733 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("finished" in _coconut_match_kwargs)):  #733 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("finished")  #733 (line in Coconut source)
                _coconut_match_set_name_finished = _coconut_match_temp_60  #733 (line in Coconut source)
                if not _coconut_match_kwargs:  #733 (line in Coconut source)
                    _coconut_match_check_8 = True  #733 (line in Coconut source)
            if _coconut_match_check_8:  #733 (line in Coconut source)
                finished = _coconut_match_set_name_finished  #733 (line in Coconut source)

                return finished  #733 (line in Coconut source)



        if not _coconut_match_check_8:  #720 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scan_after', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_8)  #720 (line in Coconut source)




@_coconut_tco  #736 (line in Coconut source)
def scanned(  #736 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #737 (line in Coconut source)
    begin: T.Any,  #738 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #739 (line in Coconut source)
    stream: T.Any  #740 (line in Coconut source)
    ) -> _Any:  #741 (line in Coconut source)
    """
    scanned :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Stream (Of a) m r -> Stream (Of (a, b)) m r
    -- each element, with the result of a fold up to it
    """  #745 (line in Coconut source)
    return _coconut_tail_call_of(_scanning)(  #746 (line in Coconut source)
        lambda before, x: (x, step(before[1], x)),  #747 (line in Coconut source)
        lambda now: (now[0], done(now[1])),  #748 (line in Coconut source)
        (None, begin),  #749 (line in Coconut source)
        stream)  #750 (line in Coconut source)


# Taking parts:

#: take :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanned)  #736 (line in Coconut source)


take = takes  #757 (line in Coconut source)

#: splitAt :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m (Stream f m r)
splitAt = splitsAt  #760 (line in Coconut source)


@_coconut_tco  #763 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #763 (line in Coconut source)
    """
    span :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m (Stream (Of a) m r)
    -- the first elements that pred is true of, resulting in the rest
    """  #767 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _span(pred, expose(stream)))  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #763 (line in Coconut source)


if TYPE_CHECKING:  #771 (line in Coconut source)
    @_coconut_tco  #771 (line in Coconut source)
    def _span(pred: _coconut.typing.Callable[[T.Any], bool], stream: _Any) -> _Any:  #771 (line in Coconut source)

        _coconut_case_fields_20 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #773 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #773 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #774 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #773 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #773 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Of)  #773 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_4))[0]  #773 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_4))[1]  #773 (line in Coconut source)
            if pred(x):  #773 (line in Coconut source)
                return _step(x, span(pred, _coconut_case_rest_0))  #773 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #774 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(Effect)(stream))[0]  #774 (line in Coconut source)
            return Effect(fmap(_coconut_partial(span, pred), m))  #774 (line in Coconut source)
        _coconut_case_rest_1 = _coconut_sentinel  #775 (line in Coconut source)
        return Return(_coconut_case_rest_1)  #775 (line in Coconut source)


else:  #771 (line in Coconut source)
    @_coconut_tco  #771 (line in Coconut source)
    @_coconut_match_params('2 pred, stream', {"pred": '_coconut.typing.Callable[[T.Any], bool]', "stream": '_Any', "return": '_Any'})  #771 (line in Coconut source)
    def _span(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #771 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #771 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #771 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #771 (line in Coconut source)
        if not _coconut_match_check_9:  #773 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #773 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #773 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1]  #773 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #773 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, Step, 'Step', 1)  # type: _coconut_matched_fields  #773 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #773 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_62[0]  #773 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_63, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #773 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_63, Of, 'Of', 2)  # type: _coconut_matched_fields  #773 (line in Coconut source)
                            if _coconut_match_temp_64 is not None:  #773 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_64[0]  #773 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_64[1]  #773 (line in Coconut source)
                                if not _coconut_match_kwargs:  #773 (line in Coconut source)
                                    _coconut_match_check_9 = True  #773 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_64 is None:  #773 (line in Coconut source)
                                _coconut_match_check_9 = None  #773 (line in Coconut source)
                                _coconut_match_left_out_9 = (_coconut_match_temp_63, Of, 'Of', 2, ())  #773 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #773 (line in Coconut source)
                        _coconut_match_check_9 = None  #773 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_61, Step, 'Step', 1, ())  #773 (line in Coconut source)
            if _coconut_match_check_9:  #773 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #773 (line in Coconut source)
                x = _coconut_match_set_name_x  #773 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #773 (line in Coconut source)
                if pred(x):  #773 (line in Coconut source)

                    return _coconut_tail_call_of(_step)(x, span(pred, rest))  #773 (line in Coconut source)
                else:  #773 (line in Coconut source)
                    _coconut_match_check_9 = False  #773 (line in Coconut source)

        if not _coconut_match_check_9:  #774 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #774 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #774 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1]  #774 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #774 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #774 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #774 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_66[0]  #774 (line in Coconut source)
                        if not _coconut_match_kwargs:  #774 (line in Coconut source)
                            _coconut_match_check_9 = True  #774 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_66 is None:  #774 (line in Coconut source)
                        _coconut_match_check_9 = None  #774 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_65, Effect, 'Effect', 1, ())  #774 (line in Coconut source)
            if _coconut_match_check_9:  #774 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #774 (line in Coconut source)
                m = _coconut_match_set_name_m  #774 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_partial(span, pred), m))  #774 (line in Coconut source)

        if not _coconut_match_check_9:  #775 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #775 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #775 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_67  #775 (line in Coconut source)
                if not _coconut_match_kwargs:  #775 (line in Coconut source)
                    _coconut_match_check_9 = True  #775 (line in Coconut source)
            if _coconut_match_check_9:  #775 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #775 (line in Coconut source)

                return _coconut_tail_call_of(Return)(rest)  #775 (line in Coconut source)



        if not _coconut_match_check_9:  #771 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _span', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_9)  #771 (line in Coconut source)




@_coconut_tco  #778 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #778 (line in Coconut source)
    """
    break :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m (Stream (Of a) m r)
    """  #781 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), stream)  #782 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #778 (line in Coconut source)


@_coconut_tco  #785 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #785 (line in Coconut source)
    """
    takeWhile :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m ()
    """  #788 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(()), span(pred, stream))  #789 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #785 (line in Coconut source)


@_coconut_tco  #792 (line in Coconut source)
def takeWhileM(pred: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #792 (line in Coconut source)
    """
    takeWhileM :: Monad m => (a -> m Bool) -> Stream (Of a) m r -> Stream (Of a) m ()
    """  #795 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(()), _elementwise(  #796 (line in Coconut source)
        lambda x, rest: Effect(  #797 (line in Coconut source)
            fmap(lambda keep: _step(x, rest) if keep else Return(()), pred(x))),  #798 (line in Coconut source)
        _coconut_partial(takeWhileM, pred),  #800 (line in Coconut source)
        stream))  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileM)  #792 (line in Coconut source)


@_coconut_tco  #805 (line in Coconut source)
def drop(n: int, stream: T.Any) -> _Any:  #805 (line in Coconut source)
    """
    drop :: Monad m => Int -> Stream (Of a) m r -> Stream (Of a) m r
    """  #808 (line in Coconut source)
    if n <= 0:  #811 (line in Coconut source)
        return stream  #811 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(drop, n), lambda _, rest: drop(n - 1, rest), stream)  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #805 (line in Coconut source)


@_coconut_tco  #816 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #816 (line in Coconut source)
    """
    dropWhile :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) m r
    """  #819 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(  #820 (line in Coconut source)
        dropWhile, pred),  #821 (line in Coconut source)
        lambda x, rest: dropWhile(pred, rest) if pred(x) else _step(x, rest),  #822 (line in Coconut source)
        stream)  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #816 (line in Coconut source)


@_coconut_tco  #827 (line in Coconut source)
def _elementwise_rest(  #827 (line in Coconut source)
    rec: _coconut.typing.Callable[[T.Any], _Any],  #828 (line in Coconut source)
    on_step: _coconut.typing.Callable[[T.Any, T.Any], _Any],  #829 (line in Coconut source)
    stream: T.Any  #830 (line in Coconut source)
    ) -> _Any:  #831 (line in Coconut source)
    """_elementwise, but on_step gets the rest of the stream as it is."""  #832 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _with_rest(rec, on_step, expose(stream)))  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elementwise_rest)  #827 (line in Coconut source)


if TYPE_CHECKING:  #836 (line in Coconut source)
    @_coconut_tco  #836 (line in Coconut source)
    def _with_rest(rec: _coconut.typing.Callable[[T.Any], _Any], on_step: _coconut.typing.Callable[[T.Any, T.Any], _Any], stream: _Any) -> _Any:  #836 (line in Coconut source)

        _coconut_case_fields_23 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #838 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #838 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #839 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #838 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #838 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Of)  #838 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_5))[0]  #838 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_5))[1]  #838 (line in Coconut source)
            return on_step(x, rest)  #838 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #839 (line in Coconut source)
            m = _coconut_sentinel  #839 (line in Coconut source)
            return Effect(fmap(rec, m))  #839 (line in Coconut source)
        done = _coconut_sentinel  #840 (line in Coconut source)
        return done  #840 (line in Coconut source)


else:  #836 (line in Coconut source)
    @_coconut_tco  #836 (line in Coconut source)
    @_coconut_match_params('3 rec, on_step, stream', {"rec": '_coconut.typing.Callable[[T.Any], _Any]', "on_step": '_coconut.typing.Callable[[T.Any, T.Any], _Any]', "stream": '_Any', "return": '_Any'})  #836 (line in Coconut source)
    def _with_rest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #836 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #836 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #836 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #836 (line in Coconut source)
        if not _coconut_match_check_10:  #838 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_step" not in _coconut_match_kwargs):  #838 (line in Coconut source)
                _coconut_match_set_name_on_step = _coconut_match_args[1]  #838 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[2]  #838 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #838 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, Step, 'Step', 1)  # type: _coconut_matched_fields  #838 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #838 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_temp_69[0]  #838 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_70, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #838 (line in Coconut source)
                            _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, Of, 'Of', 2)  # type: _coconut_matched_fields  #838 (line in Coconut source)
                            if _coconut_match_temp_71 is not None:  #838 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_71[0]  #838 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_71[1]  #838 (line in Coconut source)
                                if not _coconut_match_kwargs:  #838 (line in Coconut source)
                                    _coconut_match_check_10 = True  #838 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_71 is None:  #838 (line in Coconut source)
                                _coconut_match_check_10 = None  #838 (line in Coconut source)
                                _coconut_match_left_out_10 = (_coconut_match_temp_70, Of, 'Of', 2, ())  #838 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_69 is None:  #838 (line in Coconut source)
                        _coconut_match_check_10 = None  #838 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_68, Step, 'Step', 1, ())  #838 (line in Coconut source)
            if _coconut_match_check_10:  #838 (line in Coconut source)
                on_step = _coconut_match_set_name_on_step  #838 (line in Coconut source)
                x = _coconut_match_set_name_x  #838 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #838 (line in Coconut source)

                return _coconut_tail_call_of(on_step)(x, rest)  #838 (line in Coconut source)

        if not _coconut_match_check_10:  #839 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("rec" not in _coconut_match_kwargs):  #839 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_args[0]  #839 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2]  #839 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #839 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #839 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #839 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_73[0]  #839 (line in Coconut source)
                        if not _coconut_match_kwargs:  #839 (line in Coconut source)
                            _coconut_match_check_10 = True  #839 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_73 is None:  #839 (line in Coconut source)
                        _coconut_match_check_10 = None  #839 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_72, Effect, 'Effect', 1, ())  #839 (line in Coconut source)
            if _coconut_match_check_10:  #839 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #839 (line in Coconut source)
                m = _coconut_match_set_name_m  #839 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(rec, m))  #839 (line in Coconut source)

        if not _coconut_match_check_10:  #840 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #840 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #840 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_74  #840 (line in Coconut source)
                if not _coconut_match_kwargs:  #840 (line in Coconut source)
                    _coconut_match_check_10 = True  #840 (line in Coconut source)
            if _coconut_match_check_10:  #840 (line in Coconut source)
                done = _coconut_match_set_name_done  #840 (line in Coconut source)

                return done  #840 (line in Coconut source)



        if not _coconut_match_check_10:  #836 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_rest', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_10)  #836 (line in Coconut source)




@_coconut_tco  #843 (line in Coconut source)
def next(stream: T.Any) -> T.Any:  #843 (line in Coconut source)
    """
    next :: Monad m => Stream (Of a) m r -> m (Either r (a, Stream (Of a) m r))
    -- the first element, and the rest, or the result if there aren't any
    """  #847 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(fmap, lazily), inspect(stream))  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next)  #843 (line in Coconut source)


@_coconut_tco  #851 (line in Coconut source)
def uncons(stream: T.Any) -> T.Any:  #851 (line in Coconut source)
    """
    uncons :: Monad m => Stream (Of a) m r -> m (Maybe (a, Stream (Of a) m r))
    """  #854 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #855 (line in Coconut source)
        lambda result: Just(result.x) if (isinstance)(result, Right) else nothing, next(stream))  #856 (line in Coconut source)


# Streams of streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #851 (line in Coconut source)


@_coconut_tco  #863 (line in Coconut source)
def groupBy(equals: _coconut.typing.Callable[[T.Any, T.Any], bool], stream: T.Any) -> _Any:  #863 (line in Coconut source)
    """
    groupBy :: Monad m => (a -> a -> Bool) -> Stream (Of a) m r -> Stream (Stream (Of a) m) m r
    -- a stream for each group of consecutive elements that are equal
    """  #867 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(  #868 (line in Coconut source)
        groupBy, equals),  #869 (line in Coconut source)
        lambda x, rest: Step(fmap(_coconut_partial(groupBy, equals), _step(x, span(_coconut_partial(equals, x), rest)))),  #870 (line in Coconut source)
        stream)  #871 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #863 (line in Coconut source)


@_coconut_tco  #875 (line in Coconut source)
def group(stream: T.Any) -> _Any:  #875 (line in Coconut source)
    """
    group :: (Monad m, Eq a) => Stream (Of a) m r -> Stream (Stream (Of a) m) m r
    """  #878 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), stream)  #879 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #875 (line in Coconut source)


@_coconut_tco  #882 (line in Coconut source)
def breaks(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #882 (line in Coconut source)
    """
    breaks :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Stream (Of a) m) m r
    -- the parts between the elements that pred is true of, without the empty ones
    """  #886 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(breaks, pred), lambda x, rest: (  #887 (line in Coconut source)
        breaks(pred, rest)  #888 (line in Coconut source)
        if pred(x)  #889 (line in Coconut source)
        else Step(fmap(_coconut_partial(breaks, pred), _step(x, break_(pred, rest)))))  #890 (line in Coconut source)
        , stream)  #891 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breaks)  #882 (line in Coconut source)


@_coconut_tco  #894 (line in Coconut source)
def split(x: T.Any, stream: T.Any) -> _Any:  #894 (line in Coconut source)
    """
    split :: (Eq a, Monad m) => a -> Stream (Of a) m r -> Stream (Stream (Of a) m) m r
    """  #897 (line in Coconut source)
    return _coconut_tail_call_of(breaks)(_coconut_partial((_coconut.operator.eq), x), stream)  #898 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #894 (line in Coconut source)


@_coconut_tco  #901 (line in Coconut source)
def breakWhen(  #901 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #902 (line in Coconut source)
    begin: T.Any,  #903 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #904 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #905 (line in Coconut source)
    stream: T.Any  #906 (line in Coconut source)
    ) -> _Any:  #907 (line in Coconut source)
    """
    breakWhen :: Monad m => (x -> a -> x) -> x -> (x -> b) -> (b -> Bool) -> Stream (Of a) m r -> Stream (Of a) m (Stream (Of a) m r)
    -- the elements before pred is true of what a fold makes of them
    """  #911 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _break_when(step, begin, done, pred, expose(stream)))  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakWhen)  #901 (line in Coconut source)


if TYPE_CHECKING:  #915 (line in Coconut source)
    @_coconut_tco  #915 (line in Coconut source)
    def _break_when(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], pred: _coconut.typing.Callable[[T.Any], bool], stream: _Any) -> _Any:  #915 (line in Coconut source)

        _coconut_case_fields_26 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #923 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #923 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #930 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #923 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #923 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Of)  #923 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_6))[0]  #923 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_6))[1]  #923 (line in Coconut source)
            _coconut_case_stream_0 = stream  #923 (line in Coconut source)
            after = step(acc, x)  #924 (line in Coconut source)
            return (  #925 (line in Coconut source)
                Return(_coconut_case_stream_0)  #926 (line in Coconut source)
                if pred(done(after))  #927 (line in Coconut source)
                else _step(x, breakWhen(step, after, done, pred, rest)))  #928 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #930 (line in Coconut source)
            m = _coconut_sentinel  #930 (line in Coconut source)
            return Effect(  #930 (line in Coconut source)
                fmap(_coconut_partial(breakWhen, step, acc, done, pred), m))  #931 (line in Coconut source)
        finished = _coconut_sentinel  #933 (line in Coconut source)
        return Return(finished)  #933 (line in Coconut source)


# Without duplicates:


else:  #915 (line in Coconut source)
    @_coconut_tco  #915 (line in Coconut source)
    @_coconut_match_params('0 step, acc, done, pred, stream', {"step": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "acc": 'T.Any', "done": '_coconut.typing.Callable[[T.Any], T.Any]', "pred": '_coconut.typing.Callable[[T.Any], bool]', "stream": '_Any', "return": '_Any'})  #915 (line in Coconut source)
    def _break_when(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #915 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #915 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #915 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #915 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #915 (line in Coconut source)
        if not _coconut_match_check_11:  #923 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #923 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("step" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("stream" in _coconut_match_kwargs)):  #923 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("step")  #923 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #923 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #923 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("pred")  #923 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("stream")  #923 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #923 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_75  #923 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_76  #923 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_77  #923 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_78  #923 (line in Coconut source)
                    _coconut_match_set_name_stream = _coconut_match_temp_79  #923 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_79, Step, 'Step', 1)  # type: _coconut_matched_fields  #923 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #923 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_match_temp_80[0]  #923 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_81, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #923 (line in Coconut source)
                            _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, Of, 'Of', 2)  # type: _coconut_matched_fields  #923 (line in Coconut source)
                            if _coconut_match_temp_82 is not None:  #923 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_82[0]  #923 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_82[1]  #923 (line in Coconut source)
                                if not _coconut_match_kwargs:  #923 (line in Coconut source)
                                    _coconut_match_check_11 = True  #923 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_82 is None:  #923 (line in Coconut source)
                                _coconut_match_check_11 = None  #923 (line in Coconut source)
                                _coconut_match_left_out_11 = (_coconut_match_temp_81, Of, 'Of', 2, ())  #923 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_80 is None:  #923 (line in Coconut source)
                        _coconut_match_check_11 = None  #923 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_79, Step, 'Step', 1, ())  #923 (line in Coconut source)
            if _coconut_match_check_11:  #923 (line in Coconut source)
                step = _coconut_match_set_name_step  #923 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #923 (line in Coconut source)
                done = _coconut_match_set_name_done  #923 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #923 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #923 (line in Coconut source)
                x = _coconut_match_set_name_x  #923 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #923 (line in Coconut source)

                after = step(acc, x)  #924 (line in Coconut source)
                if pred(done(after)):  #927 (line in Coconut source)
                    return _coconut_tail_call_of(Return)(stream)  #926 (line in Coconut source)
                return _coconut_tail_call_of(_step)(x, breakWhen(step, after, done, pred, rest))  #928 (line in Coconut source)

        if not _coconut_match_check_11:  #930 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #930 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("step" not in _coconut_match_kwargs) and ("acc" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs) and ("pred" not in _coconut_match_kwargs):  #930 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #930 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[1]  #930 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[2]  #930 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[3]  #930 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[4]  #930 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_83, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #930 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #930 (line in Coconut source)
                    if _coconut_match_temp_84 is not None:  #930 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_84[0]  #930 (line in Coconut source)
                        if not _coconut_match_kwargs:  #930 (line in Coconut source)
                            _coconut_match_check_11 = True  #930 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_84 is None:  #930 (line in Coconut source)
                        _coconut_match_check_11 = None  #930 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_83, Effect, 'Effect', 1, ())  #930 (line in Coconut source)
            if _coconut_match_check_11:  #930 (line in Coconut source)
                step = _coconut_match_set_name_step  #930 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #930 (line in Coconut source)
                done = _coconut_match_set_name_done  #930 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #930 (line in Coconut source)
                m = _coconut_match_set_name_m  #930 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(  #930 (line in Coconut source)
                    fmap(_coconut_partial(breakWhen, step, acc, done, pred), m))  #931 (line in Coconut source)

        if not _coconut_match_check_11:  #933 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #933 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 4) != ("finished" in _coconut_match_kwargs)):  #933 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("finished")  #933 (line in Coconut source)
                _coconut_match_set_name_finished = _coconut_match_temp_85  #933 (line in Coconut source)
                if not _coconut_match_kwargs:  #933 (line in Coconut source)
                    _coconut_match_check_11 = True  #933 (line in Coconut source)
            if _coconut_match_check_11:  #933 (line in Coconut source)
                finished = _coconut_match_set_name_finished  #933 (line in Coconut source)

                return _coconut_tail_call_of(Return)(finished)  #933 (line in Coconut source)






        if not _coconut_match_check_11:  #915 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _break_when', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_11 is None and _coconut_match_left_out_11)  #915 (line in Coconut source)




@_coconut_tco  #939 (line in Coconut source)
def nubOrdOn(key: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #939 (line in Coconut source)
    """
    nubOrdOn :: (Monad m, Ord b) => (a -> b) -> Stream (Of a) m r -> Stream (Of a) m r
    -- only the first element with each key, which are all remembered (they
    --  only have to be hashable here)
    """  #944 (line in Coconut source)
    return _coconut_tail_call_of(_nub)(key, None, stream)  #945 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrdOn)  #939 (line in Coconut source)


def _slot(k: T.Any) -> int:  #948 (line in Coconut source)
    return hash(k) % 2**40  #948 (line in Coconut source)


# (seen is a persistent map from hashes to the keys with them, since adding to
# a frozenset would copy all of it)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slot)  #948 (line in Coconut source)


@_coconut_tco  #953 (line in Coconut source)
def _nub(key: _coconut.typing.Callable[[T.Any], T.Any], seen: _inttree.Tree, stream: T.Any) -> _Any:  #953 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(  #954 (line in Coconut source)
        _nub, key, seen), lambda x, rest: _nub_seen(key, seen, x, key(x), rest), stream)  #955 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nub)  #953 (line in Coconut source)


@_coconut_tco  #959 (line in Coconut source)
def _nub_seen(  #959 (line in Coconut source)
    key: _coconut.typing.Callable[[T.Any], T.Any],  #960 (line in Coconut source)
    seen: _inttree.Tree,  #961 (line in Coconut source)
    x: T.Any,  #962 (line in Coconut source)
    k: T.Any,  #963 (line in Coconut source)
    rest: T.Any  #964 (line in Coconut source)
    ) -> _Any:  #965 (line in Coconut source)
    return _coconut_tail_call_of(_nub_step)(key, seen, x, k, _inttree.lookup(_slot(k), seen, ()), rest)  #966 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nub_seen)  #959 (line in Coconut source)


if TYPE_CHECKING:  #969 (line in Coconut source)
    @_coconut_tco  #969 (line in Coconut source)
    def _nub_step(key: _coconut.typing.Callable[[T.Any], T.Any], seen: _inttree.Tree, x: T.Any, k: T.Any, same_hash: T.Tuple[T.Any, ...], rest: T.Any) -> _Any:  #969 (line in Coconut source)

        _coconut_case_k_0 = k  #978 (line in Coconut source)
        _coconut_case_rest_2 = rest  #978 (line in Coconut source)
        if _coconut_case_k_0 in same_hash:  #978 (line in Coconut source)
            return _nub(key, seen, _coconut_case_rest_2)  #978 (line in Coconut source)
        return _step(x, _nub(key, _inttree.insert(_slot(k), (*same_hash, k), seen), rest))  #980 (line in Coconut source)


else:  #969 (line in Coconut source)
    @_coconut_tco  #969 (line in Coconut source)
    @_coconut_match_params('0 key, seen, x, k, same_hash, rest', {"key": '_coconut.typing.Callable[[T.Any], T.Any]', "seen": '_inttree.Tree', "x": 'T.Any', "k": 'T.Any', "same_hash": 'T.Tuple[T.Any, ...]', "rest": 'T.Any', "return": '_Any'})  #969 (line in Coconut source)
    def _nub_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #969 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #969 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #969 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #969 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #969 (line in Coconut source)
        if not _coconut_match_check_12:  #978 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #978 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 6) and ("key" not in _coconut_match_kwargs) and ("seen" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("same_hash" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("rest" in _coconut_match_kwargs)):  #978 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #978 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_args[1]  #978 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("k")  #978 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("same_hash")  #978 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("rest")  #978 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_86  #978 (line in Coconut source)
                _coconut_match_set_name_same_hash = _coconut_match_temp_87  #978 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_88  #978 (line in Coconut source)
                if not _coconut_match_kwargs:  #978 (line in Coconut source)
                    _coconut_match_check_12 = True  #978 (line in Coconut source)
            if _coconut_match_check_12:  #978 (line in Coconut source)
                key = _coconut_match_set_name_key  #978 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #978 (line in Coconut source)
                k = _coconut_match_set_name_k  #978 (line in Coconut source)
                same_hash = _coconut_match_set_name_same_hash  #978 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #978 (line in Coconut source)
                if k in same_hash:  #978 (line in Coconut source)

                    return _coconut_tail_call_of(_nub)(key, seen, rest)  #978 (line in Coconut source)
                else:  #978 (line in Coconut source)
                    _coconut_match_check_12 = False  #978 (line in Coconut source)

        if not _coconut_match_check_12:  #979 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #979 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len <= 6) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("seen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("same_hash" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("rest" in _coconut_match_kwargs)):  #979 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #979 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("seen")  #979 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #979 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("k")  #979 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("same_hash")  #979 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("rest")  #979 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_89  #979 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_90  #979 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_91  #979 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_92  #979 (line in Coconut source)
                _coconut_match_set_name_same_hash = _coconut_match_temp_93  #979 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_94  #979 (line in Coconut source)
                if not _coconut_match_kwargs:  #979 (line in Coconut source)
                    _coconut_match_check_12 = True  #979 (line in Coconut source)
            if _coconut_match_check_12:  #979 (line in Coconut source)
                key = _coconut_match_set_name_key  #979 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #979 (line in Coconut source)
                x = _coconut_match_set_name_x  #979 (line in Coconut source)
                k = _coconut_match_set_name_k  #979 (line in Coconut source)
                same_hash = _coconut_match_set_name_same_hash  #979 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #979 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, _nub(key, _inttree.insert(_slot(k), (*same_hash, k), seen), rest))  #980 (line in Coconut source)



        if _coconut_match_check_12 is False:  #969 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nub_step', _coconut_match_args, _coconut_match_kwargs)  #969 (line in Coconut source)




nubOrd = _coconut_partial(nubOrdOn, ident)  #983 (line in Coconut source)
nubIntOn = nubOrdOn  #984 (line in Coconut source)
nubInt = nubOrd  #985 (line in Coconut source)


# Windows:


@_coconut_tco  #991 (line in Coconut source)
def slidingWindow(n: int, stream: T.Any) -> _Any:  #991 (line in Coconut source)
    """
    slidingWindow :: Monad m => Int -> Stream (Of a) m b -> Stream (Of (Seq a)) m b
    -- each n consecutive elements, as a tuple (or, if there aren't n, all of them)
    """  #995 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _fill_window(max(1, n), (), stream))  #996 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindow)  #991 (line in Coconut source)


@_coconut_tco  #999 (line in Coconut source)
def _fill_window(n: int, window: T.Tuple[T.Any, ...], stream: T.Any) -> _Any:  #999 (line in Coconut source)
    return _coconut_tail_call_of(_window_step)(n, window, expose(stream))  #1000 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill_window)  #999 (line in Coconut source)


if TYPE_CHECKING:  #1003 (line in Coconut source)
    @_coconut_tco  #1003 (line in Coconut source)
    def _window_step(n: int, window: T.Tuple[T.Any, ...], stream: _Any) -> _Any:  #1003 (line in Coconut source)

        _coconut_case_fields_29 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #1005 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1005 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #1011 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1011 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1012 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #1008 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #1008 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Of)  #1008 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_7))[0]  #1008 (line in Coconut source)
            _coconut_case_rest_3 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_7))[1]  #1008 (line in Coconut source)
            if len(window) + 1 == n:  #1009 (line in Coconut source)
                return _step((*window, _coconut_case_x_2), _slide((*window, _coconut_case_x_2), _coconut_case_rest_3))  #1010 (line in Coconut source)
        if _coconut.isinstance(stream, Step) and _coconut.bool():  #1011 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(stream))[0]  #1011 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Of)  #1011 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_8))[0]  #1011 (line in Coconut source)
            _coconut_case_rest_4 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_8))[1]  #1011 (line in Coconut source)
            return _fill_window(n, (*window, _coconut_case_x_3), _coconut_case_rest_4)  #1011 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #1012 (line in Coconut source)
            m = _coconut_sentinel  #1012 (line in Coconut source)
            return Effect(  #1012 (line in Coconut source)
                fmap(lambda s: Delay(lambda: _fill_window(n, window, s)), m))  #1013 (line in Coconut source)
        done = _coconut_sentinel  #1015 (line in Coconut source)
        return _step(window, done)  #1015 (line in Coconut source)


else:  #1003 (line in Coconut source)
    @_coconut_tco  #1003 (line in Coconut source)
    @_coconut_match_params('3 n, window, stream', {"n": 'int', "window": 'T.Tuple[T.Any, ...]', "stream": '_Any', "return": '_Any'})  #1003 (line in Coconut source)
    def _window_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1003 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #1003 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1003 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1003 (line in Coconut source)
        if not TYPE_CHECKING:  #1003 (line in Coconut source)
            _coconut_match_temp_95 = _coconut_match_temp_96 = _coconut_sentinel  #1003 (line in Coconut source)
        if not _coconut_match_check_13:  #1005 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("window" not in _coconut_match_kwargs):  #1005 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #1005 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_args[1]  #1005 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[2]  #1005 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_97,  #1005 (line in Coconut source)
                    Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #1008 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_fields(_coconut_match_temp_97, Step, 'Step', 1)  # type: _coconut_matched_fields  #1005 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #1005 (line in Coconut source)
                        _coconut_match_temp_98 = _coconut_match_temp_95[0]  #1005 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_98, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #1005 (line in Coconut source)
                            _coconut_match_temp_96 = _coconut_match_fields(_coconut_match_temp_98, Of, 'Of', 2)  # type: _coconut_matched_fields  #1005 (line in Coconut source)
                            if _coconut_match_temp_96 is not None:  #1005 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_96[0]  #1005 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_96[1]  #1005 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1005 (line in Coconut source)
                                    _coconut_match_check_13 = True  #1005 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_96 is None:  #1005 (line in Coconut source)
                                _coconut_match_check_13 = None  #1005 (line in Coconut source)
                                _coconut_match_left_out_12 = (_coconut_match_temp_98, Of, 'Of', 2, ())  #1005 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_95 is None:  #1005 (line in Coconut source)
                        _coconut_match_check_13 = None  #1005 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_97, Step, 'Step', 1, ())  #1005 (line in Coconut source)
            if _coconut_match_check_13:  #1005 (line in Coconut source)
                n = _coconut_match_set_name_n  #1005 (line in Coconut source)
                window = _coconut_match_set_name_window  #1005 (line in Coconut source)
                x = _coconut_match_set_name_x  #1005 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1005 (line in Coconut source)
                if len(window) + 1 == n:  #1009 (line in Coconut source)

                    return _coconut_tail_call_of(_step)((*window, x), _slide((*window, x), rest))  #1010 (line in Coconut source)
                else:  #1009 (line in Coconut source)
                    _coconut_match_check_13 = False  #1005 (line in Coconut source)

        if not _coconut_match_check_13:  #1011 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("window" not in _coconut_match_kwargs):  #1011 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #1011 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_args[1]  #1011 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[2]  #1011 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_95 is _coconut_match_temp_99 or _coconut.isinstance(_coconut_match_temp_99, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step))):  #1011 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_fields(_coconut_match_temp_99, Step, 'Step', 1) if TYPE_CHECKING or _coconut_match_temp_95 is not _coconut_match_temp_99 else _coconut_match_temp_99  # type: _coconut_matched_fields  #1011 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #1011 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_match_temp_100[0]  #1011 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_96 is _coconut_match_temp_101 or _coconut.isinstance(_coconut_match_temp_101, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of))):  #1011 (line in Coconut source)
                            _coconut_match_temp_102 = _coconut_match_fields(_coconut_match_temp_101, Of, 'Of', 2) if TYPE_CHECKING or _coconut_match_temp_96 is not _coconut_match_temp_101 else _coconut_match_temp_101  # type: _coconut_matched_fields  #1011 (line in Coconut source)
                            if _coconut_match_temp_102 is not None:  #1011 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_102[0]  #1011 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_102[1]  #1011 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1011 (line in Coconut source)
                                    _coconut_match_check_13 = True  #1011 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_102 is None:  #1011 (line in Coconut source)
                                _coconut_match_check_13 = None  #1011 (line in Coconut source)
                                _coconut_match_left_out_12 = (_coconut_match_temp_101, Of, 'Of', 2, ())  #1011 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_100 is None:  #1011 (line in Coconut source)
                        _coconut_match_check_13 = None  #1011 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_99, Step, 'Step', 1, ())  #1011 (line in Coconut source)
            if _coconut_match_check_13:  #1011 (line in Coconut source)
                n = _coconut_match_set_name_n  #1011 (line in Coconut source)
                window = _coconut_match_set_name_window  #1011 (line in Coconut source)
                x = _coconut_match_set_name_x  #1011 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1011 (line in Coconut source)

                return _coconut_tail_call_of(_fill_window)(n, (*window, x), rest)  #1011 (line in Coconut source)

        if not _coconut_match_check_13:  #1012 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("window" not in _coconut_match_kwargs):  #1012 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #1012 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_args[1]  #1012 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[2]  #1012 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_103, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #1012 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_fields(_coconut_match_temp_103, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1012 (line in Coconut source)
                    if _coconut_match_temp_104 is not None:  #1012 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_104[0]  #1012 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1012 (line in Coconut source)
                            _coconut_match_check_13 = True  #1012 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_104 is None:  #1012 (line in Coconut source)
                        _coconut_match_check_13 = None  #1012 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_103, Effect, 'Effect', 1, ())  #1012 (line in Coconut source)
            if _coconut_match_check_13:  #1012 (line in Coconut source)
                n = _coconut_match_set_name_n  #1012 (line in Coconut source)
                window = _coconut_match_set_name_window  #1012 (line in Coconut source)
                m = _coconut_match_set_name_m  #1012 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(  #1012 (line in Coconut source)
                    fmap(lambda s: Delay(lambda: _fill_window(n, window, s)), m))  #1013 (line in Coconut source)

        if not _coconut_match_check_13:  #1015 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("window" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #1015 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("window")  #1015 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #1015 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_temp_105  #1015 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_106  #1015 (line in Coconut source)
                if not _coconut_match_kwargs:  #1015 (line in Coconut source)
                    _coconut_match_check_13 = True  #1015 (line in Coconut source)
            if _coconut_match_check_13:  #1015 (line in Coconut source)
                window = _coconut_match_set_name_window  #1015 (line in Coconut source)
                done = _coconut_match_set_name_done  #1015 (line in Coconut source)

                return _coconut_tail_call_of(_step)(window, done)  #1015 (line in Coconut source)



        if not _coconut_match_check_13:  #1003 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _window_step', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_13 is None and _coconut_match_left_out_12)  #1003 (line in Coconut source)




@_coconut_tco  #1018 (line in Coconut source)
def _slide(window: T.Tuple[T.Any, ...], stream: T.Any) -> _Any:  #1018 (line in Coconut source)
    return _coconut_tail_call_of(_elementwise_rest)(_coconut_partial(  #1018 (line in Coconut source)
        _slide, window),  #1019 (line in Coconut source)
        lambda x, rest: _step((*window[1:], x), _slide((*window[1:], x), rest)),  #1020 (line in Coconut source)
        stream)  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slide)  #1018 (line in Coconut source)


@_coconut_tco  #1025 (line in Coconut source)
def _best_of_window(better: _coconut.typing.Callable[[T.Any, T.Any], bool], n: int, stream: T.Any) -> _Any:  #1025 (line in Coconut source)
    """Of each window, the element that nothing after it is better than."""  #1026 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(  #1027 (line in Coconut source)
        lambda window: Just(  #1028 (line in Coconut source)
            reduce(lambda x, y: y if better(y, x) else x, window)  #1029 (line in Coconut source)
        ) if window else nothing,  #1030 (line in Coconut source)
        slidingWindow(n, stream))  #1031 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_of_window)  #1025 (line in Coconut source)


@_coconut_tco  #1035 (line in Coconut source)
def slidingWindowMinBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], n: int, stream: T.Any) -> _Any:  #1035 (line in Coconut source)
    """
    slidingWindowMinBy :: Monad m => (a -> a -> Ordering) -> Int -> Stream (Of a) m b -> Stream (Of a) m b
    """  #1038 (line in Coconut source)
    return _coconut_tail_call_of(_best_of_window)(lambda new, old: cmp(old, new) == GT(), n, stream)  #1039 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMinBy)  #1035 (line in Coconut source)


@_coconut_tco  #1042 (line in Coconut source)
def slidingWindowMaxBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], n: int, stream: T.Any) -> _Any:  #1042 (line in Coconut source)
    """
    slidingWindowMaxBy :: Monad m => (a -> a -> Ordering) -> Int -> Stream (Of a) m b -> Stream (Of a) m b
    -- the last of them, if several are the greatest
    """  #1046 (line in Coconut source)
    return _coconut_tail_call_of(_best_of_window)(lambda new, old: cmp(old, new) != GT(), n, stream)  #1047 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMaxBy)  #1042 (line in Coconut source)


@_coconut_tco  #1050 (line in Coconut source)
def slidingWindowMinOn(key: _coconut.typing.Callable[[T.Any], T.Any], n: int, stream: T.Any) -> _Any:  #1050 (line in Coconut source)
    """
    slidingWindowMinOn :: (Monad m, Ord p) => (a -> p) -> Int -> Stream (Of a) m b -> Stream (Of a) m b
    """  #1053 (line in Coconut source)
    return _coconut_tail_call_of(slidingWindowMinBy)(lambda x, y: compare(key(x), key(y)), n, stream)  #1054 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMinOn)  #1050 (line in Coconut source)


@_coconut_tco  #1057 (line in Coconut source)
def slidingWindowMaxOn(key: _coconut.typing.Callable[[T.Any], T.Any], n: int, stream: T.Any) -> _Any:  #1057 (line in Coconut source)
    """
    slidingWindowMaxOn :: (Monad m, Ord p) => (a -> p) -> Int -> Stream (Of a) m b -> Stream (Of a) m b
    """  #1060 (line in Coconut source)
    return _coconut_tail_call_of(slidingWindowMaxBy)(lambda x, y: compare(key(x), key(y)), n, stream)  #1061 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMaxOn)  #1057 (line in Coconut source)


@_coconut_tco  #1064 (line in Coconut source)
def slidingWindowMin(n: int, stream: T.Any) -> _Any:  #1064 (line in Coconut source)
    """
    slidingWindowMin :: (Monad m, Ord a) => Int -> Stream (Of a) m b -> Stream (Of a) m b
    -- the least of each n consecutive elements
    """  #1068 (line in Coconut source)
    return _coconut_tail_call_of(slidingWindowMinBy)(compare, n, stream)  #1069 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMin)  #1064 (line in Coconut source)


@_coconut_tco  #1072 (line in Coconut source)
def slidingWindowMax(n: int, stream: T.Any) -> _Any:  #1072 (line in Coconut source)
    """
    slidingWindowMax :: (Monad m, Ord a) => Int -> Stream (Of a) m b -> Stream (Of a) m b
    """  #1075 (line in Coconut source)
    return _coconut_tail_call_of(slidingWindowMaxBy)(compare, n, stream)  #1076 (line in Coconut source)


# Two kinds of elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slidingWindowMax)  #1072 (line in Coconut source)


if TYPE_CHECKING:  #1082 (line in Coconut source)
    @_coconut_tco  #1082 (line in Coconut source)
    def _side(is_right: bool, x: T.Any) -> Sum:  #1082 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #1082 (line in Coconut source)
            if is_right is True or is_right is False:  #1082 (line in Coconut source)
                pass  #1082 (line in Coconut source)
            else:  #1082 (line in Coconut source)
                _coconut.match_must_be_total(is_right)  #1082 (line in Coconut source)
        if _coconut.isinstance(is_right, _coconut.bool) and is_right is True:  #1084 (line in Coconut source)
            return InR(x)  #1084 (line in Coconut source)
        if _coconut.isinstance(is_right, _coconut.bool) and is_right is False:  #1085 (line in Coconut source)
            return InL(x)  #1085 (line in Coconut source)


        raise _coconut.NotImplementedError  #1082 (line in Coconut source)
else:  #1082 (line in Coconut source)
    @_coconut_tco  #1082 (line in Coconut source)
    @_coconut_match_params('1 is_right, x', {"is_right": 'bool', "x": 'T.Any', "return": 'Sum'})  #1082 (line in Coconut source)
    def _side(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1082 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #1082 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1082 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1082 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1082 (line in Coconut source)
        if not _coconut_match_check_14:  #1084 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1084 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #1084 (line in Coconut source)
                if _coconut_match_args[0] is True:  #1084 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #1084 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_107  #1084 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1084 (line in Coconut source)
                        _coconut_match_check_14 = True  #1084 (line in Coconut source)
            if _coconut_match_check_14:  #1084 (line in Coconut source)
                x = _coconut_match_set_name_x  #1084 (line in Coconut source)

                return _coconut_tail_call_of(InR)(x)  #1084 (line in Coconut source)

        if not _coconut_match_check_14:  #1085 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1085 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #1085 (line in Coconut source)
                if _coconut_match_args[0] is False:  #1085 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #1085 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_108  #1085 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1085 (line in Coconut source)
                        _coconut_match_check_14 = True  #1085 (line in Coconut source)
            if _coconut_match_check_14:  #1085 (line in Coconut source)
                x = _coconut_match_set_name_x  #1085 (line in Coconut source)

                return _coconut_tail_call_of(InL)(x)  #1085 (line in Coconut source)



        if _coconut_match_check_14 is False:  #1082 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _side', _coconut_match_args, _coconut_match_kwargs)  #1082 (line in Coconut source)




@_coconut_tco  #1088 (line in Coconut source)
def distinguish(pred: _coconut.typing.Callable[[T.Any], bool], pair: Of[T.Any, T.Any]) -> Sum:  #1088 (line in Coconut source)
    """
    distinguish :: (a -> Bool) -> Of a r -> Sum (Of a) (Of a) r
    -- for use with maps, and then separate or groups
    """  #1092 (line in Coconut source)
    return _coconut_tail_call_of(_side)(bool(pred(pair.elem)), pair)  #1093 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinguish)  #1088 (line in Coconut source)


if TYPE_CHECKING:  #1096 (line in Coconut source)
    @_coconut_tco  #1096 (line in Coconut source)
    def eitherToSum(pair: Of[Either[T.Any, T.Any], T.Any]) -> Sum:  #1096 (line in Coconut source)
        """
    eitherToSum :: Of (Either a b) r -> Sum (Of a) (Of b) r
    """  #1096 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #1096 (line in Coconut source)
            if _coconut.isinstance(pair, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1096 (line in Coconut source)
                _coconut_exhaustiveness_field_4 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(pair))[0]  #1096 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #1096 (line in Coconut source)
                    pass  #1096 (line in Coconut source)
                else:  #1096 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #1096 (line in Coconut source)
            else:  #1096 (line in Coconut source)
                _coconut.match_must_be_total(pair)  #1096 (line in Coconut source)
        _coconut_case_fields_34 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1101 (line in Coconut source)
        _coconut_case_fields_35 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #1101 (line in Coconut source)
        _coconut_case_fields_36 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1102 (line in Coconut source)
        _coconut_case_fields_37 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #1102 (line in Coconut source)
        if _coconut.isinstance(pair, Of) and _coconut.bool():  #1101 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(pair))[0]  #1101 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, Left)  #1101 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_9))[0]  #1101 (line in Coconut source)
            _coconut_case_rest_5 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(pair))[1]  #1101 (line in Coconut source)
            return InL(Of(_coconut_case_x_4, _coconut_case_rest_5))  #1101 (line in Coconut source)
        if _coconut.isinstance(pair, Of) and _coconut.bool():  #1102 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(pair))[0]  #1102 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, Right)  #1102 (line in Coconut source)
            _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_10))[0]  #1102 (line in Coconut source)
            _coconut_case_rest_6 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(pair))[1]  #1102 (line in Coconut source)
            return InR(Of(_coconut_case_x_5, _coconut_case_rest_6))  #1102 (line in Coconut source)


        raise _coconut.NotImplementedError  #1096 (line in Coconut source)
else:  #1096 (line in Coconut source)
    @_coconut_tco  #1096 (line in Coconut source)
    @_coconut_match_params('1 pair', {"pair": 'Of[Either[T.Any, T.Any], T.Any]', "return": 'Sum'})  #1096 (line in Coconut source)
    def eitherToSum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1096 (line in Coconut source)
        """
    eitherToSum :: Of (Either a b) r -> Sum (Of a) (Of b) r
    """  #1096 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #1096 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1096 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1096 (line in Coconut source)
        if not TYPE_CHECKING:  #1096 (line in Coconut source)
            _coconut_match_temp_109 = _coconut_sentinel  #1096 (line in Coconut source)
        if not _coconut_match_check_15:  #1101 (line in Coconut source)
            if not TYPE_CHECKING:  #1101 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of))) if _coconut_match_args_len == 1 else False  #1101 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #1101 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1101 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_args[0]  #1101 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_110, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of))):  #1101 (line in Coconut source)
                        _coconut_match_temp_109 = _coconut_match_fields(_coconut_match_temp_110, Of, 'Of', 2)  # type: _coconut_matched_fields  #1101 (line in Coconut source)
                        if _coconut_match_temp_109 is not None:  #1101 (line in Coconut source)
                            _coconut_match_temp_111 = _coconut_match_temp_109[0]  #1101 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_109[1]  #1101 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_111, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #1101 (line in Coconut source)
                                _coconut_match_temp_112 = _coconut_match_fields(_coconut_match_temp_111, Left, 'Left', 1)  # type: _coconut_matched_fields  #1101 (line in Coconut source)
                                if _coconut_match_temp_112 is not None:  #1101 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_112[0]  #1101 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #1101 (line in Coconut source)
                                        _coconut_match_check_15 = True  #1101 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_112 is None:  #1101 (line in Coconut source)
                                    _coconut_match_check_15 = None  #1101 (line in Coconut source)
                                    _coconut_match_left_out_13 = (_coconut_match_temp_111, Left, 'Left', 1, ())  #1101 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_109 is None:  #1101 (line in Coconut source)
                            _coconut_match_check_15 = None  #1101 (line in Coconut source)
                            _coconut_match_left_out_13 = (_coconut_match_temp_110, Of, 'Of', 2, ())  #1101 (line in Coconut source)
                if _coconut_match_check_15:  #1101 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1101 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #1101 (line in Coconut source)

                    return _coconut_tail_call_of(InL)(Of(x, rest))  #1101 (line in Coconut source)

        if not _coconut_match_check_15:  #1102 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #1102 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1102 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[0]  #1102 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_113, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of))):  #1102 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_fields(_coconut_match_temp_113, Of, 'Of', 2) if TYPE_CHECKING or _coconut_match_temp_109 is not _coconut_match_temp_113 else _coconut_match_temp_113  # type: _coconut_matched_fields  #1102 (line in Coconut source)
                        if _coconut_match_temp_114 is not None:  #1102 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut_match_temp_114[0]  #1102 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_114[1]  #1102 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_115, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #1102 (line in Coconut source)
                                _coconut_match_temp_116 = _coconut_match_fields(_coconut_match_temp_115, Right, 'Right', 1)  # type: _coconut_matched_fields  #1102 (line in Coconut source)
                                if _coconut_match_temp_116 is not None:  #1102 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_116[0]  #1102 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #1102 (line in Coconut source)
                                        _coconut_match_check_15 = True  #1102 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_116 is None:  #1102 (line in Coconut source)
                                    _coconut_match_check_15 = None  #1102 (line in Coconut source)
                                    _coconut_match_left_out_13 = (_coconut_match_temp_115, Right, 'Right', 1, ())  #1102 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_114 is None:  #1102 (line in Coconut source)
                            _coconut_match_check_15 = None  #1102 (line in Coconut source)
                            _coconut_match_left_out_13 = (_coconut_match_temp_113, Of, 'Of', 2, ())  #1102 (line in Coconut source)
                if _coconut_match_check_15:  #1102 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1102 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #1102 (line in Coconut source)

                    return _coconut_tail_call_of(InR)(Of(x, rest))  #1102 (line in Coconut source)



        if not _coconut_match_check_15:  #1096 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherToSum', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_15 is None and _coconut_match_left_out_13)  #1096 (line in Coconut source)




if TYPE_CHECKING:  #1105 (line in Coconut source)
    @_coconut_tco  #1105 (line in Coconut source)
    def sumToEither(pair: Sum) -> Of[Either[T.Any, T.Any], T.Any]:  #1105 (line in Coconut source)
        """
    sumToEither :: Sum (Of a) (Of b) r -> Of (Either a b) r
    """  #1105 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #1105 (line in Coconut source)
            if _coconut.isinstance(pair, _coconut.unhandled_data_type(InL, 1)[0] or InL) and _coconut.isinstance(pair, _coconut.unhandled_data_type(InR, 1)[0] or InR):  #1105 (line in Coconut source)
                pass  #1105 (line in Coconut source)
            elif _coconut.isinstance(pair, _coconut.unhandled_data_type(InL, 1)[0] or InL):  #1105 (line in Coconut source)
                _coconut.match_unhandled(pair)  #1105 (line in Coconut source)
                _coconut_exhaustiveness_field_5 = _coconut.data_fields_tuple(_coconut.fields_of(InL)(pair))[0]  #1105 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1105 (line in Coconut source)
                    pass  #1105 (line in Coconut source)
                else:  #1105 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_5)  #1105 (line in Coconut source)
            elif _coconut.isinstance(pair, _coconut.unhandled_data_type(InR, 1)[0] or InR):  #1105 (line in Coconut source)
                _coconut.match_unhandled(pair)  #1105 (line in Coconut source)
                _coconut_exhaustiveness_field_6 = _coconut.data_fields_tuple(_coconut.fields_of(InR)(pair))[0]  #1105 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_6, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1105 (line in Coconut source)
                    pass  #1105 (line in Coconut source)
                else:  #1105 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_6)  #1105 (line in Coconut source)
            else:  #1105 (line in Coconut source)
                _coconut.match_must_be_total(pair)  #1105 (line in Coconut source)
        _coconut_case_fields_38 = _coconut_match_fields(None, InL, 'InL', 1)  # type: _coconut_matched_fields  #1110 (line in Coconut source)
        _coconut_case_fields_39 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1110 (line in Coconut source)
        _coconut_case_fields_40 = _coconut_match_fields(None, InR, 'InR', 1)  # type: _coconut_matched_fields  #1111 (line in Coconut source)
        _coconut_case_fields_41 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1111 (line in Coconut source)
        if _coconut.isinstance(pair, InL) and _coconut.bool():  #1110 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(InL)(pair))[0]  #1110 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, Of)  #1110 (line in Coconut source)
            _coconut_case_x_6 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_11))[0]  #1110 (line in Coconut source)
            _coconut_case_rest_7 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_11))[1]  #1110 (line in Coconut source)
            return Of(Left(_coconut_case_x_6), _coconut_case_rest_7)  #1110 (line in Coconut source)
        if _coconut.isinstance(pair, InR) and _coconut.bool():  #1111 (line in Coconut source)
            _coconut_case_item_12 = _coconut.data_fields_tuple(_coconut.fields_of(InR)(pair))[0]  #1111 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, Of)  #1111 (line in Coconut source)
            _coconut_case_x_7 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_12))[0]  #1111 (line in Coconut source)
            _coconut_case_rest_8 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_12))[1]  #1111 (line in Coconut source)
            return Of(Right(_coconut_case_x_7), _coconut_case_rest_8)  #1111 (line in Coconut source)


        raise _coconut.NotImplementedError  #1105 (line in Coconut source)
else:  #1105 (line in Coconut source)
    @_coconut_tco  #1105 (line in Coconut source)
    @_coconut_match_params('1 pair', {"pair": 'Sum', "return": 'Of[Either[T.Any, T.Any], T.Any]'})  #1105 (line in Coconut source)
    def sumToEither(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1105 (line in Coconut source)
        """
    sumToEither :: Sum (Of a) (Of b) r -> Of (Either a b) r
    """  #1105 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #1105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1105 (line in Coconut source)
        if not TYPE_CHECKING:  #1105 (line in Coconut source)
            _coconut_match_temp_117 = _coconut_sentinel  #1105 (line in Coconut source)
        if not _coconut_match_check_16:  #1110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1110 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[0]  #1110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_118, InL if TYPE_CHECKING or _coconut_type(InL) is _coconut_type else _coconut_checkable(InL)):  #1110 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_fields(_coconut_match_temp_118, InL, 'InL', 1)  # type: _coconut_matched_fields  #1110 (line in Coconut source)
                    if _coconut_match_temp_119 is not None:  #1110 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut_match_temp_119[0]  #1110 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_120, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #1110 (line in Coconut source)
                            _coconut_match_temp_117 = _coconut_match_fields(_coconut_match_temp_120, Of, 'Of', 2)  # type: _coconut_matched_fields  #1110 (line in Coconut source)
                            if _coconut_match_temp_117 is not None:  #1110 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_117[0]  #1110 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_117[1]  #1110 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1110 (line in Coconut source)
                                    _coconut_match_check_16 = True  #1110 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_117 is None:  #1110 (line in Coconut source)
                                _coconut_match_check_16 = None  #1110 (line in Coconut source)
                                _coconut_match_left_out_14 = (_coconut_match_temp_120, Of, 'Of', 2, ())  #1110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_119 is None:  #1110 (line in Coconut source)
                        _coconut_match_check_16 = None  #1110 (line in Coconut source)
                        _coconut_match_left_out_14 = (_coconut_match_temp_118, InL, 'InL', 1, ())  #1110 (line in Coconut source)
            if _coconut_match_check_16:  #1110 (line in Coconut source)
                x = _coconut_match_set_name_x  #1110 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1110 (line in Coconut source)

                return _coconut_tail_call_of(Of)(Left(x), rest)  #1110 (line in Coconut source)

        if not _coconut_match_check_16:  #1111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1111 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[0]  #1111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_121, InR if TYPE_CHECKING or _coconut_type(InR) is _coconut_type else _coconut_checkable(InR)):  #1111 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_fields(_coconut_match_temp_121, InR, 'InR', 1)  # type: _coconut_matched_fields  #1111 (line in Coconut source)
                    if _coconut_match_temp_122 is not None:  #1111 (line in Coconut source)
                        _coconut_match_temp_123 = _coconut_match_temp_122[0]  #1111 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_117 is _coconut_match_temp_123 or _coconut.isinstance(_coconut_match_temp_123, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of))):  #1111 (line in Coconut source)
                            _coconut_match_temp_124 = _coconut_match_fields(_coconut_match_temp_123, Of, 'Of', 2) if TYPE_CHECKING or _coconut_match_temp_117 is not _coconut_match_temp_123 else _coconut_match_temp_123  # type: _coconut_matched_fields  #1111 (line in Coconut source)
                            if _coconut_match_temp_124 is not None:  #1111 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_124[0]  #1111 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_124[1]  #1111 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1111 (line in Coconut source)
                                    _coconut_match_check_16 = True  #1111 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_124 is None:  #1111 (line in Coconut source)
                                _coconut_match_check_16 = None  #1111 (line in Coconut source)
                                _coconut_match_left_out_14 = (_coconut_match_temp_123, Of, 'Of', 2, ())  #1111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_122 is None:  #1111 (line in Coconut source)
                        _coconut_match_check_16 = None  #1111 (line in Coconut source)
                        _coconut_match_left_out_14 = (_coconut_match_temp_121, InR, 'InR', 1, ())  #1111 (line in Coconut source)
            if _coconut_match_check_16:  #1111 (line in Coconut source)
                x = _coconut_match_set_name_x  #1111 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1111 (line in Coconut source)

                return _coconut_tail_call_of(Of)(Right(x), rest)  #1111 (line in Coconut source)



        if not _coconut_match_check_16:  #1105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sumToEither', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_16 is None and _coconut_match_left_out_14)  #1105 (line in Coconut source)




@_coconut_tco  #1114 (line in Coconut source)
def composeToSum(pair: Compose) -> Sum:  #1114 (line in Coconut source)
    """
    composeToSum :: Compose (Of Bool) f r -> Sum f f r
    """  #1117 (line in Coconut source)
    return _coconut_tail_call_of(_side)(pair.getCompose.elem, pair.getCompose.rest)  #1118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composeToSum)  #1114 (line in Coconut source)


if TYPE_CHECKING:  #1121 (line in Coconut source)
    @_coconut_tco  #1121 (line in Coconut source)
    def sumToCompose(side: Sum) -> Compose:  #1121 (line in Coconut source)
        """
    sumToCompose :: Sum f f r -> Compose (Of Bool) f r
    """  #1121 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #1121 (line in Coconut source)
            if _coconut.isinstance(side, _coconut.unhandled_data_type(InL, 1)[0] or InL) or _coconut.isinstance(side, _coconut.unhandled_data_type(InR, 1)[0] or InR):  #1121 (line in Coconut source)
                pass  #1121 (line in Coconut source)
            else:  #1121 (line in Coconut source)
                _coconut.match_must_be_total(side)  #1121 (line in Coconut source)
        _coconut_case_fields_42 = _coconut_match_fields(None, InL, 'InL', 1)  # type: _coconut_matched_fields  #1126 (line in Coconut source)
        _coconut_case_fields_43 = _coconut_match_fields(None, InR, 'InR', 1)  # type: _coconut_matched_fields  #1127 (line in Coconut source)
        if _coconut.isinstance(side, InL):  #1126 (line in Coconut source)
            _coconut_case_layer_0 = _coconut.data_fields_tuple(_coconut.fields_of(InL)(side))[0]  #1126 (line in Coconut source)
            return Compose(Of(False, _coconut_case_layer_0))  #1126 (line in Coconut source)
        if _coconut.isinstance(side, InR):  #1127 (line in Coconut source)
            _coconut_case_layer_1 = _coconut.data_fields_tuple(_coconut.fields_of(InR)(side))[0]  #1127 (line in Coconut source)
            return Compose(Of(True, _coconut_case_layer_1))  #1127 (line in Coconut source)


        raise _coconut.NotImplementedError  #1121 (line in Coconut source)
else:  #1121 (line in Coconut source)
    @_coconut_tco  #1121 (line in Coconut source)
    @_coconut_match_params('1 side', {"side": 'Sum', "return": 'Compose'})  #1121 (line in Coconut source)
    def sumToCompose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1121 (line in Coconut source)
        """
    sumToCompose :: Sum f f r -> Compose (Of Bool) f r
    """  #1121 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #1121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1121 (line in Coconut source)
        if not _coconut_match_check_17:  #1126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1126 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[0]  #1126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_125, InL if TYPE_CHECKING or _coconut_type(InL) is _coconut_type else _coconut_checkable(InL)):  #1126 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_fields(_coconut_match_temp_125, InL, 'InL', 1)  # type: _coconut_matched_fields  #1126 (line in Coconut source)
                    if _coconut_match_temp_126 is not None:  #1126 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_126[0]  #1126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1126 (line in Coconut source)
                            _coconut_match_check_17 = True  #1126 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_126 is None:  #1126 (line in Coconut source)
                        _coconut_match_check_17 = None  #1126 (line in Coconut source)
                        _coconut_match_left_out_15 = (_coconut_match_temp_125, InL, 'InL', 1, ())  #1126 (line in Coconut source)
            if _coconut_match_check_17:  #1126 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #1126 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(Of(False, layer))  #1126 (line in Coconut source)

        if not _coconut_match_check_17:  #1127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1127 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[0]  #1127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_127, InR if TYPE_CHECKING or _coconut_type(InR) is _coconut_type else _coconut_checkable(InR)):  #1127 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_fields(_coconut_match_temp_127, InR, 'InR', 1)  # type: _coconut_matched_fields  #1127 (line in Coconut source)
                    if _coconut_match_temp_128 is not None:  #1127 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_128[0]  #1127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1127 (line in Coconut source)
                            _coconut_match_check_17 = True  #1127 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_128 is None:  #1127 (line in Coconut source)
                        _coconut_match_check_17 = None  #1127 (line in Coconut source)
                        _coconut_match_left_out_15 = (_coconut_match_temp_127, InR, 'InR', 1, ())  #1127 (line in Coconut source)
            if _coconut_match_check_17:  #1127 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #1127 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(Of(True, layer))  #1127 (line in Coconut source)



        if not _coconut_match_check_17:  #1121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sumToCompose', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_17 is None and _coconut_match_left_out_15)  #1121 (line in Coconut source)




@_coconut_tco  #1130 (line in Coconut source)
def partitionEithers(stream: T.Any) -> _Any:  #1130 (line in Coconut source)
    """
    partitionEithers :: Monad m => Stream (Of (Either a b)) m r -> Stream (Of a) (Stream (Of b) m) r
    -- a stream of what's in the Lefts, over one of what's in the Rights:
    --  S.partitionEithers(xs) |> S.toList |> S.toList
    """  #1135 (line in Coconut source)
    return _coconut_tail_call_of(separate)(maps(eitherToSum, stream))  #1136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionEithers)  #1130 (line in Coconut source)


@_coconut_tco  #1139 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> _Any:  #1139 (line in Coconut source)
    """
    partition :: Monad m => (a -> Bool) -> Stream (Of a) m r -> Stream (Of a) (Stream (Of a) m) r
    -- a stream of the elements that pred is true of, over one of the rest
    """  #1143 (line in Coconut source)
    return _coconut_tail_call_of(separate)(maps(_coconut_partial(distinguish, _coconut_base_compose(pred, ((_coconut.operator.not_), 0, False))), stream))  #1144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #1139 (line in Coconut source)


@_coconut_tco  #1147 (line in Coconut source)
def unzip(stream: T.Any) -> _Any:  #1147 (line in Coconut source)
    """
    unzip :: Monad m => Stream (Of (a, b)) m r -> Stream (Of a) (Stream (Of b) m) r
    """  #1150 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(  #1151 (line in Coconut source)
        lambda layer: _step(layer.elem[0], Effect(_step(layer.elem[1], Return(layer.rest)))),  #1152 (line in Coconut source)
        stream)  #1153 (line in Coconut source)


# Several streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #1147 (line in Coconut source)


@_coconut_tco  #1160 (line in Coconut source)
def zipWith3(  #1160 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #1161 (line in Coconut source)
    xs: T.Any,  #1162 (line in Coconut source)
    ys: T.Any,  #1163 (line in Coconut source)
    zs: T.Any  #1164 (line in Coconut source)
    ) -> _Any:  #1165 (line in Coconut source)
    """
    zipWith3 :: Monad m => (a -> b -> c -> d) -> Stream (Of a) m r -> Stream (Of b) m r -> Stream (Of c) m r -> Stream (Of d) m r
    """  #1168 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)(lambda both, z: func(both[0], both[1], z), zip(xs, ys), zs)  #1169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #1160 (line in Coconut source)


@_coconut_tco  #1172 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> _Any:  #1172 (line in Coconut source)
    """
    zipWith :: Monad m => (a -> b -> c) -> Stream (Of a) m r -> Stream (Of b) m r -> Stream (Of c) m r
    -- as long as the shorter one, whose result it has
    """  #1176 (line in Coconut source)
    return _coconut_tail_call_of(zipsWith_)(lambda after, x, y: Of(func(x.elem, y.elem), after(x.rest, y.rest)), xs, ys)  #1177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #1172 (line in Coconut source)


@_coconut_tco  #1180 (line in Coconut source)
def zip(xs: T.Any, ys: T.Any) -> _Any:  #1180 (line in Coconut source)
    """
    zip :: Monad m => Stream (Of a) m r -> Stream (Of b) m r -> Stream (Of (a, b)) m r
    """  #1183 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)(lambda x, y: (x, y), xs, ys)  #1184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #1180 (line in Coconut source)


@_coconut_tco  #1187 (line in Coconut source)
def zip3(xs: T.Any, ys: T.Any, zs: T.Any) -> _Any:  #1187 (line in Coconut source)
    """
    zip3 :: Monad m => Stream (Of a) m r -> Stream (Of b) m r -> Stream (Of c) m r -> Stream (Of (a, b, c)) m r
    """  #1190 (line in Coconut source)
    return _coconut_tail_call_of(zipWith3)(lambda x, y, z: (x, y, z), xs, ys, zs)  #1191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #1187 (line in Coconut source)


@_coconut_tco  #1194 (line in Coconut source)
def mergeBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: T.Any, ys: T.Any) -> _Any:  #1194 (line in Coconut source)
    """
    mergeBy :: Monad m => (a -> a -> Ordering) -> Stream (Of a) m r -> Stream (Of a) m s -> Stream (Of a) m (r, s)
    -- the elements of two streams that are in order, in order, with the
    --  results of both
    """  #1199 (line in Coconut source)
    return _coconut_tail_call_of(Delay)(lambda: _merge_first(cmp, expose(xs), ys))  #1200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeBy)  #1194 (line in Coconut source)


if TYPE_CHECKING:  #1203 (line in Coconut source)
    @_coconut_tco  #1203 (line in Coconut source)
    def _merge_first(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: _Any, ys: _Any) -> _Any:  #1203 (line in Coconut source)

        _coconut_case_fields_44 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #1205 (line in Coconut source)
        _coconut_case_fields_45 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1206 (line in Coconut source)
        if _coconut.isinstance(xs, Step):  #1205 (line in Coconut source)
            _coconut_case_xs_0 = xs  #1205 (line in Coconut source)
            return _merge_second(cmp, _coconut_case_xs_0, expose(ys))  #1205 (line in Coconut source)
        if _coconut.isinstance(xs, Effect):  #1206 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(Effect)(xs))[0]  #1206 (line in Coconut source)
            return Effect(fmap(_coconut_complex_partial(mergeBy, {0: cmp, 2: ys}, 3, ()), m))  #1206 (line in Coconut source)
        done = xs  #1207 (line in Coconut source)
        return (fmap)(lambda s: (T.cast(T.Any, done).result, s), asStream(ys))  #1207 (line in Coconut source)


else:  #1203 (line in Coconut source)
    @_coconut_tco  #1203 (line in Coconut source)
    @_coconut_match_params('0 cmp, xs, ys', {"cmp": '_coconut.typing.Callable[[T.Any, T.Any], Ordering]', "xs": '_Any', "ys": '_Any', "return": '_Any'})  #1203 (line in Coconut source)
    def _merge_first(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1203 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #1203 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1203 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1203 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1203 (line in Coconut source)
        if not _coconut_match_check_18:  #1205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1205 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("cmp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #1205 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cmp")  #1205 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #1205 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #1205 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_130, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #1205 (line in Coconut source)
                    _coconut_match_set_name_cmp = _coconut_match_temp_129  #1205 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_130  #1205 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_fields(_coconut_match_temp_130, Step, 'Step', 1)  # type: _coconut_matched_fields  #1205 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_131  #1205 (line in Coconut source)
                    if _coconut_match_temp_132 is not None:  #1205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1205 (line in Coconut source)
                            _coconut_match_check_18 = True  #1205 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_132 is None:  #1205 (line in Coconut source)
                        _coconut_match_check_18 = None  #1205 (line in Coconut source)
                        _coconut_match_left_out_16 = (_coconut_match_temp_130, Step, 'Step', 1, ())  #1205 (line in Coconut source)
            if _coconut_match_check_18:  #1205 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1205 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1205 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #1205 (line in Coconut source)

                return _coconut_tail_call_of(_merge_second)(cmp, xs, expose(ys))  #1205 (line in Coconut source)

        if not _coconut_match_check_18:  #1206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1206 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("cmp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #1206 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #1206 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[1]  #1206 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #1206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_133, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #1206 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_fields(_coconut_match_temp_133, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1206 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_134  #1206 (line in Coconut source)
                    if _coconut_match_temp_135 is not None:  #1206 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_135[0]  #1206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1206 (line in Coconut source)
                            _coconut_match_check_18 = True  #1206 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_135 is None:  #1206 (line in Coconut source)
                        _coconut_match_check_18 = None  #1206 (line in Coconut source)
                        _coconut_match_left_out_16 = (_coconut_match_temp_133, Effect, 'Effect', 1, ())  #1206 (line in Coconut source)
            if _coconut_match_check_18:  #1206 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1206 (line in Coconut source)
                m = _coconut_match_set_name_m  #1206 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #1206 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_complex_partial(mergeBy, {0: cmp, 2: ys}, 3, ()), m))  #1206 (line in Coconut source)

        if not _coconut_match_check_18:  #1207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1207 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #1207 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #1207 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #1207 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_136  #1207 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_137  #1207 (line in Coconut source)
                if not _coconut_match_kwargs:  #1207 (line in Coconut source)
                    _coconut_match_check_18 = True  #1207 (line in Coconut source)
            if _coconut_match_check_18:  #1207 (line in Coconut source)
                done = _coconut_match_set_name_done  #1207 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #1207 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda s: (T.cast(T.Any, done).result, s), asStream(ys))  #1207 (line in Coconut source)



        if not _coconut_match_check_18:  #1203 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge_first', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_18 is None and _coconut_match_left_out_16)  #1203 (line in Coconut source)




if TYPE_CHECKING:  #1210 (line in Coconut source)
    @_coconut_tco  #1210 (line in Coconut source)
    def _merge_second(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: _Any, ys: _Any) -> _Any:  #1210 (line in Coconut source)

        _coconut_case_fields_46 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #1212 (line in Coconut source)
        _coconut_case_fields_47 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1212 (line in Coconut source)
        _coconut_case_fields_48 = _coconut_match_fields(None, Step, 'Step', 1)  # type: _coconut_matched_fields  #1218 (line in Coconut source)
        _coconut_case_fields_49 = _coconut_match_fields(None, Of, 'Of', 2)  # type: _coconut_matched_fields  #1218 (line in Coconut source)
        _coconut_case_fields_50 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1219 (line in Coconut source)
        if _coconut.isinstance(xs,  #1214 (line in Coconut source)
            Step) and _coconut.isinstance(ys,  #1215 (line in Coconut source)
            Step) and _coconut.bool():  #1214 (line in Coconut source)
            _coconut_case_item_13 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(xs))[0]  #1216 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, Of)  #1216 (line in Coconut source)
            _coconut_case_item_14 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(ys))[0]  #1216 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, Of)  #1216 (line in Coconut source)
            _coconut_case_x_8 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_13))[0]  #1216 (line in Coconut source)
            _coconut_case_xs_1 = xs  #1216 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_14))[0]  #1216 (line in Coconut source)
            later = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_14))[1]  #1216 (line in Coconut source)
            if cmp(_coconut_case_x_8, y) == GT():  #1216 (line in Coconut source)
                return _step(y, mergeBy(cmp, _coconut_case_xs_1, later))  #1217 (line in Coconut source)
        if _coconut.isinstance(xs, Step) and _coconut.isinstance(ys, Step) and _coconut.bool():  #1218 (line in Coconut source)
            _coconut_case_item_15 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(xs))[0]  #1218 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, Of)  #1218 (line in Coconut source)
            _coconut_case_x_9 = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_15))[0]  #1218 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(Of)(_coconut_case_item_15))[1]  #1218 (line in Coconut source)
            _coconut_case_ys_0 = ys  #1218 (line in Coconut source)
            return _step(_coconut_case_x_9, mergeBy(cmp, rest, _coconut_case_ys_0))  #1218 (line in Coconut source)
        if _coconut.isinstance(ys, Effect):  #1219 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_sentinel  #1219 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(Effect)(ys))[0]  #1219 (line in Coconut source)
            return Effect(fmap(_coconut_partial(mergeBy, cmp, _coconut_case_xs_2), m))  #1219 (line in Coconut source)
        _coconut_case_xs_3 = done = _coconut_sentinel  #1220 (line in Coconut source)
        return (fmap)(lambda r: (r, T.cast(T.Any, done).result), _coconut_case_xs_3)  #1220 (line in Coconut source)


else:  #1210 (line in Coconut source)
    @_coconut_tco  #1210 (line in Coconut source)
    @_coconut_match_params('0 cmp, xs, ys', {"cmp": '_coconut.typing.Callable[[T.Any, T.Any], Ordering]', "xs": '_Any', "ys": '_Any', "return": '_Any'})  #1210 (line in Coconut source)
    def _merge_second(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1210 (line in Coconut source)

        _coconut_match_check_19 = False  # type: _coconut.bool  #1210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1210 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1210 (line in Coconut source)
        if not TYPE_CHECKING:  #1210 (line in Coconut source)
            _coconut_match_temp_138 = _coconut_match_temp_139 = _coconut_sentinel  #1210 (line in Coconut source)
        if not _coconut_match_check_19:  #1212 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("cmp" not in _coconut_match_kwargs) and ("xs" not in _coconut_match_kwargs):  #1212 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #1212 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[1]  #1212 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[1]  #1212 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_match_args[2]  #1212 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_140, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step))) and (_coconut.isinstance(_coconut_match_temp_141, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step))):  #1212 (line in Coconut source)
                    _coconut_match_temp_138 = _coconut_match_fields(_coconut_match_temp_140, Step, 'Step', 1)  # type: _coconut_matched_fields  #1212 (line in Coconut source)
                    _coconut_match_temp_142 = _coconut_match_fields(_coconut_match_temp_141, Step, 'Step', 1)  # type: _coconut_matched_fields  #1212 (line in Coconut source)
                    if (_coconut_match_temp_138 is not None) and (_coconut_match_temp_142 is not None):  #1212 (line in Coconut source)
                        _coconut_match_temp_143 = _coconut_match_temp_138[0]  #1212 (line in Coconut source)
                        _coconut_match_temp_144 = _coconut_match_temp_142[0]  #1212 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_143, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of))) and (_coconut.isinstance(_coconut_match_temp_144, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of))):  #1212 (line in Coconut source)
                            _coconut_match_temp_139 = _coconut_match_fields(_coconut_match_temp_143, Of, 'Of', 2)  # type: _coconut_matched_fields  #1212 (line in Coconut source)
                            _coconut_match_temp_145 = _coconut_match_fields(_coconut_match_temp_144, Of, 'Of', 2)  # type: _coconut_matched_fields  #1212 (line in Coconut source)
                            if (_coconut_match_temp_139 is not None) and (_coconut_match_temp_145 is not None):  #1212 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_139[0]  #1212 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_145[0]  #1212 (line in Coconut source)
                                _coconut_match_set_name_later = _coconut_match_temp_145[1]  #1212 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1212 (line in Coconut source)
                                    _coconut_match_check_19 = True  #1212 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_139 is None:  #1212 (line in Coconut source)
                                _coconut_match_check_19 = None  #1212 (line in Coconut source)
                                _coconut_match_left_out_17 = (_coconut_match_temp_143, Of, 'Of', 2, ())  #1212 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_138 is None:  #1212 (line in Coconut source)
                        _coconut_match_check_19 = None  #1212 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_140, Step, 'Step', 1, ())  #1212 (line in Coconut source)
            if _coconut_match_check_19:  #1212 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1212 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1212 (line in Coconut source)
                x = _coconut_match_set_name_x  #1212 (line in Coconut source)
                y = _coconut_match_set_name_y  #1212 (line in Coconut source)
                later = _coconut_match_set_name_later  #1212 (line in Coconut source)
                if cmp(x, y) == GT():  #1216 (line in Coconut source)

                    return _coconut_tail_call_of(_step)(y, mergeBy(cmp, xs, later))  #1217 (line in Coconut source)
                else:  #1216 (line in Coconut source)
                    _coconut_match_check_19 = False  #1212 (line in Coconut source)

        if not _coconut_match_check_19:  #1218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1218 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("cmp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #1218 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #1218 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[1]  #1218 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #1218 (line in Coconut source)
                if ((not TYPE_CHECKING and _coconut_match_temp_138 is _coconut_match_temp_146 or _coconut.isinstance(_coconut_match_temp_146, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)))) and (_coconut.isinstance(_coconut_match_temp_147, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step))):  #1218 (line in Coconut source)
                    _coconut_match_temp_148 = _coconut_match_fields(_coconut_match_temp_146, Step, 'Step', 1) if TYPE_CHECKING or _coconut_match_temp_138 is not _coconut_match_temp_146 else _coconut_match_temp_146  # type: _coconut_matched_fields  #1218 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_147  #1218 (line in Coconut source)
                    _coconut_match_temp_149 = _coconut_match_fields(_coconut_match_temp_147, Step, 'Step', 1)  # type: _coconut_matched_fields  #1218 (line in Coconut source)
                    if (_coconut_match_temp_148 is not None) and (_coconut_match_temp_149 is not None):  #1218 (line in Coconut source)
                        _coconut_match_temp_150 = _coconut_match_temp_148[0]  #1218 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_139 is _coconut_match_temp_150 or _coconut.isinstance(_coconut_match_temp_150, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of))):  #1218 (line in Coconut source)
                            _coconut_match_temp_151 = _coconut_match_fields(_coconut_match_temp_150, Of, 'Of', 2) if TYPE_CHECKING or _coconut_match_temp_139 is not _coconut_match_temp_150 else _coconut_match_temp_150  # type: _coconut_matched_fields  #1218 (line in Coconut source)
                            if _coconut_match_temp_151 is not None:  #1218 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_151[0]  #1218 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_151[1]  #1218 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1218 (line in Coconut source)
                                    _coconut_match_check_19 = True  #1218 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_151 is None:  #1218 (line in Coconut source)
                                _coconut_match_check_19 = None  #1218 (line in Coconut source)
                                _coconut_match_left_out_17 = (_coconut_match_temp_150, Of, 'Of', 2, ())  #1218 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_148 is None:  #1218 (line in Coconut source)
                        _coconut_match_check_19 = None  #1218 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_146, Step, 'Step', 1, ())  #1218 (line in Coconut source)
            if _coconut_match_check_19:  #1218 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1218 (line in Coconut source)
                x = _coconut_match_set_name_x  #1218 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1218 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #1218 (line in Coconut source)

                return _coconut_tail_call_of(_step)(x, mergeBy(cmp, rest, ys))  #1218 (line in Coconut source)

        if not _coconut_match_check_19:  #1219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1219 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("cmp" not in _coconut_match_kwargs) and ("xs" not in _coconut_match_kwargs):  #1219 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #1219 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[1]  #1219 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[2]  #1219 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_152, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #1219 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_fields(_coconut_match_temp_152, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1219 (line in Coconut source)
                    if _coconut_match_temp_153 is not None:  #1219 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_153[0]  #1219 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1219 (line in Coconut source)
                            _coconut_match_check_19 = True  #1219 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_153 is None:  #1219 (line in Coconut source)
                        _coconut_match_check_19 = None  #1219 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_152, Effect, 'Effect', 1, ())  #1219 (line in Coconut source)
            if _coconut_match_check_19:  #1219 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #1219 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1219 (line in Coconut source)
                m = _coconut_match_set_name_m  #1219 (line in Coconut source)

                return _coconut_tail_call_of(Effect)(fmap(_coconut_partial(mergeBy, cmp, xs), m))  #1219 (line in Coconut source)

        if not _coconut_match_check_19:  #1220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1220 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #1220 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #1220 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #1220 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_154  #1220 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_155  #1220 (line in Coconut source)
                if not _coconut_match_kwargs:  #1220 (line in Coconut source)
                    _coconut_match_check_19 = True  #1220 (line in Coconut source)
            if _coconut_match_check_19:  #1220 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1220 (line in Coconut source)
                done = _coconut_match_set_name_done  #1220 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda r: (r, T.cast(T.Any, done).result), xs)  #1220 (line in Coconut source)



        if not _coconut_match_check_19:  #1210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge_second', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_19 is None and _coconut_match_left_out_17)  #1210 (line in Coconut source)




@_coconut_tco  #1223 (line in Coconut source)
def mergeOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any, ys: T.Any) -> _Any:  #1223 (line in Coconut source)
    """
    mergeOn :: (Monad m, Ord b) => (a -> b) -> Stream (Of a) m r -> Stream (Of a) m s -> Stream (Of a) m (r, s)
    """  #1226 (line in Coconut source)
    return _coconut_tail_call_of(mergeBy)(lambda x, y: compare(key(x), key(y)), xs, ys)  #1227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeOn)  #1223 (line in Coconut source)


@_coconut_tco  #1230 (line in Coconut source)
def merge(xs: T.Any, ys: T.Any) -> _Any:  #1230 (line in Coconut source)
    """
    merge :: (Monad m, Ord a) => Stream (Of a) m r -> Stream (Of a) m s -> Stream (Of a) m (r, s)
    """  #1233 (line in Coconut source)
    return _coconut_tail_call_of(mergeBy)(compare, xs, ys)  #1234 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #1230 (line in Coconut source)


@_coconut_tco  #1240 (line in Coconut source)
def _folding(  #1240 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1241 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1242 (line in Coconut source)
    acc: T.Any,  #1243 (line in Coconut source)
    stream: T.Any  #1244 (line in Coconut source)
    ) -> T.Any:  #1245 (line in Coconut source)
    while True:  #1240 (line in Coconut source)
        _coconut_case_match_to_4 = expose(stream)  #1246 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #1247 (line in Coconut source)
        if TYPE_CHECKING:  #1247 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #1247 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #1247 (line in Coconut source)
            r = _coconut.unmatched  #1247 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Return if TYPE_CHECKING or _coconut_type(Return) is _coconut_type else _coconut_checkable(Return)):  #1247 (line in Coconut source)
            _coconut_match_temp_156 = _coconut_match_fields(_coconut_case_match_to_4, Return, 'Return', 1)  # type: _coconut_matched_fields  #1247 (line in Coconut source)
            if _coconut_match_temp_156 is not None:  #1247 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_156[0]  #1247 (line in Coconut source)
                _coconut_case_match_check_4 = True  #1247 (line in Coconut source)
        if _coconut_case_match_check_4:  #1247 (line in Coconut source)
            r = _coconut_match_set_name_r  #1247 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #1247 (line in Coconut source)
            return _coconut_tail_call_of(pure)(done(acc, r))  #1248 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #1249 (line in Coconut source)
            if TYPE_CHECKING:  #1249 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1249 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #1249 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #1249 (line in Coconut source)
                x = _coconut.unmatched  #1249 (line in Coconut source)
                rest = _coconut.unmatched  #1249 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #1249 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_fields(_coconut_case_match_to_4, Step, 'Step', 1)  # type: _coconut_matched_fields  #1249 (line in Coconut source)
                if _coconut_match_temp_157 is not None:  #1249 (line in Coconut source)
                    _coconut_match_temp_158 = _coconut_match_temp_157[0]  #1249 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_158, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #1249 (line in Coconut source)
                        _coconut_match_temp_159 = _coconut_match_fields(_coconut_match_temp_158, Of, 'Of', 2)  # type: _coconut_matched_fields  #1249 (line in Coconut source)
                        if _coconut_match_temp_159 is not None:  #1249 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_159[0]  #1249 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_159[1]  #1249 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #1249 (line in Coconut source)
            if _coconut_case_match_check_4:  #1249 (line in Coconut source)
                x = _coconut_match_set_name_x  #1249 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1249 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #1249 (line in Coconut source)
                try:  #1250 (line in Coconut source)
                    _coconut_tre_check_0 = _folding is _coconut_recursive_func_1  #1250 (line in Coconut source)
                except _coconut.NameError:  #1250 (line in Coconut source)
                    _coconut_tre_check_0 = False  #1250 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #1250 (line in Coconut source)
                    (step, done, acc, stream,) = (step, done, step(acc, x), rest,)  #1250 (line in Coconut source)
                    continue  #1250 (line in Coconut source)
                else:  #1250 (line in Coconut source)
                    return _coconut_tail_call_of(_folding)(step, done, step(acc, x), rest)  #1250 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #1251 (line in Coconut source)
            if TYPE_CHECKING:  #1251 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1251 (line in Coconut source)
                _coconut_match_set_name_m = _coconut.unmatched  #1251 (line in Coconut source)
                m = _coconut.unmatched  #1251 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #1251 (line in Coconut source)
                _coconut_match_temp_160 = _coconut_match_fields(_coconut_case_match_to_4, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1251 (line in Coconut source)
                if _coconut_match_temp_160 is not None:  #1251 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_160[0]  #1251 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #1251 (line in Coconut source)
            if _coconut_case_match_check_4:  #1251 (line in Coconut source)
                m = _coconut_match_set_name_m  #1251 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #1251 (line in Coconut source)
                return _coconut_tail_call_of(onwards)(m, _coconut_partial(_folding, step, done, acc))  #1252 (line in Coconut source)


        if _coconut_case_match_check_4 is False:  #1246 (line in Coconut source)
            if TYPE_CHECKING:  #1246 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1246 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1246 (line in Coconut source)
                    _coconut.match_already_handled()  #1246 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1246 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #1246 (line in Coconut source)
                    _coconut_exhaustiveness_field_7 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_4))[0]  #1246 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_7, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1246 (line in Coconut source)
                        _coconut.match_already_handled()  #1246 (line in Coconut source)
                    else:  #1246 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_7)  #1246 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_7)  #1246 (line in Coconut source)
                else:  #1246 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #1246 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #1246 (line in Coconut source)
        return None  #1240 (line in Coconut source)
_coconut_recursive_func_1 = _folding  #1240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folding)  #1240 (line in Coconut source)


@_coconut_tco  #1255 (line in Coconut source)
def fold(  #1255 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1256 (line in Coconut source)
    begin: T.Any,  #1257 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #1258 (line in Coconut source)
    stream: T.Any  #1259 (line in Coconut source)
    ) -> T.Any:  #1260 (line in Coconut source)
    """
    fold :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Stream (Of a) m r -> m (Of b r)
    """  #1263 (line in Coconut source)
    return _coconut_tail_call_of(_folding)(step, lambda acc, r: Of(done(acc), r), begin, stream)  #1264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #1255 (line in Coconut source)


@_coconut_tco  #1267 (line in Coconut source)
def fold_(  #1267 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1268 (line in Coconut source)
    begin: T.Any,  #1269 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #1270 (line in Coconut source)
    stream: T.Any  #1271 (line in Coconut source)
    ) -> T.Any:  #1272 (line in Coconut source)
    """
    fold_ :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Stream (Of a) m r -> m b
    """  #1275 (line in Coconut source)
    return _coconut_tail_call_of(_folding)(step, lambda acc, _: done(acc), begin, stream)  #1276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold_)  #1267 (line in Coconut source)


@_coconut_tco  #1279 (line in Coconut source)
def _foldingM(  #1279 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1280 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1281 (line in Coconut source)
    stream: T.Any,  #1282 (line in Coconut source)
    acc: T.Any  #1283 (line in Coconut source)
    ) -> T.Any:  #1284 (line in Coconut source)
    _coconut_case_match_to_5 = expose(stream)  #1285 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1286 (line in Coconut source)
    if TYPE_CHECKING:  #1286 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1286 (line in Coconut source)
        _coconut_match_set_name_r = _coconut.unmatched  #1286 (line in Coconut source)
        r = _coconut.unmatched  #1286 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Return if TYPE_CHECKING or _coconut_type(Return) is _coconut_type else _coconut_checkable(Return)):  #1286 (line in Coconut source)
        _coconut_match_temp_161 = _coconut_match_fields(_coconut_case_match_to_5, Return, 'Return', 1)  # type: _coconut_matched_fields  #1286 (line in Coconut source)
        if _coconut_match_temp_161 is not None:  #1286 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_161[0]  #1286 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1286 (line in Coconut source)
    if _coconut_case_match_check_5:  #1286 (line in Coconut source)
        r = _coconut_match_set_name_r  #1286 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1286 (line in Coconut source)
        return _coconut_tail_call_of(done)(acc, r)  #1287 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1288 (line in Coconut source)
        if TYPE_CHECKING:  #1288 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1288 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #1288 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #1288 (line in Coconut source)
            x = _coconut.unmatched  #1288 (line in Coconut source)
            rest = _coconut.unmatched  #1288 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #1288 (line in Coconut source)
            _coconut_match_temp_162 = _coconut_match_fields(_coconut_case_match_to_5, Step, 'Step', 1)  # type: _coconut_matched_fields  #1288 (line in Coconut source)
            if _coconut_match_temp_162 is not None:  #1288 (line in Coconut source)
                _coconut_match_temp_163 = _coconut_match_temp_162[0]  #1288 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_163, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #1288 (line in Coconut source)
                    _coconut_match_temp_164 = _coconut_match_fields(_coconut_match_temp_163, Of, 'Of', 2)  # type: _coconut_matched_fields  #1288 (line in Coconut source)
                    if _coconut_match_temp_164 is not None:  #1288 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_164[0]  #1288 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_164[1]  #1288 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #1288 (line in Coconut source)
        if _coconut_case_match_check_5:  #1288 (line in Coconut source)
            x = _coconut_match_set_name_x  #1288 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #1288 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1288 (line in Coconut source)
            return _coconut_tail_call_of((bind))(step(acc, x), _coconut_partial(_foldingM, step, done, rest))  #1289 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1290 (line in Coconut source)
        if TYPE_CHECKING:  #1290 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1290 (line in Coconut source)
            _coconut_match_set_name_m = _coconut.unmatched  #1290 (line in Coconut source)
            m = _coconut.unmatched  #1290 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #1290 (line in Coconut source)
            _coconut_match_temp_165 = _coconut_match_fields(_coconut_case_match_to_5, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1290 (line in Coconut source)
            if _coconut_match_temp_165 is not None:  #1290 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_165[0]  #1290 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1290 (line in Coconut source)
        if _coconut_case_match_check_5:  #1290 (line in Coconut source)
            m = _coconut_match_set_name_m  #1290 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1290 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, _coconut_complex_partial(_foldingM, {0: step, 1: done, 3: acc}, 4, ()))  #1291 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #1285 (line in Coconut source)
        if TYPE_CHECKING:  #1285 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1285 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1285 (line in Coconut source)
                _coconut.match_already_handled()  #1285 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1285 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1285 (line in Coconut source)
                _coconut_exhaustiveness_field_8 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_5))[0]  #1285 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_8, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1285 (line in Coconut source)
                    _coconut.match_already_handled()  #1285 (line in Coconut source)
                else:  #1285 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_8)  #1285 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_8)  #1285 (line in Coconut source)
            else:  #1285 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1285 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1285 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldingM)  #1279 (line in Coconut source)


@_coconut_tco  #1294 (line in Coconut source)
def foldM(  #1294 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1295 (line in Coconut source)
    begin: T.Any,  #1296 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #1297 (line in Coconut source)
    stream: T.Any  #1298 (line in Coconut source)
    ) -> T.Any:  #1299 (line in Coconut source)
    """
    foldM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Stream (Of a) m r -> m (Of b r)
    """  #1302 (line in Coconut source)
    return _coconut_tail_call_of((bind))(begin, _coconut_lambda_partial(_foldingM, step, lambda acc, r: fmap(_coconut_complex_partial(Of, {1: r}, 2, ()), done(acc)), stream))  #1303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #1294 (line in Coconut source)


@_coconut_tco  #1306 (line in Coconut source)
def foldM_(  #1306 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #1307 (line in Coconut source)
    begin: T.Any,  #1308 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #1309 (line in Coconut source)
    stream: T.Any  #1310 (line in Coconut source)
    ) -> T.Any:  #1311 (line in Coconut source)
    """
    foldM_ :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Stream (Of a) m r -> m b
    """  #1314 (line in Coconut source)
    return _coconut_tail_call_of((bind))(begin, _coconut_lambda_partial(_foldingM, step, lambda acc, _: done(acc), stream))  #1315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM_)  #1306 (line in Coconut source)


@_coconut_tco  #1318 (line in Coconut source)
def foldrM(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], stream: T.Any) -> T.Any:  #1318 (line in Coconut source)
    """
    foldrM :: Monad m => (a -> m r -> m r) -> Stream (Of a) m r -> m r
    """  #1321 (line in Coconut source)
    _coconut_case_match_to_6 = expose(stream)  #1322 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #1323 (line in Coconut source)
    if TYPE_CHECKING:  #1323 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #1323 (line in Coconut source)
        _coconut_match_set_name_r = _coconut.unmatched  #1323 (line in Coconut source)
        r = _coconut.unmatched  #1323 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Return if TYPE_CHECKING or _coconut_type(Return) is _coconut_type else _coconut_checkable(Return)):  #1323 (line in Coconut source)
        _coconut_match_temp_166 = _coconut_match_fields(_coconut_case_match_to_6, Return, 'Return', 1)  # type: _coconut_matched_fields  #1323 (line in Coconut source)
        if _coconut_match_temp_166 is not None:  #1323 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_166[0]  #1323 (line in Coconut source)
            _coconut_case_match_check_6 = True  #1323 (line in Coconut source)
    if _coconut_case_match_check_6:  #1323 (line in Coconut source)
        r = _coconut_match_set_name_r  #1323 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #1323 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #1324 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1325 (line in Coconut source)
        if TYPE_CHECKING:  #1325 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1325 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #1325 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #1325 (line in Coconut source)
            x = _coconut.unmatched  #1325 (line in Coconut source)
            rest = _coconut.unmatched  #1325 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #1325 (line in Coconut source)
            _coconut_match_temp_167 = _coconut_match_fields(_coconut_case_match_to_6, Step, 'Step', 1)  # type: _coconut_matched_fields  #1325 (line in Coconut source)
            if _coconut_match_temp_167 is not None:  #1325 (line in Coconut source)
                _coconut_match_temp_168 = _coconut_match_temp_167[0]  #1325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_168, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #1325 (line in Coconut source)
                    _coconut_match_temp_169 = _coconut_match_fields(_coconut_match_temp_168, Of, 'Of', 2)  # type: _coconut_matched_fields  #1325 (line in Coconut source)
                    if _coconut_match_temp_169 is not None:  #1325 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_169[0]  #1325 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_169[1]  #1325 (line in Coconut source)
                        _coconut_case_match_check_6 = True  #1325 (line in Coconut source)
        if _coconut_case_match_check_6:  #1325 (line in Coconut source)
            x = _coconut_match_set_name_x  #1325 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #1325 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1325 (line in Coconut source)
            return _coconut_tail_call_of(step)(x, foldrM(step, rest))  #1326 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1327 (line in Coconut source)
        if TYPE_CHECKING:  #1327 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1327 (line in Coconut source)
            _coconut_match_set_name_m = _coconut.unmatched  #1327 (line in Coconut source)
            m = _coconut.unmatched  #1327 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #1327 (line in Coconut source)
            _coconut_match_temp_170 = _coconut_match_fields(_coconut_case_match_to_6, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1327 (line in Coconut source)
            if _coconut_match_temp_170 is not None:  #1327 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_170[0]  #1327 (line in Coconut source)
                _coconut_case_match_check_6 = True  #1327 (line in Coconut source)
        if _coconut_case_match_check_6:  #1327 (line in Coconut source)
            m = _coconut_match_set_name_m  #1327 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1327 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, _coconut_partial(foldrM, step))  #1328 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #1322 (line in Coconut source)
        if TYPE_CHECKING:  #1322 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1322 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1322 (line in Coconut source)
                _coconut.match_already_handled()  #1322 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1322 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1322 (line in Coconut source)
                _coconut_exhaustiveness_field_9 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_6))[0]  #1322 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_9, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1322 (line in Coconut source)
                    _coconut.match_already_handled()  #1322 (line in Coconut source)
                else:  #1322 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_9)  #1322 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_9)  #1322 (line in Coconut source)
            else:  #1322 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #1322 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1322 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrM)  #1318 (line in Coconut source)


@_coconut_tco  #1331 (line in Coconut source)
def foldrT(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], stream: T.Any) -> T.Any:  #1331 (line in Coconut source)
    """
    foldrT :: (Monad m, MonadTrans t, Monad (t m)) => (a -> t m r -> t m r) -> Stream (Of a) m r -> t m r
    -- a stream as something else that yields, such as a Producer, for
    --  (x, rest) => yield_(x) >>> rest
    """  #1336 (line in Coconut source)
    _coconut_case_match_to_7 = expose(stream)  #1337 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #1338 (line in Coconut source)
    if TYPE_CHECKING:  #1338 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1338 (line in Coconut source)
        _coconut_match_set_name_r = _coconut.unmatched  #1338 (line in Coconut source)
        r = _coconut.unmatched  #1338 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Return if TYPE_CHECKING or _coconut_type(Return) is _coconut_type else _coconut_checkable(Return)):  #1338 (line in Coconut source)
        _coconut_match_temp_171 = _coconut_match_fields(_coconut_case_match_to_7, Return, 'Return', 1)  # type: _coconut_matched_fields  #1338 (line in Coconut source)
        if _coconut_match_temp_171 is not None:  #1338 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_171[0]  #1338 (line in Coconut source)
            _coconut_case_match_check_7 = True  #1338 (line in Coconut source)
    if _coconut_case_match_check_7:  #1338 (line in Coconut source)
        r = _coconut_match_set_name_r  #1338 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #1338 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #1339 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #1340 (line in Coconut source)
        if TYPE_CHECKING:  #1340 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1340 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #1340 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #1340 (line in Coconut source)
            x = _coconut.unmatched  #1340 (line in Coconut source)
            rest = _coconut.unmatched  #1340 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #1340 (line in Coconut source)
            _coconut_match_temp_172 = _coconut_match_fields(_coconut_case_match_to_7, Step, 'Step', 1)  # type: _coconut_matched_fields  #1340 (line in Coconut source)
            if _coconut_match_temp_172 is not None:  #1340 (line in Coconut source)
                _coconut_match_temp_173 = _coconut_match_temp_172[0]  #1340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_173, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #1340 (line in Coconut source)
                    _coconut_match_temp_174 = _coconut_match_fields(_coconut_match_temp_173, Of, 'Of', 2)  # type: _coconut_matched_fields  #1340 (line in Coconut source)
                    if _coconut_match_temp_174 is not None:  #1340 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_174[0]  #1340 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_174[1]  #1340 (line in Coconut source)
                        _coconut_case_match_check_7 = True  #1340 (line in Coconut source)
        if _coconut_case_match_check_7:  #1340 (line in Coconut source)
            x = _coconut_match_set_name_x  #1340 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #1340 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1340 (line in Coconut source)
            return _coconut_tail_call_of(step)(x, foldrT(step, rest))  #1341 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #1342 (line in Coconut source)
        if TYPE_CHECKING:  #1342 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1342 (line in Coconut source)
            _coconut_match_set_name_m = _coconut.unmatched  #1342 (line in Coconut source)
            m = _coconut.unmatched  #1342 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #1342 (line in Coconut source)
            _coconut_match_temp_175 = _coconut_match_fields(_coconut_case_match_to_7, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1342 (line in Coconut source)
            if _coconut_match_temp_175 is not None:  #1342 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_175[0]  #1342 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1342 (line in Coconut source)
        if _coconut_case_match_check_7:  #1342 (line in Coconut source)
            m = _coconut_match_set_name_m  #1342 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1342 (line in Coconut source)
            return _coconut_tail_call_of((bind))(lift(m), _coconut_partial(foldrT, step))  #1343 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #1337 (line in Coconut source)
        if TYPE_CHECKING:  #1337 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1337 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1337 (line in Coconut source)
                _coconut.match_already_handled()  #1337 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1337 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #1337 (line in Coconut source)
                _coconut_exhaustiveness_field_10 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_7))[0]  #1337 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_10, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1337 (line in Coconut source)
                    _coconut.match_already_handled()  #1337 (line in Coconut source)
                else:  #1337 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_10)  #1337 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_10)  #1337 (line in Coconut source)
            else:  #1337 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #1337 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #1337 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrT)  #1331 (line in Coconut source)


@_coconut_tco  #1346 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #1346 (line in Coconut source)
    """
    foldMap :: (Monad m, Monoid w) => (a -> w) -> Stream (Of a) m r -> m (Of w r)
    """  #1349 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda acc, x: mappend(acc, func(x)), mempty, ident, stream)  #1350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #1346 (line in Coconut source)


@_coconut_tco  #1353 (line in Coconut source)
def foldMap_(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #1353 (line in Coconut source)
    """
    foldMap_ :: (Monad m, Monoid w) => (a -> w) -> Stream (Of a) m r -> m w
    """  #1356 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(lambda acc, x: mappend(acc, func(x)), mempty, ident, stream)  #1357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap_)  #1353 (line in Coconut source)


@_coconut_tco  #1360 (line in Coconut source)
def mconcat(stream: T.Any) -> T.Any:  #1360 (line in Coconut source)
    """
    mconcat :: (Monad m, Monoid w) => Stream (Of w) m r -> m (Of w r)
    """  #1363 (line in Coconut source)
    return _coconut_tail_call_of(fold)(mappend, mempty, ident, stream)  #1364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #1360 (line in Coconut source)


@_coconut_tco  #1367 (line in Coconut source)
def mconcat_(stream: T.Any) -> T.Any:  #1367 (line in Coconut source)
    """
    mconcat_ :: (Monad m, Monoid w) => Stream (Of w) m r -> m w
    """  #1370 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(mappend, mempty, ident, stream)  #1371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat_)  #1367 (line in Coconut source)


@_coconut_tco  #1374 (line in Coconut source)
def sum(stream: T.Any) -> T.Any:  #1374 (line in Coconut source)
    """
    sum :: (Monad m, Num a) => Stream (Of a) m r -> m (Of a r)
    """  #1377 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.add), 0, ident, stream)  #1378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #1374 (line in Coconut source)


@_coconut_tco  #1381 (line in Coconut source)
def sum_(stream: T.Any) -> T.Any:  #1381 (line in Coconut source)
    """
    sum_ :: (Monad m, Num a) => Stream (Of a) m r -> m a
    """  #1384 (line in Coconut source)
    return _coconut_tail_call_of(fold_)((_coconut.operator.add), 0, ident, stream)  #1385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum_)  #1381 (line in Coconut source)


@_coconut_tco  #1388 (line in Coconut source)
def product(stream: T.Any) -> T.Any:  #1388 (line in Coconut source)
    """
    product :: (Monad m, Num a) => Stream (Of a) m r -> m (Of a r)
    """  #1391 (line in Coconut source)
    return _coconut_tail_call_of(fold)((_coconut.operator.mul), 1, ident, stream)  #1392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #1388 (line in Coconut source)


@_coconut_tco  #1395 (line in Coconut source)
def product_(stream: T.Any) -> T.Any:  #1395 (line in Coconut source)
    """
    product_ :: (Monad m, Num a) => Stream (Of a) m r -> m a
    """  #1398 (line in Coconut source)
    return _coconut_tail_call_of(fold_)((_coconut.operator.mul), 1, ident, stream)  #1399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product_)  #1395 (line in Coconut source)


@_coconut_tco  #1402 (line in Coconut source)
def length(stream: T.Any) -> T.Any:  #1402 (line in Coconut source)
    """
    length :: Monad m => Stream (Of a) m r -> m (Of Int r)
    """  #1405 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda n, _: n + 1, 0, ident, stream)  #1406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #1402 (line in Coconut source)


@_coconut_tco  #1409 (line in Coconut source)
def length_(stream: T.Any) -> T.Any:  #1409 (line in Coconut source)
    """
    length_ :: Monad m => Stream (Of a) m r -> m Int
    """  #1412 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(lambda n, _: n + 1, 0, ident, stream)  #1413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length_)  #1409 (line in Coconut source)


@_coconut_tco  #1416 (line in Coconut source)
def last(stream: T.Any) -> T.Any:  #1416 (line in Coconut source)
    """
    last :: Monad m => Stream (Of a) m r -> m (Of (Maybe a) r)
    """  #1419 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda _, x: Just(x), nothing, ident, stream)  #1420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #1416 (line in Coconut source)


@_coconut_tco  #1423 (line in Coconut source)
def last_(stream: T.Any) -> T.Any:  #1423 (line in Coconut source)
    """
    last_ :: Monad m => Stream (Of a) m r -> m (Maybe a)
    """  #1426 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(lambda _, x: Just(x), nothing, ident, stream)  #1427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last_)  #1423 (line in Coconut source)


@_coconut_tco  #1430 (line in Coconut source)
def maximum(stream: T.Any) -> T.Any:  #1430 (line in Coconut source)
    """
    maximum :: (Monad m, Ord a) => Stream (Of a) m r -> m (Of (Maybe a) r)
    """  #1433 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_lambda_partial(_choose, lambda x, y: y if y >= x else x), nothing, ident, stream)  #1434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #1430 (line in Coconut source)


@_coconut_tco  #1437 (line in Coconut source)
def maximum_(stream: T.Any) -> T.Any:  #1437 (line in Coconut source)
    """
    maximum_ :: (Monad m, Ord a) => Stream (Of a) m r -> m (Maybe a)
    """  #1440 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(_coconut_lambda_partial(_choose, lambda x, y: y if y >= x else x), nothing, ident, stream)  #1441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum_)  #1437 (line in Coconut source)


@_coconut_tco  #1444 (line in Coconut source)
def minimum(stream: T.Any) -> T.Any:  #1444 (line in Coconut source)
    """
    minimum :: (Monad m, Ord a) => Stream (Of a) m r -> m (Of (Maybe a) r)
    """  #1447 (line in Coconut source)
    return _coconut_tail_call_of(fold)(_coconut_lambda_partial(_choose, lambda x, y: x if x <= y else y), nothing, ident, stream)  #1448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #1444 (line in Coconut source)


@_coconut_tco  #1451 (line in Coconut source)
def minimum_(stream: T.Any) -> T.Any:  #1451 (line in Coconut source)
    """
    minimum_ :: (Monad m, Ord a) => Stream (Of a) m r -> m (Maybe a)
    """  #1454 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(_coconut_lambda_partial(_choose, lambda x, y: x if x <= y else y), nothing, ident, stream)  #1455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum_)  #1451 (line in Coconut source)


@_coconut_tco  #1458 (line in Coconut source)
def toList(stream: T.Any) -> T.Any:  #1458 (line in Coconut source)
    """
    toList :: Monad m => Stream (Of a) m r -> m (Of [a] r)
    -- everything that a stream yields, at once
    """  #1462 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda acc, x: (x, acc), (), _in_order, stream)  #1463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #1458 (line in Coconut source)


@_coconut_tco  #1466 (line in Coconut source)
def toList_(stream: T.Any) -> T.Any:  #1466 (line in Coconut source)
    """
    toList_ :: Monad m => Stream (Of a) m r -> m [a]
    """  #1469 (line in Coconut source)
    return _coconut_tail_call_of(fold_)(lambda acc, x: (x, acc), (), _in_order, stream)  #1470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList_)  #1466 (line in Coconut source)


if TYPE_CHECKING:  #1473 (line in Coconut source)
    @_coconut_tco  #1473 (line in Coconut source)
    def _choose(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], best: Maybe[T.Any], x: T.Any) -> Maybe[T.Any]:  #1473 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_9() -> None:  #1473 (line in Coconut source)
            if _coconut.isinstance(best, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(best, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1473 (line in Coconut source)
                pass  #1473 (line in Coconut source)
            else:  #1473 (line in Coconut source)
                _coconut.match_must_be_total(best)  #1473 (line in Coconut source)
        _coconut_case_fields_51 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1475 (line in Coconut source)
        _coconut_case_fields_52 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1476 (line in Coconut source)
        if _coconut.isinstance(best, Just):  #1475 (line in Coconut source)
            _coconut_case_best_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(best))[0]  #1475 (line in Coconut source)
            return Just(func(_coconut_case_best_0, x))  #1475 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1476 (line in Coconut source)
        if _coconut.is_instance(best, _coconut_case_instance_2):  #1476 (line in Coconut source)
            return Just(x)  #1476 (line in Coconut source)


        raise _coconut.NotImplementedError  #1473 (line in Coconut source)
else:  #1473 (line in Coconut source)
    @_coconut_tco  #1473 (line in Coconut source)
    @_coconut_match_params('2 func, best, x', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "best": 'Maybe[T.Any]', "x": 'T.Any', "return": 'Maybe[T.Any]'})  #1473 (line in Coconut source)
    def _choose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1473 (line in Coconut source)

        _coconut_match_check_20 = False  # type: _coconut.bool  #1473 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1473 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1473 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1473 (line in Coconut source)
        if not _coconut_match_check_20:  #1475 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1475 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #1475 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #1475 (line in Coconut source)
                _coconut_match_temp_176 = _coconut_match_args[1]  #1475 (line in Coconut source)
                _coconut_match_temp_177 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #1475 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_176, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1475 (line in Coconut source)
                    _coconut_match_temp_178 = _coconut_match_fields(_coconut_match_temp_176, Just, 'Just', 1)  # type: _coconut_matched_fields  #1475 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_177  #1475 (line in Coconut source)
                    if _coconut_match_temp_178 is not None:  #1475 (line in Coconut source)
                        _coconut_match_set_name_best = _coconut_match_temp_178[0]  #1475 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1475 (line in Coconut source)
                            _coconut_match_check_20 = True  #1475 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_178 is None:  #1475 (line in Coconut source)
                        _coconut_match_check_20 = None  #1475 (line in Coconut source)
                        _coconut_match_left_out_18 = (_coconut_match_temp_176, Just, 'Just', 1, ())  #1475 (line in Coconut source)
            if _coconut_match_check_20:  #1475 (line in Coconut source)
                func = _coconut_match_set_name_func  #1475 (line in Coconut source)
                best = _coconut_match_set_name_best  #1475 (line in Coconut source)
                x = _coconut_match_set_name_x  #1475 (line in Coconut source)

                return _coconut_tail_call_of(Just)(func(best, x))  #1475 (line in Coconut source)

        if not _coconut_match_check_20:  #1476 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1476 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #1476 (line in Coconut source)
                _coconut_match_temp_179 = _coconut_match_args[1]  #1476 (line in Coconut source)
                _coconut_match_temp_180 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #1476 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_179, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1476 (line in Coconut source)
                    _coconut_match_temp_181 = _coconut_match_fields(_coconut_match_temp_179, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1476 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_180  #1476 (line in Coconut source)
                    if _coconut_match_temp_181 is not None:  #1476 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1476 (line in Coconut source)
                            _coconut_match_check_20 = True  #1476 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_181 is None:  #1476 (line in Coconut source)
                        _coconut_match_check_20 = None  #1476 (line in Coconut source)
                        _coconut_match_left_out_18 = (_coconut_match_temp_179, Nothing, 'Nothing', 0, ())  #1476 (line in Coconut source)
            if _coconut_match_check_20:  #1476 (line in Coconut source)
                x = _coconut_match_set_name_x  #1476 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #1476 (line in Coconut source)



        if not _coconut_match_check_20:  #1473 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _choose', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_20 is None and _coconut_match_left_out_18)  #1473 (line in Coconut source)




@_coconut_tco  #1479 (line in Coconut source)
def _in_order(linked: T.Any) -> T.List[T.Any]:  #1479 (line in Coconut source)
    """The elements of (last, (..., (first, ()))) from first to last."""  #1480 (line in Coconut source)
    return _coconut_tail_call_of(_reversed_list)(list(_linked(linked)))  #1481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #1479 (line in Coconut source)


@_coconut_tco  #1484 (line in Coconut source)
def _linked(linked: T.Any) -> _coconut.typing.Iterable[T.Any]:  #1484 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda rest: (rest[0], rest[1]) if rest else None, linked)  #1485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_linked)  #1484 (line in Coconut source)


def _reversed_list(xs: T.List[T.Any]) -> T.List[T.Any]:  #1488 (line in Coconut source)
    return xs[::-1]  #1488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed_list)  #1488 (line in Coconut source)


@_coconut_tco  #1491 (line in Coconut source)
def _first_of(pick: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], default: T.Any, stream: T.Any) -> T.Any:  #1491 (line in Coconut source)
    """What pick finds in the first element that it finds something in, going on to the stream's result."""  #1492 (line in Coconut source)
    while True:  #1491 (line in Coconut source)
        _coconut_case_match_to_8 = expose(stream)  #1492 (line in Coconut source)
        _coconut_case_match_check_8 = False  # type: _coconut.bool  #1494 (line in Coconut source)
        if TYPE_CHECKING:  #1494 (line in Coconut source)
            _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #1494 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #1494 (line in Coconut source)
            r = _coconut.unmatched  #1494 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Return if TYPE_CHECKING or _coconut_type(Return) is _coconut_type else _coconut_checkable(Return)):  #1494 (line in Coconut source)
            _coconut_match_temp_182 = _coconut_match_fields(_coconut_case_match_to_8, Return, 'Return', 1)  # type: _coconut_matched_fields  #1494 (line in Coconut source)
            if _coconut_match_temp_182 is not None:  #1494 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_182[0]  #1494 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1494 (line in Coconut source)
        if _coconut_case_match_check_8:  #1494 (line in Coconut source)
            r = _coconut_match_set_name_r  #1494 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1494 (line in Coconut source)
            return _coconut_tail_call_of(pure)(Of(default, r))  #1495 (line in Coconut source)
        if _coconut_case_match_check_8 is False:  #1496 (line in Coconut source)
            if TYPE_CHECKING:  #1496 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1496 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #1496 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #1496 (line in Coconut source)
                x = _coconut.unmatched  #1496 (line in Coconut source)
                rest = _coconut.unmatched  #1496 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #1496 (line in Coconut source)
                _coconut_match_temp_183 = _coconut_match_fields(_coconut_case_match_to_8, Step, 'Step', 1)  # type: _coconut_matched_fields  #1496 (line in Coconut source)
                if _coconut_match_temp_183 is not None:  #1496 (line in Coconut source)
                    _coconut_match_temp_184 = _coconut_match_temp_183[0]  #1496 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_184, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #1496 (line in Coconut source)
                        _coconut_match_temp_185 = _coconut_match_fields(_coconut_match_temp_184, Of, 'Of', 2)  # type: _coconut_matched_fields  #1496 (line in Coconut source)
                        if _coconut_match_temp_185 is not None:  #1496 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_185[0]  #1496 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_185[1]  #1496 (line in Coconut source)
                            _coconut_case_match_check_8 = True  #1496 (line in Coconut source)
            if _coconut_case_match_check_8:  #1496 (line in Coconut source)
                x = _coconut_match_set_name_x  #1496 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1496 (line in Coconut source)
            if _coconut_case_match_check_8 is True:  #1496 (line in Coconut source)
                _coconut_case_match_to_9 = pick(x)  #1497 (line in Coconut source)
                _coconut_case_match_check_9 = False  # type: _coconut.bool  #1498 (line in Coconut source)
                if TYPE_CHECKING:  #1498 (line in Coconut source)
                    _coconut_case_match_to_9_orig = _coconut_case_match_to_9  #1498 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut.unmatched  #1498 (line in Coconut source)
                    found = _coconut.unmatched  #1498 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1498 (line in Coconut source)
                    _coconut_match_temp_186 = _coconut_match_fields(_coconut_case_match_to_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #1498 (line in Coconut source)
                    if _coconut_match_temp_186 is not None:  #1498 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_186[0]  #1498 (line in Coconut source)
                        _coconut_case_match_check_9 = True  #1498 (line in Coconut source)
                if _coconut_case_match_check_9:  #1498 (line in Coconut source)
                    found = _coconut_match_set_name_found  #1498 (line in Coconut source)
                if _coconut_case_match_check_9 is True:  #1498 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(_coconut_partial(Of, found), effects(rest))  #1499 (line in Coconut source)
                if _coconut_case_match_check_9 is False:  #1500 (line in Coconut source)
                    if TYPE_CHECKING:  #1500 (line in Coconut source)
                        _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #1500 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_9, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1500 (line in Coconut source)
                        _coconut_match_temp_187 = _coconut_match_fields(_coconut_case_match_to_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1500 (line in Coconut source)
                        if _coconut_match_temp_187 is not None:  #1500 (line in Coconut source)
                            _coconut_case_match_check_9 = True  #1500 (line in Coconut source)
                    if _coconut_case_match_check_9 is True:  #1500 (line in Coconut source)
                        try:  #1501 (line in Coconut source)
                            _coconut_tre_check_0 = _first_of is _coconut_recursive_func_2  #1501 (line in Coconut source)
                        except _coconut.NameError:  #1501 (line in Coconut source)
                            _coconut_tre_check_0 = False  #1501 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #1501 (line in Coconut source)
                            (pick, default, stream,) = (pick, default, rest,)  #1501 (line in Coconut source)
                            continue  #1501 (line in Coconut source)
                        else:  #1501 (line in Coconut source)
                            return _coconut_tail_call_of(_first_of)(pick, default, rest)  #1501 (line in Coconut source)

                if _coconut_case_match_check_9 is False:  #1497 (line in Coconut source)
                    if TYPE_CHECKING:  #1497 (line in Coconut source)
                        _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #1497 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_9, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_9, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1497 (line in Coconut source)
                            _coconut.match_already_handled()  #1497 (line in Coconut source)
                        else:  #1497 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_9)  #1497 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_9)  #1497 (line in Coconut source)

            else:  #1502 (line in Coconut source)
                if TYPE_CHECKING:  #1502 (line in Coconut source)
                    _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1502 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut.unmatched  #1502 (line in Coconut source)
                    m = _coconut.unmatched  #1502 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_8, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #1502 (line in Coconut source)
                    _coconut_match_temp_188 = _coconut_match_fields(_coconut_case_match_to_8, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1502 (line in Coconut source)
                    if _coconut_match_temp_188 is not None:  #1502 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_188[0]  #1502 (line in Coconut source)
                        _coconut_case_match_check_8 = True  #1502 (line in Coconut source)
                if _coconut_case_match_check_8:  #1502 (line in Coconut source)
                    m = _coconut_match_set_name_m  #1502 (line in Coconut source)
                if _coconut_case_match_check_8 is True:  #1502 (line in Coconut source)
                    return _coconut_tail_call_of(onwards)(m, _coconut_partial(_first_of, pick, default))  #1503 (line in Coconut source)


                if _coconut_case_match_check_8 is False:  #1493 (line in Coconut source)
                    if TYPE_CHECKING:  #1493 (line in Coconut source)
                        _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1493 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1493 (line in Coconut source)
                            _coconut.match_already_handled()  #1493 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1493 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_8)  #1493 (line in Coconut source)
                            _coconut_exhaustiveness_field_11 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_8))[0]  #1493 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_11, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1493 (line in Coconut source)
                                _coconut.match_already_handled()  #1493 (line in Coconut source)
                            else:  #1493 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_11)  #1493 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_11)  #1493 (line in Coconut source)
                        else:  #1493 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_8)  #1493 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_8)  #1493 (line in Coconut source)
        return None  #1491 (line in Coconut source)
_coconut_recursive_func_2 = _first_of  #1491 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_of)  #1491 (line in Coconut source)


@_coconut_tco  #1506 (line in Coconut source)
def _first_of_(pick: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], default: T.Any, stream: T.Any) -> T.Any:  #1506 (line in Coconut source)
    """_first_of, stopping as soon as it's found."""  #1507 (line in Coconut source)
    while True:  #1506 (line in Coconut source)
        _coconut_case_match_to_10 = expose(stream)  #1507 (line in Coconut source)
        _coconut_case_match_check_10 = False  # type: _coconut.bool  #1509 (line in Coconut source)
        if TYPE_CHECKING:  #1509 (line in Coconut source)
            _coconut_case_match_to_10_orig = _coconut_case_match_to_10  #1509 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_10, Return if TYPE_CHECKING or _coconut_type(Return) is _coconut_type else _coconut_checkable(Return)):  #1509 (line in Coconut source)
            _coconut_match_temp_189 = _coconut_match_fields(_coconut_case_match_to_10, Return, 'Return', 1)  # type: _coconut_matched_fields  #1509 (line in Coconut source)
            if _coconut_match_temp_189 is not None:  #1509 (line in Coconut source)
                _coconut_case_match_check_10 = True  #1509 (line in Coconut source)
        if _coconut_case_match_check_10 is True:  #1509 (line in Coconut source)
            return _coconut_tail_call_of(pure)(default)  #1510 (line in Coconut source)
        if _coconut_case_match_check_10 is False:  #1511 (line in Coconut source)
            if TYPE_CHECKING:  #1511 (line in Coconut source)
                _coconut_case_match_to_10 = _coconut_case_match_to_10_orig  #1511 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #1511 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #1511 (line in Coconut source)
                x = _coconut.unmatched  #1511 (line in Coconut source)
                rest = _coconut.unmatched  #1511 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_10, Step if TYPE_CHECKING or _coconut_type(Step) is _coconut_type else _coconut_checkable(Step)):  #1511 (line in Coconut source)
                _coconut_match_temp_190 = _coconut_match_fields(_coconut_case_match_to_10, Step, 'Step', 1)  # type: _coconut_matched_fields  #1511 (line in Coconut source)
                if _coconut_match_temp_190 is not None:  #1511 (line in Coconut source)
                    _coconut_match_temp_191 = _coconut_match_temp_190[0]  #1511 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_191, Of if TYPE_CHECKING or _coconut_type(Of) is _coconut_type else _coconut_checkable(Of)):  #1511 (line in Coconut source)
                        _coconut_match_temp_192 = _coconut_match_fields(_coconut_match_temp_191, Of, 'Of', 2)  # type: _coconut_matched_fields  #1511 (line in Coconut source)
                        if _coconut_match_temp_192 is not None:  #1511 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_192[0]  #1511 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_192[1]  #1511 (line in Coconut source)
                            _coconut_case_match_check_10 = True  #1511 (line in Coconut source)
            if _coconut_case_match_check_10:  #1511 (line in Coconut source)
                x = _coconut_match_set_name_x  #1511 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1511 (line in Coconut source)
            if _coconut_case_match_check_10 is True:  #1511 (line in Coconut source)
                _coconut_case_match_to_11 = pick(x)  #1512 (line in Coconut source)
                _coconut_case_match_check_11 = False  # type: _coconut.bool  #1513 (line in Coconut source)
                if TYPE_CHECKING:  #1513 (line in Coconut source)
                    _coconut_case_match_to_11_orig = _coconut_case_match_to_11  #1513 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut.unmatched  #1513 (line in Coconut source)
                    found = _coconut.unmatched  #1513 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_11, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1513 (line in Coconut source)
                    _coconut_match_temp_193 = _coconut_match_fields(_coconut_case_match_to_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #1513 (line in Coconut source)
                    if _coconut_match_temp_193 is not None:  #1513 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_193[0]  #1513 (line in Coconut source)
                        _coconut_case_match_check_11 = True  #1513 (line in Coconut source)
                if _coconut_case_match_check_11:  #1513 (line in Coconut source)
                    found = _coconut_match_set_name_found  #1513 (line in Coconut source)
                if _coconut_case_match_check_11 is True:  #1513 (line in Coconut source)
                    return _coconut_tail_call_of(pure)(found)  #1514 (line in Coconut source)
                if _coconut_case_match_check_11 is False:  #1515 (line in Coconut source)
                    if TYPE_CHECKING:  #1515 (line in Coconut source)
                        _coconut_case_match_to_11 = _coconut_case_match_to_11_orig  #1515 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_11, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1515 (line in Coconut source)
                        _coconut_match_temp_194 = _coconut_match_fields(_coconut_case_match_to_11, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1515 (line in Coconut source)
                        if _coconut_match_temp_194 is not None:  #1515 (line in Coconut source)
                            _coconut_case_match_check_11 = True  #1515 (line in Coconut source)
                    if _coconut_case_match_check_11 is True:  #1515 (line in Coconut source)
                        try:  #1516 (line in Coconut source)
                            _coconut_tre_check_0 = _first_of_ is _coconut_recursive_func_3  #1516 (line in Coconut source)
                        except _coconut.NameError:  #1516 (line in Coconut source)
                            _coconut_tre_check_0 = False  #1516 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #1516 (line in Coconut source)
                            (pick, default, stream,) = (pick, default, rest,)  #1516 (line in Coconut source)
                            continue  #1516 (line in Coconut source)
                        else:  #1516 (line in Coconut source)
                            return _coconut_tail_call_of(_first_of_)(pick, default, rest)  #1516 (line in Coconut source)

                if _coconut_case_match_check_11 is False:  #1512 (line in Coconut source)
                    if TYPE_CHECKING:  #1512 (line in Coconut source)
                        _coconut_case_match_to_11 = _coconut_case_match_to_11_orig  #1512 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_11, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_11, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1512 (line in Coconut source)
                            _coconut.match_already_handled()  #1512 (line in Coconut source)
                        else:  #1512 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_11)  #1512 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_11)  #1512 (line in Coconut source)

            else:  #1517 (line in Coconut source)
                if TYPE_CHECKING:  #1517 (line in Coconut source)
                    _coconut_case_match_to_10 = _coconut_case_match_to_10_orig  #1517 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut.unmatched  #1517 (line in Coconut source)
                    m = _coconut.unmatched  #1517 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_10, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #1517 (line in Coconut source)
                    _coconut_match_temp_195 = _coconut_match_fields(_coconut_case_match_to_10, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #1517 (line in Coconut source)
                    if _coconut_match_temp_195 is not None:  #1517 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_195[0]  #1517 (line in Coconut source)
                        _coconut_case_match_check_10 = True  #1517 (line in Coconut source)
                if _coconut_case_match_check_10:  #1517 (line in Coconut source)
                    m = _coconut_match_set_name_m  #1517 (line in Coconut source)
                if _coconut_case_match_check_10 is True:  #1517 (line in Coconut source)
                    return _coconut_tail_call_of(onwards)(m, _coconut_partial(_first_of_, pick, default))  #1518 (line in Coconut source)


                if _coconut_case_match_check_10 is False:  #1508 (line in Coconut source)
                    if TYPE_CHECKING:  #1508 (line in Coconut source)
                        _coconut_case_match_to_10 = _coconut_case_match_to_10_orig  #1508 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_10, _coconut.unhandled_data_type(Return, 1)[0] or Return) or _coconut.isinstance(_coconut_case_match_to_10, _coconut.unhandled_data_type(Effect, 1)[0] or Effect):  #1508 (line in Coconut source)
                            _coconut.match_already_handled()  #1508 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_case_match_to_10, _coconut.unhandled_data_type(Step, 1)[0] or Step):  #1508 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_10)  #1508 (line in Coconut source)
                            _coconut_exhaustiveness_field_12 = _coconut.data_fields_tuple(_coconut.fields_of(Step)(_coconut_case_match_to_10))[0]  #1508 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_12, _coconut.unhandled_data_type(Of, 2)[0] or Of):  #1508 (line in Coconut source)
                                _coconut.match_already_handled()  #1508 (line in Coconut source)
                            else:  #1508 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_12)  #1508 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_12)  #1508 (line in Coconut source)
                        else:  #1508 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_10)  #1508 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_10)  #1508 (line in Coconut source)
        return None  #1506 (line in Coconut source)
_coconut_recursive_func_3 = _first_of_  #1506 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_of_)  #1506 (line in Coconut source)


@_coconut_tco  #1521 (line in Coconut source)
def head(stream: T.Any) -> T.Any:  #1521 (line in Coconut source)
    """
    head :: Monad m => Stream (Of a) m r -> m (Of (Maybe a) r)
    """  #1524 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda x: Just(Just(x)), nothing, stream)  #1525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #1521 (line in Coconut source)


@_coconut_tco  #1528 (line in Coconut source)
def head_(stream: T.Any) -> T.Any:  #1528 (line in Coconut source)
    """
    head_ :: Monad m => Stream (Of a) m r -> m (Maybe a)
    """  #1531 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda x: Just(Just(x)), nothing, stream)  #1532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head_)  #1528 (line in Coconut source)


@_coconut_tco  #1535 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> T.Any:  #1535 (line in Coconut source)
    """
    all :: Monad m => (a -> Bool) -> Stream (Of a) m r -> m (Of Bool r)
    """  #1538 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda x: nothing if pred(x) else Just(False), True, stream)  #1539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #1535 (line in Coconut source)


@_coconut_tco  #1542 (line in Coconut source)
def all_(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> T.Any:  #1542 (line in Coconut source)
    """
    all_ :: Monad m => (a -> Bool) -> Stream (Of a) m r -> m Bool
    """  #1545 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda x: nothing if pred(x) else Just(False), True, stream)  #1546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all_)  #1542 (line in Coconut source)


@_coconut_tco  #1549 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> T.Any:  #1549 (line in Coconut source)
    """
    any :: Monad m => (a -> Bool) -> Stream (Of a) m r -> m (Of Bool r)
    """  #1552 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda x: Just(True) if pred(x) else nothing, False, stream)  #1553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #1549 (line in Coconut source)


@_coconut_tco  #1556 (line in Coconut source)
def any_(pred: _coconut.typing.Callable[[T.Any], bool], stream: T.Any) -> T.Any:  #1556 (line in Coconut source)
    """
    any_ :: Monad m => (a -> Bool) -> Stream (Of a) m r -> m Bool
    """  #1559 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda x: Just(True) if pred(x) else nothing, False, stream)  #1560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any_)  #1556 (line in Coconut source)


@_coconut_tco  #1563 (line in Coconut source)
def elem(x: T.Any, stream: T.Any) -> T.Any:  #1563 (line in Coconut source)
    """
    elem :: (Monad m, Eq a) => a -> Stream (Of a) m r -> m (Of Bool r)
    """  #1566 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda y: Just(True) if x == y else nothing, False, stream)  #1567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #1563 (line in Coconut source)


@_coconut_tco  #1570 (line in Coconut source)
def elem_(x: T.Any, stream: T.Any) -> T.Any:  #1570 (line in Coconut source)
    """
    elem_ :: (Monad m, Eq a) => a -> Stream (Of a) m r -> m Bool
    """  #1573 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda y: Just(True) if x == y else nothing, False, stream)  #1574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem_)  #1570 (line in Coconut source)


@_coconut_tco  #1577 (line in Coconut source)
def notElem(x: T.Any, stream: T.Any) -> T.Any:  #1577 (line in Coconut source)
    """
    notElem :: (Monad m, Eq a) => a -> Stream (Of a) m r -> m (Of Bool r)
    """  #1580 (line in Coconut source)
    return _coconut_tail_call_of(_first_of)(lambda y: Just(False) if x == y else nothing, True, stream)  #1581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #1577 (line in Coconut source)


@_coconut_tco  #1584 (line in Coconut source)
def notElem_(x: T.Any, stream: T.Any) -> T.Any:  #1584 (line in Coconut source)
    """
    notElem_ :: (Monad m, Eq a) => a -> Stream (Of a) m r -> m Bool
    """  #1587 (line in Coconut source)
    return _coconut_tail_call_of(_first_of_)(lambda y: Just(False) if x == y else nothing, True, stream)  #1588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem_)  #1584 (line in Coconut source)


__all__ = [  #1591 (line in Coconut source)
    "Of",  #1592 (line in Coconut source)
    "Stream",  #1593 (line in Coconut source)
    "mapped",  #1594 (line in Coconut source)
    "mappedPost",  #1595 (line in Coconut source)
    "maps",  #1596 (line in Coconut source)
    "mapsPost",  #1597 (line in Coconut source)
    "separate",  #1598 (line in Coconut source)
    "switch",  #1599 (line in Coconut source)
    "unseparate",  #1600 (line in Coconut source)
    "fst_",  #1601 (line in Coconut source)
    "snd_",  #1602 (line in Coconut source)
    "mapOf",  #1603 (line in Coconut source)
    "lazily",  #1604 (line in Coconut source)
    "strictly",  #1605 (line in Coconut source)
    "yield_",  #1606 (line in Coconut source)
    "each",  #1607 (line in Coconut source)
    "cons",  #1608 (line in Coconut source)
    "fromHandle",  #1609 (line in Coconut source)
    "stdinLn",  #1610 (line in Coconut source)
    "iterate",  #1611 (line in Coconut source)
    "iterateM",  #1612 (line in Coconut source)
    "repeat",  #1613 (line in Coconut source)
    "repeatM",  #1614 (line in Coconut source)
    "replicate",  #1615 (line in Coconut source)
    "replicateM",  #1616 (line in Coconut source)
    "untilLeft",  #1617 (line in Coconut source)
    "untilRight",  #1618 (line in Coconut source)
    "unfoldr",  #1619 (line in Coconut source)
    "reread",  #1620 (line in Coconut source)
    "cycle",  #1621 (line in Coconut source)
    "enumFrom",  #1622 (line in Coconut source)
    "enumFromThen",  #1623 (line in Coconut source)
    "readLn",  #1624 (line in Coconut source)
    "mapM_",  #1625 (line in Coconut source)
    "effects",  #1626 (line in Coconut source)
    "erase",  #1627 (line in Coconut source)
    "drained",  #1628 (line in Coconut source)
    "toHandle",  #1629 (line in Coconut source)
    "stdoutLn",  #1630 (line in Coconut source)
    "stdoutLn_",  #1631 (line in Coconut source)
    "print",  #1632 (line in Coconut source)
    "readFile",  #1633 (line in Coconut source)
    "writeFile",  #1634 (line in Coconut source)
    "map",  #1635 (line in Coconut source)
    "mapM",  #1636 (line in Coconut source)
    "sequence",  #1637 (line in Coconut source)
    "chain",  #1638 (line in Coconut source)
    "for_",  #1639 (line in Coconut source)
    "with_",  #1640 (line in Coconut source)
    "subst",  #1641 (line in Coconut source)
    "copy",  #1642 (line in Coconut source)
    "duplicate",  #1643 (line in Coconut source)
    "store",  #1644 (line in Coconut source)
    "filter",  #1645 (line in Coconut source)
    "filterM",  #1646 (line in Coconut source)
    "mapMaybe",  #1647 (line in Coconut source)
    "mapMaybeM",  #1648 (line in Coconut source)
    "catMaybes",  #1649 (line in Coconut source)
    "concat",  #1650 (line in Coconut source)
    "delay",  #1651 (line in Coconut source)
    "intersperse",  #1652 (line in Coconut source)
    "show",  #1653 (line in Coconut source)
    "read",  #1654 (line in Coconut source)
    "wrapEffect",  #1655 (line in Coconut source)
    "scan",  #1656 (line in Coconut source)
    "scanM",  #1657 (line in Coconut source)
    "scanned",  #1658 (line in Coconut source)
    "take",  #1659 (line in Coconut source)
    "splitAt",  #1660 (line in Coconut source)
    "span",  #1661 (line in Coconut source)
    "break_",  #1662 (line in Coconut source)
    "takeWhile",  #1663 (line in Coconut source)
    "takeWhileM",  #1664 (line in Coconut source)
    "drop",  #1665 (line in Coconut source)
    "dropWhile",  #1666 (line in Coconut source)
    "next",  #1667 (line in Coconut source)
    "uncons",  #1668 (line in Coconut source)
    "groupBy",  #1669 (line in Coconut source)
    "group",  #1670 (line in Coconut source)
    "breaks",  #1671 (line in Coconut source)
    "split",  #1672 (line in Coconut source)
    "breakWhen",  #1673 (line in Coconut source)
    "nubOrdOn",  #1674 (line in Coconut source)
    "nubOrd",  #1675 (line in Coconut source)
    "nubIntOn",  #1676 (line in Coconut source)
    "nubInt",  #1677 (line in Coconut source)
    "slidingWindow",  #1678 (line in Coconut source)
    "slidingWindowMinBy",  #1679 (line in Coconut source)
    "slidingWindowMaxBy",  #1680 (line in Coconut source)
    "slidingWindowMinOn",  #1681 (line in Coconut source)
    "slidingWindowMaxOn",  #1682 (line in Coconut source)
    "slidingWindowMin",  #1683 (line in Coconut source)
    "slidingWindowMax",  #1684 (line in Coconut source)
    "distinguish",  #1685 (line in Coconut source)
    "eitherToSum",  #1686 (line in Coconut source)
    "sumToEither",  #1687 (line in Coconut source)
    "composeToSum",  #1688 (line in Coconut source)
    "sumToCompose",  #1689 (line in Coconut source)
    "partitionEithers",  #1690 (line in Coconut source)
    "partition",  #1691 (line in Coconut source)
    "unzip",  #1692 (line in Coconut source)
    "zipWith3",  #1693 (line in Coconut source)
    "zipWith",  #1694 (line in Coconut source)
    "zip",  #1695 (line in Coconut source)
    "zip3",  #1696 (line in Coconut source)
    "mergeBy",  #1697 (line in Coconut source)
    "mergeOn",  #1698 (line in Coconut source)
    "merge",  #1699 (line in Coconut source)
    "fold",  #1700 (line in Coconut source)
    "fold_",  #1701 (line in Coconut source)
    "foldM",  #1702 (line in Coconut source)
    "foldM_",  #1703 (line in Coconut source)
    "foldrM",  #1704 (line in Coconut source)
    "foldrT",  #1705 (line in Coconut source)
    "foldMap",  #1706 (line in Coconut source)
    "foldMap_",  #1707 (line in Coconut source)
    "mconcat",  #1708 (line in Coconut source)
    "mconcat_",  #1709 (line in Coconut source)
    "sum",  #1710 (line in Coconut source)
    "sum_",  #1711 (line in Coconut source)
    "product",  #1712 (line in Coconut source)
    "product_",  #1713 (line in Coconut source)
    "length",  #1714 (line in Coconut source)
    "length_",  #1715 (line in Coconut source)
    "last",  #1716 (line in Coconut source)
    "last_",  #1717 (line in Coconut source)
    "maximum",  #1718 (line in Coconut source)
    "maximum_",  #1719 (line in Coconut source)
    "minimum",  #1720 (line in Coconut source)
    "minimum_",  #1721 (line in Coconut source)
    "toList",  #1722 (line in Coconut source)
    "toList_",  #1723 (line in Coconut source)
    "head",  #1724 (line in Coconut source)
    "head_",  #1725 (line in Coconut source)
    "all",  #1726 (line in Coconut source)
    "all_",  #1727 (line in Coconut source)
    "any",  #1728 (line in Coconut source)
    "any_",  #1729 (line in Coconut source)
    "elem",  #1730 (line in Coconut source)
    "elem_",  #1731 (line in Coconut source)
    "notElem",  #1732 (line in Coconut source)
    "notElem_"]  #1733 (line in Coconut source)
