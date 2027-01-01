#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xefe3dc29

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/System/IO/Streams/Combinators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Streams.Combinators (the io-streams package): changing what goes
through a stream. What's put back into a stream that was made from another
one's filter, take, or drop is put back into that one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, max, min, reversed, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.foldable import mapM_ as _for_each  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #13 (line in Coconut source)
from prelude.Control.Monad import when  #14 (line in Coconut source)
from prelude.Data.IORef import IORef  #15 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #15 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #15 (line in Coconut source)
from prelude.Data.IORef import newIORef  #15 (line in Coconut source)
from prelude.Data.IORef import readIORef  #15 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #15 (line in Coconut source)
from prelude.System.IO.Streams.Internal import InputStream  #23 (line in Coconut source)
from prelude.System.IO.Streams.Internal import OutputStream  #23 (line in Coconut source)
from prelude.System.IO.Streams.Internal import _reading  #23 (line in Coconut source)
from prelude.System.IO.Streams.Internal import makeInputStream  #23 (line in Coconut source)
from prelude.System.IO.Streams.Internal import makeOutputStream  #23 (line in Coconut source)
from prelude.System.IO.Streams.Internal import read  #23 (line in Coconut source)
from prelude.System.IO.Streams.Internal import unRead  #23 (line in Coconut source)
from prelude.System.IO.Streams.Internal import write  #23 (line in Coconut source)


_done: IO[Unit] = IO(lambda: ())  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)


