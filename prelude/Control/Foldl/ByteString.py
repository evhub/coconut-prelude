#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfc7b3fa6

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Foldl/ByteString.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Foldl.ByteString (the foldl package): folds over the chunks of a ByteString,
which give the same results however it's split up.

    import prelude.Control.Foldl.ByteString as LB
    LB.fold(LB.length, b"abc") == 3
    L.fold(LB.count(0x61), chunks)

Haskell's module also re-exports the types of Control.Foldl.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

import prelude.Control.Foldl as _L  #14 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.Control.Foldl import Fold  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Control.Foldl import FoldM  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Control.Lens.Fold import folded  #17 (line in Coconut source)
from prelude.Data.ByteString.Lazy import toChunks  #18 (line in Coconut source)


@_coconut_tco  #21 (line in Coconut source)
def _elements(f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #21 (line in Coconut source)
    """f on every element of every chunk."""  #22 (line in Coconut source)
    return _coconut_tail_call_of(_L.handles)(folded, f)  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements)  #21 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #26 (line in Coconut source)

@_coconut_tco  #29 (line in Coconut source)
def fold(f: Fold[bytes, _coconut_typevar_B_0], xs: bytes) -> _coconut_typevar_B_0:  #26 (line in Coconut source)
    """
    fold :: Fold ByteString a -> LazyByteString -> a
    """  #29 (line in Coconut source)
    return _coconut_tail_call_of(_L.fold)(f, toChunks(xs))  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #26 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def foldM(f: FoldM[bytes, T.Any], xs: bytes) -> T.Any:  #33 (line in Coconut source)
    """
    foldM :: Monad m => FoldM m ByteString a -> LazyByteString -> m a
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(_L.foldM)(f, toChunks(xs))  #37 (line in Coconut source)


#: head :: Fold ByteString (Maybe Word8)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #33 (line in Coconut source)


head: Fold[bytes, Maybe[int]] = _elements(_L.head)  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)

#: last :: Fold ByteString (Maybe Word8)
last: Fold[bytes, Maybe[int]] = _elements(_L.last)  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)

#: null :: Fold ByteString Bool
null: Fold[bytes, bool] = Fold(lambda empty, chunk: empty and not chunk, True, ident)  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)

#: length :: Fold ByteString Int
length: Fold[bytes, int] = Fold(lambda n, chunk: n + len(chunk), 0, ident)  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[int], bool]) -> Fold[bytes, bool]:  #53 (line in Coconut source)
    """
    any :: (Word8 -> Bool) -> Fold ByteString Bool
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(_elements)(_L.any(pred))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[int], bool]) -> Fold[bytes, bool]:  #60 (line in Coconut source)
    """
    all :: (Word8 -> Bool) -> Fold ByteString Bool
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(_elements)(_L.all(pred))  #64 (line in Coconut source)


#: maximum :: Fold ByteString (Maybe Word8)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #60 (line in Coconut source)


maximum: Fold[bytes, Maybe[int]] = _elements(_L.maximum)  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)

#: minimum :: Fold ByteString (Maybe Word8)
minimum: Fold[bytes, Maybe[int]] = _elements(_L.minimum)  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def elem(x: int) -> Fold[bytes, bool]:  #74 (line in Coconut source)
    """
    elem :: Word8 -> Fold ByteString Bool
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(Fold)(lambda found, chunk: found or x in chunk, False, ident)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #74 (line in Coconut source)


def notElem(x: int) -> Fold[bytes, bool]:  #81 (line in Coconut source)
    """
    notElem :: Word8 -> Fold ByteString Bool
    """  #84 (line in Coconut source)
    return (fmap)((_coconut.operator.not_), elem(x))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #81 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[int], bool]) -> Fold[bytes, Maybe[int]]:  #88 (line in Coconut source)
    """
    find :: (Word8 -> Bool) -> Fold ByteString (Maybe Word8)
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(_elements)(_L.find(pred))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def index(i: int) -> Fold[bytes, Maybe[int]]:  #95 (line in Coconut source)
    """
    index :: Int -> Fold ByteString (Maybe Word8)
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(_elements)(_L.index(i))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def elemIndex(x: int) -> Fold[bytes, Maybe[int]]:  #102 (line in Coconut source)
    """
    elemIndex :: Word8 -> Fold ByteString (Maybe Int)
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_elements)(_L.elemIndex(x))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[int], bool]) -> Fold[bytes, Maybe[int]]:  #109 (line in Coconut source)
    """
    findIndex :: (Word8 -> Bool) -> Fold ByteString (Maybe Int)
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(_elements)(_L.findIndex(pred))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def count(x: int) -> Fold[bytes, int]:  #116 (line in Coconut source)
    """
    count :: Word8 -> Fold ByteString Int
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(Fold)(lambda n, chunk: n + chunk.count(x), 0, ident)  #120 (line in Coconut source)


#: lazy :: Fold ByteString LazyByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #116 (line in Coconut source)


lazy: Fold[bytes, bytes] = (fmap)(b"".join, _L.list)  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)


__all__ = [  #127 (line in Coconut source)
    "fold",  #128 (line in Coconut source)
    "foldM",  #129 (line in Coconut source)
    "head",  #130 (line in Coconut source)
    "last",  #131 (line in Coconut source)
    "null",  #132 (line in Coconut source)
    "length",  #133 (line in Coconut source)
    "any",  #134 (line in Coconut source)
    "all",  #135 (line in Coconut source)
    "maximum",  #136 (line in Coconut source)
    "minimum",  #137 (line in Coconut source)
    "elem",  #138 (line in Coconut source)
    "notElem",  #139 (line in Coconut source)
    "find",  #140 (line in Coconut source)
    "index",  #141 (line in Coconut source)
    "elemIndex",  #142 (line in Coconut source)
    "findIndex",  #143 (line in Coconut source)
    "count",  #144 (line in Coconut source)
    "lazy",  #145 (line in Coconut source)
    "Fold",  #146 (line in Coconut source)
    "FoldM"]  #147 (line in Coconut source)
