#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2d22a447

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/IO/Streams/List.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Streams.List (the io-streams package): streams from lists, and lists
from streams.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #12 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #12 (line in Coconut source)
from prelude.Data.IORef import newIORef  #12 (line in Coconut source)
from prelude.Data.IORef import readIORef  #12 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #12 (line in Coconut source)
from prelude.System.IO.Streams.Internal import InputStream  #19 (line in Coconut source)
from prelude.System.IO.Streams.Internal import OutputStream  #19 (line in Coconut source)
from prelude.System.IO.Streams.Internal import _reading  #19 (line in Coconut source)
from prelude.System.IO.Streams.Internal import connect  #19 (line in Coconut source)
from prelude.System.IO.Streams.Internal import makeInputStream  #19 (line in Coconut source)
from prelude.System.IO.Streams.Internal import makeOutputStream  #19 (line in Coconut source)
from prelude.System.IO.Streams.Internal import write  #19 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> IO[InputStream[_coconut_typevar_A_0]]:  #30 (line in Coconut source)
    """
    fromList :: [c] -> IO (InputStream c)
    -- (of anything that can be iterated over)
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: iter(xs)).__bind__)(lambda it: makeInputStream(IO(lambda: _next(it))))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #30 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def _next(it: T.Iterator[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #38 (line in Coconut source)
    if (xs := tuple(_coconut_iter_getitem(it, _coconut.slice(None, 1)))):  #39 (line in Coconut source)
        return _coconut_tail_call_of(Just)(xs[0])  #39 (line in Coconut source)
    return nothing  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #38 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def listOutputStream() -> IO[(_coconut.typing.Tuple[OutputStream[T.Any], IO[T.List[T.Any]]])]:  #43 (line in Coconut source)
    """
    listOutputStream :: IO (OutputStream c, IO [c])
    -- a stream, and an action that gives what's been written to it since the
    --  last time
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(_empty).__bind__)(lambda ref: (  #49 (line in Coconut source)
        makeOutputStream(_coconut_lambda_partial(mapM_, lambda x: modifyIORef(ref, (lambda xs: (x, xs))))).__fmap__(  #50 (line in Coconut source)
            lambda stream: (stream, atomicModifyIORef(ref, lambda xs: (None, _reversed(xs)))))))  #51 (line in Coconut source)


# What's been written, last first: (x, rest), or None.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOutputStream)  #43 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    _Written = _coconut.TypeAliasType("_Written", '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Written])]')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    _Written = _coconut_type_alias('_Written', '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Written])]', _coconut.globals())  #57 (line in Coconut source)


_empty: _Written = None  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