# Folds:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #41 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def outputFoldM(  #41 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_B_0], IO[_coconut_typevar_A_0]],  #42 (line in Coconut source)
    initial: _coconut_typevar_A_0,  #43 (line in Coconut source)
    stream: OutputStream[_coconut_typevar_B_0]  #44 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[OutputStream[_coconut_typevar_B_0], IO[_coconut_typevar_A_0]])]:  #45 (line in Coconut source)
    """
    outputFoldM :: (a -> b -> IO a) -> a -> OutputStream b -> IO (OutputStream b, IO a)
    -- a stream that also folds what's written to it, and an action that
    --  gives the result so far and starts again
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(initial).__bind__)(lambda ref: (  #51 (line in Coconut source)
        _written(  #52 (line in Coconut source)
            (lambda x: _folding(func, ref, x).__bind__(lambda _: write(Just(x), stream))), stream)  #53 (line in Coconut source)
        .__fmap__(lambda folded: (folded, _taken(initial, ref)))))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputFoldM)  #41 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def inputFoldM(  #59 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_B_1], IO[_coconut_typevar_A_1]],  #60 (line in Coconut source)
    initial: _coconut_typevar_A_1,  #61 (line in Coconut source)
    stream: InputStream[_coconut_typevar_B_1]  #62 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[InputStream[_coconut_typevar_B_1], IO[_coconut_typevar_A_1]])]:  #63 (line in Coconut source)
    """
    inputFoldM :: (a -> b -> IO a) -> a -> InputStream b -> IO (InputStream b, IO a)
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(initial).__bind__)(lambda ref: (  #67 (line in Coconut source)
        mapM_(_coconut_partial(_folding, func, ref), stream)  #68 (line in Coconut source)
        .__fmap__(lambda folded: (folded, _taken(initial, ref)))))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputFoldM)  #59 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _folding(func: T.Any, ref: IORef[T.Any], x: T.Any) -> IO[Unit]:  #73 (line in Coconut source)
    return _coconut_tail_call_of(readIORef(ref).__bind__(lambda state: func(state, x)).__bind__)(_coconut_partial(writeIORef, ref))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folding)  #73 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def _taken(initial: _coconut_typevar_A_2, ref: IORef[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #77 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef)(ref, lambda state: (initial, state))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_taken)  #77 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def fold(func: _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_A_3], _coconut_typevar_S_0], seed: _coconut_typevar_S_0, stream: InputStream[_coconut_typevar_A_3]) -> IO[_coconut_typevar_S_0]:  #81 (line in Coconut source)
    """
    fold :: (s -> a -> s) -> s -> InputStream a -> IO s
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(stream, IO(lambda: seed), lambda x: fold(func, func(seed, x), stream))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #81 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #88 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def foldM(func: _coconut.typing.Callable[[_coconut_typevar_S_1, _coconut_typevar_A_4], IO[_coconut_typevar_S_1]], seed: _coconut_typevar_S_1, stream: InputStream[_coconut_typevar_A_4]) -> IO[_coconut_typevar_S_1]:  #88 (line in Coconut source)
    """
    foldM :: (s -> a -> IO s) -> s -> InputStream a -> IO s
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(  #92 (line in Coconut source)
        stream,  #93 (line in Coconut source)
        IO(lambda: seed),  #94 (line in Coconut source)
        lambda x: func(seed, x).__bind__(lambda new: foldM(func, new, stream)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #88 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def fold_(  #99 (line in Coconut source)
    op: _coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_A_5], _coconut_typevar_X_0],  #100 (line in Coconut source)
    seed: _coconut_typevar_X_0,  #101 (line in Coconut source)
    done: _coconut.typing.Callable[[_coconut_typevar_X_0], _coconut_typevar_S_2],  #102 (line in Coconut source)
    stream: InputStream[_coconut_typevar_A_5]  #103 (line in Coconut source)
    ) -> IO[_coconut_typevar_S_2]:  #104 (line in Coconut source)
    """
    fold_ :: (x -> a -> x) -> x -> (x -> s) -> InputStream a -> IO s
    -- for Control.Foldl's purely
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(fold(op, seed, stream).__fmap__)(done)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold_)  #99 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def foldM_(  #112 (line in Coconut source)
    op: _coconut.typing.Callable[[_coconut_typevar_X_1, _coconut_typevar_A_6], IO[_coconut_typevar_X_1]],  #113 (line in Coconut source)
    seed: IO[_coconut_typevar_X_1],  #114 (line in Coconut source)
    done: _coconut.typing.Callable[[_coconut_typevar_X_1], IO[_coconut_typevar_S_3]],  #115 (line in Coconut source)
    stream: InputStream[_coconut_typevar_A_6]  #116 (line in Coconut source)
    ) -> IO[_coconut_typevar_S_3]:  #117 (line in Coconut source)
    """
    foldM_ :: (x -> a -> IO x) -> IO x -> (x -> IO s) -> InputStream a -> IO s
    -- for Control.Foldl's impurely
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(seed.__bind__(lambda start: foldM(op, start, stream)).__bind__)(done)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM_)  #112 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[_coconut_typevar_A_7], bool], stream: InputStream[_coconut_typevar_A_7]) -> IO[bool]:  #125 (line in Coconut source)
    """
    any :: (a -> Bool) -> InputStream a -> IO Bool
    -- reads only until there's one
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(  #130 (line in Coconut source)
        stream, IO(lambda: False), lambda x: IO(lambda: True) if pred(x) else any(pred, stream))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #125 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[_coconut_typevar_A_8], bool], stream: InputStream[_coconut_typevar_A_8]) -> IO[bool]:  #135 (line in Coconut source)
    """
    all :: (a -> Bool) -> InputStream a -> IO Bool
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(any(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), stream).__fmap__)((_coconut.operator.not_))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #135 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def maximum(stream: InputStream[_coconut_typevar_A_9]) -> IO[Maybe[_coconut_typevar_A_9]]:  #142 (line in Coconut source)
    """
    maximum :: Ord a => InputStream a -> IO (Maybe a)
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_best)(max, stream)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #142 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def minimum(stream: InputStream[_coconut_typevar_A_10]) -> IO[Maybe[_coconut_typevar_A_10]]:  #149 (line in Coconut source)
    """
    minimum :: Ord a => InputStream a -> IO (Maybe a)
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_best)(min, stream)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _best(better: T.Any, stream: InputStream[T.Any]) -> IO[Maybe[T.Any]]:  #156 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(stream, IO(lambda: nothing), lambda x: fold(better, x, stream).__fmap__(Just))  #157 (line in Coconut source)


# Making a stream:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best)  #156 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #163 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def unfoldM(func: _coconut.typing.Callable[[_coconut_typevar_B_2], IO[Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_11, _coconut_typevar_B_2])]]], seed: _coconut_typevar_B_2) -> IO[InputStream[_coconut_typevar_A_11]]:  #163 (line in Coconut source)
    """
    unfoldM :: (b -> IO (Maybe (a, b))) -> b -> IO (InputStream a)
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(seed).__bind__)(lambda ref: makeInputStream(  #167 (line in Coconut source)
        readIORef(ref).__bind__(func).__bind__(_coconut_partial(_unfolded, ref))))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM)  #163 (line in Coconut source)


if TYPE_CHECKING:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def _unfolded(ref: T.Any, step: Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]) -> IO[Maybe[T.Any]]:  #172 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #172 (line in Coconut source)
            if _coconut.isinstance(step, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #172 (line in Coconut source)
                pass  #172 (line in Coconut source)
            elif _coconut.isinstance(step, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #172 (line in Coconut source)
                _coconut.match_unhandled(step)  #172 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(step))[0]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #172 (line in Coconut source)
                    pass  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #172 (line in Coconut source)
            else:  #172 (line in Coconut source)
                _coconut.match_must_be_total(step)  #172 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #174 (line in Coconut source)
        if _coconut.is_instance(step, _coconut_case_instance_0):  #174 (line in Coconut source)
            return IO(lambda: nothing)  #174 (line in Coconut source)
        if _coconut.isinstance(step, Just) and _coconut.bool():  #175 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(step))[0]  #175 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #175 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #175 (line in Coconut source)
            x = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #175 (line in Coconut source)
            seed = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #175 (line in Coconut source)
            return (bind)(writeIORef(ref, seed), (lambda _: pure(Just(x))))  #175 (line in Coconut source)


        # Changing what's read:


        raise _coconut.NotImplementedError  #172 (line in Coconut source)
else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('2 ref, step', {"ref": 'T.Any', "step": 'Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]', "return": 'IO[Maybe[T.Any]]'})  #172 (line in Coconut source)
    def _unfolded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        if not _coconut_match_check_0:  #174 (line in Coconut source)
            if _coconut_match_args_len == 2:  #174 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #174 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #174 (line in Coconut source)
                        _coconut_match_check_0 = None  #174 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Nothing, 'Nothing', 0, ())  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: nothing)  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ref" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_match_args[0]  #175 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #175 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #175 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #175 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #175 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #175 (line in Coconut source)
                            _coconut_match_set_name_seed = _coconut_match_temp_4[1]  #175 (line in Coconut source)
                            if not _coconut_match_kwargs:  #175 (line in Coconut source)
                                _coconut_match_check_0 = True  #175 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #175 (line in Coconut source)
                        _coconut_match_check_0 = None  #175 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #175 (line in Coconut source)
                x = _coconut_match_set_name_x  #175 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #175 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #175 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(ref, Just((x, seed)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #175 (line in Coconut source)

                return _coconut_tail_call_of((bind))(writeIORef(ref, seed), (lambda _: pure(Just(x))))  #175 (line in Coconut source)






        if not _coconut_match_check_0:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unfolded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #172 (line in Coconut source)




_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #181 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_B_3], stream: InputStream[_coconut_typevar_A_12]) -> IO[InputStream[_coconut_typevar_B_3]]:  #181 (line in Coconut source)
    """
    map :: (a -> b) -> InputStream a -> IO (InputStream b)
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(makeInputStream)(read(stream).__fmap__(_coconut.operator.methodcaller("__fmap__", func)))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #181 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #188 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[_coconut_typevar_A_13], IO[_coconut_typevar_B_4]], stream: InputStream[_coconut_typevar_A_13]) -> IO[InputStream[_coconut_typevar_B_4]]:  #188 (line in Coconut source)
    """
    mapM :: (a -> IO b) -> InputStream a -> IO (InputStream b)
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(makeInputStream)(_reading(stream, IO(lambda: nothing), lambda x: func(x).__fmap__(Just)))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #188 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #199 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[_coconut_typevar_A_14], IO[T.Any]], stream: InputStream[_coconut_typevar_A_14]) -> IO[InputStream[_coconut_typevar_A_14]]:  #195 (line in Coconut source)
    """
    mapM_ :: (a -> IO b) -> InputStream a -> IO (InputStream a)
    -- the same values, each of which something is done with first
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(mapM)((lambda x: func(x).__fmap__(const(x))), stream)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #195 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #203 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #206 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_15], Maybe[_coconut_typevar_B_5]], stream: InputStream[_coconut_typevar_A_15]) -> IO[InputStream[_coconut_typevar_B_5]]:  #203 (line in Coconut source)
    """
    mapMaybe :: (a -> Maybe b) -> InputStream a -> IO (InputStream b)
    """  #206 (line in Coconut source)

    @_coconut_tco  #208 (line in Coconut source)
    def go() -> IO[Maybe[_coconut_typevar_B_5]]:  #208 (line in Coconut source)
        return _coconut_tail_call_of(_reading)(stream, IO(lambda: nothing), lambda x: maybe(go(), _coconut_base_compose(Just, (pure, 0, False)), func(x)))  #209 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "Maybe": lambda: Maybe, "_coconut_typevar_B_5": lambda: _coconut_typevar_B_5})  #208 (line in Coconut source)


    return _coconut_tail_call_of(makeInputStream)(go())  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #203 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #214 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_16], bool], stream: InputStream[_coconut_typevar_A_16]) -> IO[InputStream[_coconut_typevar_A_16]]:  #214 (line in Coconut source)
    """
    filter :: (a -> Bool) -> InputStream a -> IO (InputStream a)
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(filterM)((lambda x: IO(lambda: pred(x))), stream)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #214 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def filterM(pred: _coconut.typing.Callable[[_coconut_typevar_A_17], IO[bool]], stream: InputStream[_coconut_typevar_A_17]) -> IO[InputStream[_coconut_typevar_A_17]]:  #221 (line in Coconut source)
    """
    filterM :: (a -> IO Bool) -> InputStream a -> IO (InputStream a)
    """  #224 (line in Coconut source)

    @_coconut_tco  #226 (line in Coconut source)
    def go() -> IO[Maybe[_coconut_typevar_A_17]]:  #226 (line in Coconut source)
        return _coconut_tail_call_of(_reading)(  #226 (line in Coconut source)
            stream,  #227 (line in Coconut source)
            IO(lambda: nothing),  #228 (line in Coconut source)
            lambda x: pred(x).__bind__(  #229 (line in Coconut source)
                lambda keep: IO(lambda: Just(x)) if keep else go()))  #230 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "Maybe": lambda: Maybe, "_coconut_typevar_A_17": lambda: _coconut_typevar_A_17})  #226 (line in Coconut source)


    return _coconut_tail_call_of(IO)(lambda: InputStream(go(), _coconut_complex_partial(unRead, {1: stream}, 2, ())))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #221 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #237 (line in Coconut source)

@_coconut_tco  #240 (line in Coconut source)
def take(n: int, stream: InputStream[_coconut_typevar_A_18]) -> IO[InputStream[_coconut_typevar_A_18]]:  #237 (line in Coconut source)
    """
    take :: Int64 -> InputStream a -> IO (InputStream a)
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(n).__fmap__)(lambda ref: InputStream(  #241 (line in Coconut source)
        readIORef(ref).__bind__(  #242 (line in Coconut source)
            lambda k: _counted(ref, stream) if k > 0 else IO(lambda: nothing)),  #243 (line in Coconut source)
        _coconut_partial(_uncounted, ref, stream)))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #237 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def drop(n: int, stream: InputStream[_coconut_typevar_A_19]) -> IO[InputStream[_coconut_typevar_A_19]]:  #249 (line in Coconut source)
    """
    drop :: Int64 -> InputStream a -> IO (InputStream a)
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(n).__fmap__)(  #253 (line in Coconut source)
        lambda ref: InputStream(_dropping(ref, stream), _coconut_partial(_uncounted, ref, stream)))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #249 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def _dropping(ref: IORef[int], stream: InputStream[_coconut_typevar_A_20]) -> IO[Maybe[_coconut_typevar_A_20]]:  #258 (line in Coconut source)
    return _coconut_tail_call_of(readIORef(ref).__bind__)(lambda k: _counted(ref, stream).__bind__(  #259 (line in Coconut source)
        lambda x: pure(x) if k <= 0 or x == nothing else _dropping(ref, stream)))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dropping)  #258 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def _counted(ref: IORef[int], stream: InputStream[_coconut_typevar_A_21]) -> IO[Maybe[_coconut_typevar_A_21]]:  #264 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(  #264 (line in Coconut source)
        stream, IO(lambda: nothing), lambda x: (bind)(modifyIORef(ref, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ()))), (lambda _: pure(Just(x)))))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_counted)  #264 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def _uncounted(ref: IORef[int], stream: InputStream[_coconut_typevar_A_22], x: _coconut_typevar_A_22) -> IO[Unit]:  #269 (line in Coconut source)
    return _coconut_tail_call_of(unRead(x, stream).__bind__)(lambda _: modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uncounted)  #269 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def skipToEof(stream: InputStream[T.Any]) -> IO[Unit]:  #273 (line in Coconut source)
    """
    skipToEof :: InputStream a -> IO ()
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(stream, _done, lambda _: skipToEof(stream))  #277 (line in Coconut source)