def _reversed(xs: _Written) -> T.List[T.Any]:  #62 (line in Coconut source)
    return list(unfold(ident, xs))[::-1]  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed)  #62 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def toList(stream: InputStream[_coconut_typevar_A_2]) -> IO[T.List[_coconut_typevar_A_2]]:  #65 (line in Coconut source)
    """
    toList :: InputStream a -> IO [a]
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(outputToList)(_coconut_partial(connect, stream))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def outputToList(func: _coconut.typing.Callable[[OutputStream[T.Any]], IO[T.Any]]) -> IO[T.List[T.Any]]:  #72 (line in Coconut source)
    """
    outputToList :: (OutputStream a -> IO b) -> IO [a]
    -- everything that func's action writes
    """  #76 (line in Coconut source)
    if TYPE_CHECKING:  #77 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((bind)(func(stream), (lambda _: written))) for [stream, written] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #78 (line in Coconut source)
    else:  #77 (line in Coconut source)
        @_coconut_tco  #77 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #77 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut.unmatched  #77 (line in Coconut source)
                _coconut_match_set_name_written = _coconut.unmatched  #77 (line in Coconut source)
                stream = _coconut.unmatched  #78 (line in Coconut source)
                written = _coconut.unmatched  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #77 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stream, written))', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #77 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #77 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stream, written))', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)
            _coconut_match_set_name_stream = _coconut_match_temp_0[0]  #77 (line in Coconut source)
            _coconut_match_set_name_written = _coconut_match_temp_0[1]  #77 (line in Coconut source)
            if _coconut_match_kwargs:  #77 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stream, written))', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)
            stream = _coconut_match_set_name_stream  #77 (line in Coconut source)
            written = _coconut_match_set_name_written  #77 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #77 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((stream, written))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #77 (line in Coconut source)
            return _coconut_tail_call_of((bind))(func(stream), (lambda _: written))  #78 (line in Coconut source)

    return _coconut_tail_call_of(listOutputStream().__bind__)(  #77 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((bind)(func(stream), (lambda _: written))) for [stream, written] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputToList)  #72 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def writeList(xs: _coconut.typing.Iterable[_coconut_typevar_A_3], stream: OutputStream[_coconut_typevar_A_3]) -> IO[Unit]:  #82 (line in Coconut source)
    """
    writeList :: [a] -> OutputStream a -> IO ()
    -- (without ending the stream)
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: ()).__bind__)(lambda _: mapM_((lambda x: write(Just(x), stream)), xs))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeList)  #82 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def chunkList(n: int, stream: InputStream[_coconut_typevar_A_4]) -> IO[InputStream[T.List[_coconut_typevar_A_4]]]:  #90 (line in Coconut source)
    """
    chunkList :: Int -> InputStream a -> IO (InputStream [a])
    -- lists of n values, but for the last
    """  #94 (line in Coconut source)
    if n <= 0:  #97 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"chunkList: bad size: {n}")  #96 (line in Coconut source)
    return _coconut_tail_call_of(chunkListWith)(lambda _, k: k >= n, stream)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunkList)  #90 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def chunkListWith(  #102 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut_typevar_A_5, int], bool],  #103 (line in Coconut source)
    stream: InputStream[_coconut_typevar_A_5]  #104 (line in Coconut source)
    ) -> IO[InputStream[T.List[_coconut_typevar_A_5]]]:  #105 (line in Coconut source)
    """
    chunkListWith :: (a -> Int -> Bool) -> InputStream a -> IO (InputStream [a])
    -- lists that end once pred(their last value, their length) is true
    """  #109 (line in Coconut source)

    @_coconut_tco  #111 (line in Coconut source)
    def go(k: int, xs: T.Any) -> IO[Maybe[T.List[_coconut_typevar_A_5]]]:  #111 (line in Coconut source)
        return _coconut_tail_call_of(_reading)(  #111 (line in Coconut source)
            stream,  #112 (line in Coconut source)
            IO(lambda: Just(_reversed(xs)) if k else nothing),  #113 (line in Coconut source)
            lambda x: IO(lambda: Just(_reversed((x, xs)))) if pred(x, k + 1) else go(  #114 (line in Coconut source)
                k + 1, (x, xs)))  #115 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"int": lambda: int, "T": lambda: T, "IO": lambda: IO, "Maybe": lambda: Maybe, "_coconut_typevar_A_5": lambda: _coconut_typevar_A_5})  #111 (line in Coconut source)


    return _coconut_tail_call_of(makeInputStream)(go(0, None))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunkListWith)  #102 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def concatLists(stream: InputStream[_coconut.typing.Sequence[_coconut_typevar_A_6]]) -> IO[InputStream[_coconut_typevar_A_6]]:  #122 (line in Coconut source)
    """
    concatLists :: InputStream [a] -> IO (InputStream a)
    """  #125 (line in Coconut source)

    @_coconut_tco  #127 (line in Coconut source)
    def go(ref: T.Any) -> IO[Maybe[_coconut_typevar_A_6]]:  #127 (line in Coconut source)
        return _coconut_tail_call_of(readIORef(ref).__bind__(lambda it: IO(lambda: _next(it))).__bind__)(lambda x: pure(x) if x != nothing else _reading(  #128 (line in Coconut source)
            stream,  #129 (line in Coconut source)
            IO(lambda: nothing),  #130 (line in Coconut source)
            lambda xs: writeIORef(ref, iter(xs)).__bind__(lambda _: go(ref))))  #131 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"T": lambda: T, "IO": lambda: IO, "Maybe": lambda: Maybe, "_coconut_typevar_A_6": lambda: _coconut_typevar_A_6})  #127 (line in Coconut source)


    return _coconut_tail_call_of(newIORef(iter(())).__bind__)(lambda ref: makeInputStream(go(ref)))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatLists)  #122 (line in Coconut source)


__all__ = [  #137 (line in Coconut source)
    "fromList",  #138 (line in Coconut source)
    "toList",  #139 (line in Coconut source)
    "outputToList",  #140 (line in Coconut source)
    "writeList",  #141 (line in Coconut source)
    "chunkList",  #142 (line in Coconut source)
    "chunkListWith",  #143 (line in Coconut source)
    "concatLists",  #144 (line in Coconut source)
    "listOutputStream"]  #145 (line in Coconut source)