# Changing what's written:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipToEof)  #273 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #283 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def contramap(func: _coconut.typing.Callable[[_coconut_typevar_A_23], _coconut_typevar_B_6], stream: OutputStream[_coconut_typevar_B_6]) -> IO[OutputStream[_coconut_typevar_A_23]]:  #283 (line in Coconut source)
    """
    contramap :: (a -> b) -> OutputStream b -> IO (OutputStream a)
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(makeOutputStream)(lambda x: write(x.__fmap__(func), stream))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramap)  #283 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #290 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #290 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def _written(func: _coconut.typing.Callable[[_coconut_typevar_A_24], IO[Unit]], stream: OutputStream[_coconut_typevar_B_7]) -> IO[OutputStream[_coconut_typevar_A_24]]:  #290 (line in Coconut source)
    """A stream that does something with each value, and ends another one."""  #291 (line in Coconut source)

    if TYPE_CHECKING:  #293 (line in Coconut source)
        @_coconut_tco  #293 (line in Coconut source)
        def go(x: Maybe[_coconut_typevar_A_24]) -> IO[Unit]:  #293 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #293 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #293 (line in Coconut source)
                    pass  #293 (line in Coconut source)
                else:  #293 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #293 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #295 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #296 (line in Coconut source)
            _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #295 (line in Coconut source)
            if _coconut.is_instance(x, _coconut_case_instance_1):  #295 (line in Coconut source)
                return write(nothing, stream)  #295 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #296 (line in Coconut source)
                _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #296 (line in Coconut source)
                return func(_coconut_case_x_0)  #296 (line in Coconut source)

            raise _coconut.NotImplementedError  #293 (line in Coconut source)
    else:  #293 (line in Coconut source)
        @_coconut_tco  #293 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[_coconut_typevar_A_24]', "return": 'IO[Unit]'}, closure={"Maybe": lambda: Maybe, "_coconut_typevar_A_24": lambda: _coconut_typevar_A_24, "IO": lambda: IO, "Unit": lambda: Unit})  #293 (line in Coconut source)
        def go(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #293 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #293 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #293 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #293 (line in Coconut source)
            if not _coconut_match_check_1:  #295 (line in Coconut source)
                if _coconut_match_args_len == 1:  #295 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #295 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #295 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #295 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #295 (line in Coconut source)
                            if not _coconut_match_kwargs:  #295 (line in Coconut source)
                                _coconut_match_check_1 = True  #295 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #295 (line in Coconut source)
                            _coconut_match_check_1 = None  #295 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_5, Nothing, 'Nothing', 0, ())  #295 (line in Coconut source)
                if _coconut_match_check_1:  #295 (line in Coconut source)

                    return _coconut_tail_call_of(write)(nothing, stream)  #295 (line in Coconut source)

            if not _coconut_match_check_1:  #296 (line in Coconut source)
                if _coconut_match_args_len == 1:  #296 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #296 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #296 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #296 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #296 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #296 (line in Coconut source)
                            if not _coconut_match_kwargs:  #296 (line in Coconut source)
                                _coconut_match_check_1 = True  #296 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #296 (line in Coconut source)
                            _coconut_match_check_1 = None  #296 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_7, Just, 'Just', 1, ())  #296 (line in Coconut source)
                if _coconut_match_check_1:  #296 (line in Coconut source)
                    x = _coconut_match_set_name_x  #296 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #296 (line in Coconut source)


            if not _coconut_match_check_1:  #293 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #293 (line in Coconut source)




    return _coconut_tail_call_of(makeOutputStream)(go)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #290 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #301 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #301 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def contramapM(func: _coconut.typing.Callable[[_coconut_typevar_A_25], IO[_coconut_typevar_B_8]], stream: OutputStream[_coconut_typevar_B_8]) -> IO[OutputStream[_coconut_typevar_A_25]]:  #301 (line in Coconut source)
    """
    contramapM :: (a -> IO b) -> OutputStream b -> IO (OutputStream a)
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(_written)((lambda x: func(x).__bind__(lambda y: write(Just(y), stream))), stream)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapM)  #301 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def contramapM_(  #308 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_26], IO[T.Any]],  #309 (line in Coconut source)
    stream: OutputStream[_coconut_typevar_A_26]  #310 (line in Coconut source)
    ) -> IO[OutputStream[_coconut_typevar_A_26]]:  #311 (line in Coconut source)
    """
    contramapM_ :: (a -> IO b) -> OutputStream a -> IO (OutputStream a)
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(_written)((lambda x: (bind)(func(x), (lambda _: write(Just(x), stream)))), stream)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapM_)  #308 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #318 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def contramapMaybe(  #318 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_27], Maybe[_coconut_typevar_B_9]],  #319 (line in Coconut source)
    stream: OutputStream[_coconut_typevar_B_9]  #320 (line in Coconut source)
    ) -> IO[OutputStream[_coconut_typevar_A_27]]:  #321 (line in Coconut source)
    """
    contramapMaybe :: (a -> Maybe b) -> OutputStream b -> IO (OutputStream a)
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(_written)((lambda x: (_for_each)(lambda y: write(Just(y), stream), func(x))), stream)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapMaybe)  #318 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #328 (line in Coconut source)

@_coconut_tco  #331 (line in Coconut source)
def filterOutput(pred: _coconut.typing.Callable[[_coconut_typevar_A_28], bool], stream: OutputStream[_coconut_typevar_A_28]) -> IO[OutputStream[_coconut_typevar_A_28]]:  #328 (line in Coconut source)
    """
    filterOutput :: (a -> Bool) -> OutputStream a -> IO (OutputStream a)
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(filterOutputM)((lambda x: IO(lambda: pred(x))), stream)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterOutput)  #328 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def filterOutputM(  #335 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut_typevar_A_29], IO[bool]],  #336 (line in Coconut source)
    stream: OutputStream[_coconut_typevar_A_29]  #337 (line in Coconut source)
    ) -> IO[OutputStream[_coconut_typevar_A_29]]:  #338 (line in Coconut source)
    """
    filterOutputM :: (a -> IO Bool) -> OutputStream a -> IO (OutputStream a)
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(_written)((lambda x: (bind)(pred(x), _coconut_complex_partial(when, {1: write(Just(x), stream)}, 2, ()))), stream)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterOutputM)  #335 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def intersperse(sep: _coconut_typevar_A_30, stream: OutputStream[_coconut_typevar_A_30]) -> IO[OutputStream[_coconut_typevar_A_30]]:  #345 (line in Coconut source)
    """
    intersperse :: a -> OutputStream a -> IO (OutputStream a)
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(False).__bind__)(lambda started: _written(  #349 (line in Coconut source)
        (lambda x: (  #350 (line in Coconut source)
            atomicModifyIORef(started, lambda was: (True, was)).__bind__(  #351 (line in Coconut source)
                _coconut_complex_partial(when, {1: write(Just(sep), stream)}, 2, ())  #352 (line in Coconut source)
            ).__bind__(lambda _: write(Just(x), stream)))),  #353 (line in Coconut source)
        stream))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #345 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #359 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def give(n: int, stream: OutputStream[_coconut_typevar_A_31]) -> IO[OutputStream[_coconut_typevar_A_31]]:  #359 (line in Coconut source)
    """
    give :: Int64 -> OutputStream a -> IO (OutputStream a)
    -- writes the first n values, and ignores the rest. (It doesn't end the
    --  stream, so more can be written to it afterwards.)
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(n).__bind__)(lambda ref: makeOutputStream(_coconut_lambda_partial(_for_each,  #365 (line in Coconut source)
        lambda x: _count_down(ref).__bind__(lambda k: when(k > 0, write(Just(x), stream))))))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(give)  #359 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #370 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def ignore(n: int, stream: OutputStream[_coconut_typevar_A_32]) -> IO[OutputStream[_coconut_typevar_A_32]]:  #370 (line in Coconut source)
    """
    ignore :: Int64 -> OutputStream a -> IO (OutputStream a)
    -- ignores the first n values. (It doesn't end the stream either.)
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(n).__bind__)(lambda ref: makeOutputStream(_coconut_lambda_partial(_for_each,  #375 (line in Coconut source)
        lambda x: _count_down(ref).__bind__(lambda k: when(k <= 0, write(Just(x), stream))))))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignore)  #370 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def _count_down(ref: IORef[int]) -> IO[int]:  #380 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef)(ref, lambda k: (k - 1, k))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count_down)  #380 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #383 (line in Coconut source)

@_coconut_tco  #387 (line in Coconut source)
def ignoreEof(stream: OutputStream[_coconut_typevar_A_33]) -> IO[OutputStream[_coconut_typevar_A_33]]:  #383 (line in Coconut source)
    """
    ignoreEof :: OutputStream a -> IO (OutputStream a)
    -- a stream whose end doesn't end the other one
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: OutputStream(lambda x: _done if x == nothing else write(x, stream)))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreEof)  #383 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #391 (line in Coconut source)

@_coconut_tco  #395 (line in Coconut source)
def atEndOfInput(action: IO[T.Any], stream: InputStream[_coconut_typevar_A_34]) -> IO[InputStream[_coconut_typevar_A_34]]:  #391 (line in Coconut source)
    """
    atEndOfInput :: IO b -> InputStream a -> IO (InputStream a)
    -- runs action each time that the end is read
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: InputStream(  #396 (line in Coconut source)
        _reading(stream, action.__fmap__(const(nothing)), _coconut_base_compose(Just, (pure, 0, False))),  #397 (line in Coconut source)
        _coconut_complex_partial(unRead, {1: stream}, 2, ())))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atEndOfInput)  #391 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #402 (line in Coconut source)

@_coconut_tco  #405 (line in Coconut source)
def atEndOfOutput(action: IO[T.Any], stream: OutputStream[_coconut_typevar_A_35]) -> IO[OutputStream[_coconut_typevar_A_35]]:  #402 (line in Coconut source)
    """
    atEndOfOutput :: IO b -> OutputStream a -> IO (OutputStream a)
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(makeOutputStream)(lambda x: write(x, stream).__bind__(  #406 (line in Coconut source)
        lambda _: when(x == nothing, action.__fmap__(const(())))))  #407 (line in Coconut source)


# Several streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atEndOfOutput)  #402 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #414 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #420 (line in Coconut source)
def zip(  #414 (line in Coconut source)
    first: InputStream[_coconut_typevar_A_36],  #415 (line in Coconut source)
    second: InputStream[_coconut_typevar_B_10]  #416 (line in Coconut source)
    ) -> IO[InputStream[(_coconut.typing.Tuple[_coconut_typevar_A_36, _coconut_typevar_B_10])]]:  #417 (line in Coconut source)
    """
    zip :: InputStream a -> InputStream b -> IO (InputStream (a, b))
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(zipWithM)((lambda a, b: IO(lambda: (a, b))), first, second)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #414 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #424 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #424 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #424 (line in Coconut source)

@_coconut_tco  #431 (line in Coconut source)
def zipWith(  #424 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_37, _coconut_typevar_B_11], _coconut_typevar_C_0],  #425 (line in Coconut source)
    first: InputStream[_coconut_typevar_A_37],  #426 (line in Coconut source)
    second: InputStream[_coconut_typevar_B_11]  #427 (line in Coconut source)
    ) -> IO[InputStream[_coconut_typevar_C_0]]:  #428 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> InputStream a -> InputStream b -> IO (InputStream c)
    """  #431 (line in Coconut source)
    return _coconut_tail_call_of(zipWithM)((lambda a, b: IO(lambda: func(a, b))), first, second)  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #424 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #435 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #435 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #435 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def zipWithM(  #435 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_38, _coconut_typevar_B_12], IO[_coconut_typevar_C_1]],  #436 (line in Coconut source)
    first: InputStream[_coconut_typevar_A_38],  #437 (line in Coconut source)
    second: InputStream[_coconut_typevar_B_12]  #438 (line in Coconut source)
    ) -> IO[InputStream[_coconut_typevar_C_1]]:  #439 (line in Coconut source)
    """
    zipWithM :: (a -> b -> IO c) -> InputStream a -> InputStream b -> IO (InputStream c)
    -- if the second ends first, what was read from the first is put back
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(makeInputStream)(_reading(first, IO(lambda: nothing), lambda a: _reading(  #444 (line in Coconut source)
        second,  #445 (line in Coconut source)
        unRead(a, first).__bind__(lambda _: pure(nothing)),  #446 (line in Coconut source)
        lambda b: func(a, b).__fmap__(Just))))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithM)  #435 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #451 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #451 (line in Coconut source)

@_coconut_tco  #455 (line in Coconut source)
def unzip(stream: InputStream[(_coconut.typing.Tuple[_coconut_typevar_A_39, _coconut_typevar_B_13])]) -> IO[(_coconut.typing.Tuple[InputStream[_coconut_typevar_A_39], InputStream[_coconut_typevar_B_13]])]:  #451 (line in Coconut source)
    """
    unzip :: InputStream (a, b) -> IO (InputStream a, InputStream b)
    -- which can be read at different speeds, by different threads
    """  #455 (line in Coconut source)

    @_coconut_tco  #457 (line in Coconut source)
    def side(state: MVar[T.Any], i: int) -> IO[Maybe[T.Any]]:  #457 (line in Coconut source)
        return _coconut_tail_call_of(modifyMVar)(state, lambda waiting: (  #458 (line in Coconut source)
            IO(lambda: (_with(waiting, i, waiting[i][1:]), Just(waiting[i][0]))) if waiting[i]  #459 (line in Coconut source)
            else _reading(  #460 (line in Coconut source)
                stream,  #461 (line in Coconut source)
                IO(lambda: (waiting, nothing)),  #462 (line in Coconut source)
                lambda pair: IO(lambda: (  #463 (line in Coconut source)
                    _with(waiting, 1 - i, (*waiting[1 - i], pair[1 - i])), Just(pair[i]))))))  #464 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(side, None, lambda: {"MVar": lambda: MVar, "T": lambda: T, "int": lambda: int, "IO": lambda: IO, "Maybe": lambda: Maybe})  #457 (line in Coconut source)


    return _coconut_tail_call_of(newMVar(((), ())).__bind__)(lambda state: (  #469 (line in Coconut source)
        makeInputStream(side(state, 0)).__bind__(  #470 (line in Coconut source)
            lambda one: makeInputStream(side(state, 1)).__fmap__(lambda two: (one, two)))))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #451 (line in Coconut source)


def _with(pair: T.Any, i: int, new: T.Any) -> T.Any:  #476 (line in Coconut source)
    return (new, pair[1]) if i == 0 else (pair[0], new)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #476 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #480 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #480 (line in Coconut source)

@_coconut_tco  #486 (line in Coconut source)
def contraunzip(  #480 (line in Coconut source)
    first: OutputStream[_coconut_typevar_A_40],  #481 (line in Coconut source)
    second: OutputStream[_coconut_typevar_B_14]  #482 (line in Coconut source)
    ) -> IO[OutputStream[(_coconut.typing.Tuple[_coconut_typevar_A_40, _coconut_typevar_B_14])]]:  #483 (line in Coconut source)
    """
    contraunzip :: OutputStream a -> OutputStream b -> IO (OutputStream (a, b))
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(makeOutputStream)(lambda x: write(x.__fmap__(_coconut.operator.itemgetter((0))), first).__bind__(  #487 (line in Coconut source)
        lambda _: write(x.__fmap__(_coconut.operator.itemgetter((1))), second)))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contraunzip)  #480 (line in Coconut source)


__all__ = [  #492 (line in Coconut source)
    "inputFoldM",  #493 (line in Coconut source)
    "outputFoldM",  #494 (line in Coconut source)
    "fold",  #495 (line in Coconut source)
    "foldM",  #496 (line in Coconut source)
    "fold_",  #497 (line in Coconut source)
    "foldM_",  #498 (line in Coconut source)
    "any",  #499 (line in Coconut source)
    "all",  #500 (line in Coconut source)
    "maximum",  #501 (line in Coconut source)
    "minimum",  #502 (line in Coconut source)
    "unfoldM",  #503 (line in Coconut source)
    "map",  #504 (line in Coconut source)
    "mapM",  #505 (line in Coconut source)
    "mapM_",  #506 (line in Coconut source)
    "mapMaybe",  #507 (line in Coconut source)
    "contramap",  #508 (line in Coconut source)
    "contramapM",  #509 (line in Coconut source)
    "contramapM_",  #510 (line in Coconut source)
    "contramapMaybe",  #511 (line in Coconut source)
    "filter",  #512 (line in Coconut source)
    "filterM",  #513 (line in Coconut source)
    "filterOutput",  #514 (line in Coconut source)
    "filterOutputM",  #515 (line in Coconut source)
    "give",  #516 (line in Coconut source)
    "take",  #517 (line in Coconut source)
    "drop",  #518 (line in Coconut source)
    "ignore",  #519 (line in Coconut source)
    "zip",  #520 (line in Coconut source)
    "zipWith",  #521 (line in Coconut source)
    "zipWithM",  #522 (line in Coconut source)
    "unzip",  #523 (line in Coconut source)
    "contraunzip",  #524 (line in Coconut source)
    "intersperse",  #525 (line in Coconut source)
    "skipToEof",  #526 (line in Coconut source)
    "ignoreEof",  #527 (line in Coconut source)
    "atEndOfInput",  #528 (line in Coconut source)
    "atEndOfOutput"]  #529 (line in Coconut source)
