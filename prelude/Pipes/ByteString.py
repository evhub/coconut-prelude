#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xce49c41d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Pipes/ByteString.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.ByteString (the pipes-bytestring package): bytes that come in pieces, as
producers of bytes. It's as Pipes.Text, but for ints, and with input and output:

    import prelude.Pipes.ByteString as PB

    runEffect(PB.stdin >-> PB.take(1000) >-> PB.stdout)

    PB.length(PB.fromHandle(handle))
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import liftIO  #14 (line in Coconut source)
from prelude.base.classes import seqM  #14 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Control.Lens.Lens import Lens  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import FreeT  #17 (line in Coconut source)
import prelude.Data.ByteString as _B  #18 (line in Coconut source)
from prelude.Pipes import Consumer  #19 (line in Coconut source)
from prelude.Pipes import Pipe  #19 (line in Coconut source)
from prelude.Pipes import Producer  #19 (line in Coconut source)
from prelude.Pipes import Proxy  #19 (line in Coconut source)
from prelude.Pipes import connect  #19 (line in Coconut source)
from prelude.Pipes import respond  #19 (line in Coconut source)
from prelude.Pipes import yield_  #19 (line in Coconut source)
from prelude.Pipes import _Action  #19 (line in Coconut source)
from prelude.Pipes import _Return  #19 (line in Coconut source)
from prelude.Pipes.Group import concats  #22 (line in Coconut source)
from prelude.Pipes.Group import intercalates  #22 (line in Coconut source)
from prelude.Pipes.Parse import Parser  #23 (line in Coconut source)
import prelude.Pipes.Prelude as P  #24 (line in Coconut source)
import prelude.System.IO as IO  #25 (line in Coconut source)
from prelude.base.chunks import break_  #26 (line in Coconut source)
from prelude.base.chunks import breakOn  #26 (line in Coconut source)
from prelude.base.chunks import chunksOf  #26 (line in Coconut source)
from prelude.base.chunks import chunksOf_  #26 (line in Coconut source)
from prelude.base.chunks import concatMap  #26 (line in Coconut source)
from prelude.base.chunks import drop  #26 (line in Coconut source)
from prelude.base.chunks import dropWhile  #26 (line in Coconut source)
from prelude.base.chunks import elem  #26 (line in Coconut source)
from prelude.base.chunks import find  #26 (line in Coconut source)
from prelude.base.chunks import group  #26 (line in Coconut source)
from prelude.base.chunks import groupBy  #26 (line in Coconut source)
from prelude.base.chunks import groups  #26 (line in Coconut source)
from prelude.base.chunks import groupsBy  #26 (line in Coconut source)
from prelude.base.chunks import head  #26 (line in Coconut source)
from prelude.base.chunks import index  #26 (line in Coconut source)
from prelude.base.chunks import intersperse  #26 (line in Coconut source)
from prelude.base.chunks import last  #26 (line in Coconut source)
from prelude.base.chunks import length  #26 (line in Coconut source)
from prelude.base.chunks import line  #26 (line in Coconut source)
from prelude.base.chunks import maximum  #26 (line in Coconut source)
from prelude.base.chunks import minimum  #26 (line in Coconut source)
from prelude.base.chunks import notElem  #26 (line in Coconut source)
from prelude.base.chunks import null  #26 (line in Coconut source)
from prelude.base.chunks import pack  #26 (line in Coconut source)
from prelude.base.chunks import span  #26 (line in Coconut source)
from prelude.base.chunks import splitAt  #26 (line in Coconut source)
from prelude.base.chunks import splitOn  #26 (line in Coconut source)
from prelude.base.chunks import splits  #26 (line in Coconut source)
from prelude.base.chunks import splitsWith  #26 (line in Coconut source)
from prelude.base.chunks import take  #26 (line in Coconut source)
from prelude.base.chunks import takeWhile  #26 (line in Coconut source)
from prelude.base.chunks import unpack  #26 (line in Coconut source)
from prelude.base.chunks import word  #26 (line in Coconut source)
from prelude.base.chunks import words  #26 (line in Coconut source)
from prelude.base.chunks import map  #26 (line in Coconut source)
from prelude.base.chunks import filter  #26 (line in Coconut source)
from prelude.base.chunks import any  #26 (line in Coconut source)
from prelude.base.chunks import all  #26 (line in Coconut source)
from prelude.base.chunks import scan  #26 (line in Coconut source)
from prelude.base.chunks import count  #26 (line in Coconut source)
from prelude.base.chunks import lines_and_unlines  #26 (line in Coconut source)
from prelude.base.chunks import until_empty  #26 (line in Coconut source)
from prelude.base.chunks import while_read  #26 (line in Coconut source)
from prelude.base.chunks import fold_elems as foldBytes  #26 (line in Coconut source)
from prelude.base.chunks import next_elem as nextByte  #26 (line in Coconut source)
from prelude.base.chunks import draw_elem as drawByte  #26 (line in Coconut source)
from prelude.base.chunks import undraw_elem as unDrawByte  #26 (line in Coconut source)
from prelude.base.chunks import peek_elem as peekByte  #26 (line in Coconut source)
from prelude.base.chunks import is_end_of_elems as isEndOfBytes  #26 (line in Coconut source)


# Producers:


@_coconut_tco  #82 (line in Coconut source)
def fromLazy(bs: bytes) -> Producer[bytes, Unit]:  #82 (line in Coconut source)
    """
    fromLazy :: Monad m => BL.ByteString -> Producer' ByteString m ()
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(yield_)(bs)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLazy)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def hGetSome(size: int, handle: IO.Handle) -> Producer[bytes, Unit]:  #89 (line in Coconut source)
    """
    hGetSome :: MonadIO m => Int -> Handle -> Producer' ByteString m ()
    -- pieces of up to size bytes, as soon as there are any
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(until_empty)(_B.hGetSome(handle, size))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetSome)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def hGetNonBlocking(size: int, handle: IO.Handle) -> Producer[bytes, Unit]:  #97 (line in Coconut source)
    """
    hGetNonBlocking :: MonadIO m => Int -> Handle -> Producer' ByteString m ()
    -- pieces of up to size bytes, without waiting for any. They can be empty
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(liftIO(IO.hIsEOF(handle))), (lambda ended: (  #102 (line in Coconut source)
        _Return(()) if ended  #103 (line in Coconut source)
        else (bind)(_Action(liftIO(_B.hGetNonBlocking(handle, size))),  #104 (line in Coconut source)
            (lambda bs: (bind)(yield_(bs), (lambda _: hGetNonBlocking(size, handle))))))))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetNonBlocking)  #97 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def hGet(size: int, handle: IO.Handle) -> Producer[bytes, Unit]:  #110 (line in Coconut source)
    """
    hGet :: MonadIO m => Int -> Handle -> Producer' ByteString m ()
    -- pieces of size bytes, except perhaps for the last
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(until_empty)(_B.hGet(handle, size))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGet)  #110 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def hGetRange(offset: int, size: int, handle: IO.Handle) -> Producer[bytes, Unit]:  #118 (line in Coconut source)
    """
    hGetRange :: MonadIO m => Int -> Int -> Handle -> Producer' ByteString m ()
    -- hGet, from an offset on
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_Action(liftIO(IO.hSeek(handle, IO.AbsoluteSeek(), offset))), hGet(  #123 (line in Coconut source)
        size, handle))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetRange)  #118 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _serve(read: _coconut.typing.Callable[[int], T.Any], size: int) -> Proxy[T.Any, bytes, Unit]:  #128 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(liftIO(read(size))),  #129 (line in Coconut source)
        (lambda bs: (bind)(respond(bs), _coconut_partial(_serve, read)) if bs else _Return(())))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serve)  #128 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def hGetSomeN(handle: IO.Handle, size: int) -> Proxy[T.Any, bytes, Unit]:  #134 (line in Coconut source)
    """
    hGetSomeN :: MonadIO m => Handle -> Int -> Server' Int ByteString m ()
    -- hGetSome, where each request says how many bytes to read
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_serve)(_coconut_partial(_B.hGetSome, handle), size)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetSomeN)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def hGetN(handle: IO.Handle, size: int) -> Proxy[T.Any, bytes, Unit]:  #142 (line in Coconut source)
    """
    hGetN :: MonadIO m => Handle -> Int -> Server' Int ByteString m ()
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_serve)(_coconut_partial(_B.hGet, handle), size)  #146 (line in Coconut source)


#: fromHandle :: MonadIO m => Handle -> Producer' ByteString m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetN)  #142 (line in Coconut source)


fromHandle: _coconut.typing.Callable[[IO.Handle], Producer[bytes, Unit]] = _coconut_partial(hGetSome, 32752)  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)

#: stdin :: MonadIO m => Producer' ByteString m ()
stdin: Producer[bytes, Unit] = (bind)(_Return(()), (lambda _: fromHandle(IO.stdin)))  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)


# Consumers:


#: stdout :: MonadIO m => Consumer' ByteString m ()
#: -- until nothing reads what's written any more
stdout: Consumer[bytes, Unit] = while_read(_B.putStr)  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def toHandle(handle: IO.Handle) -> Consumer[bytes, T.Never]:  #164 (line in Coconut source)
    """
    toHandle :: MonadIO m => Handle -> Consumer' ByteString m r
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(P.mapM_)(lambda bs: liftIO(_B.hPut(handle, bs)))  #168 (line in Coconut source)


# Pipes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHandle)  #164 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def elemIndices(x: int) -> Pipe[bytes, int, T.Never]:  #174 (line in Coconut source)
    """
    elemIndices :: (Monad m, Num n) => Word8 -> Pipe ByteString n m r
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[int], T.Any]) -> Pipe[bytes, int, T.Never]:  #181 (line in Coconut source)
    """
    findIndices :: (Monad m, Num n) => (Word8 -> Bool) -> Pipe ByteString n m r
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(connect)(P.mapFoldable(ident), P.findIndices(pred))  #185 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #181 (line in Coconut source)


def toLazy(p: Producer[bytes, T.Any]) -> bytes:  #191 (line in Coconut source)
    """
    toLazy :: Producer ByteString Identity () -> BL.ByteString
    """  #194 (line in Coconut source)
    return b"".join(P.toList(p))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLazy)  #191 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def toLazyM(p: Producer[bytes, T.Any]) -> T.Any:  #198 (line in Coconut source)
    """
    toLazyM :: Monad m => Producer ByteString m () -> m BL.ByteString
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(b"".join, P.toListM(p))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLazyM)  #198 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def toLazyM_(p: Producer[bytes, T.Any]) -> T.Any:  #205 (line in Coconut source)
    """
    toLazyM' :: Monad m => Producer ByteString m a -> m (BL.ByteString, a)
    """  #208 (line in Coconut source)
    if TYPE_CHECKING:  #209 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((b"".join(pieces), r)) for [pieces, r] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #209 (line in Coconut source)
    else:  #209 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #209 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_set_name_pieces = _coconut.unmatched  #209 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #209 (line in Coconut source)
                pieces = _coconut.unmatched  #209 (line in Coconut source)
                r = _coconut.unmatched  #209 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #209 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((pieces, r))', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #209 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #209 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((pieces, r))', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
            _coconut_match_set_name_pieces = _coconut_match_temp_0[0]  #209 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_0[1]  #209 (line in Coconut source)
            if _coconut_match_kwargs:  #209 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((pieces, r))', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
            pieces = _coconut_match_set_name_pieces  #209 (line in Coconut source)
            r = _coconut_match_set_name_r  #209 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #209 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((pieces, r))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
            return (b"".join(pieces), r)  #209 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((b"".join(pieces), r)) for [pieces, r] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), P.toListM_(p))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLazyM_)  #205 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def elemIndex(x: int, p: Producer[bytes, T.Any]) -> T.Any:  #212 (line in Coconut source)
    """
    elemIndex :: (Monad m, Num n) => Word8 -> Producer ByteString m () -> m (Maybe n)
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), p)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[int], T.Any], p: Producer[bytes, T.Any]) -> T.Any:  #219 (line in Coconut source)
    """
    findIndex :: (Monad m, Num n) => (Word8 -> Bool) -> Producer ByteString m () -> m (Maybe n)
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(P.head)(connect(p, findIndices(pred)))  #223 (line in Coconut source)


# Lines and words:


#: lines :: Monad m => Lens' (Producer ByteString m x) (FreeT (Producer ByteString m) m x)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #219 (line in Coconut source)


lines: Lens  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)
#: unlines :: Monad m => Lens' (FreeT (Producer ByteString m) m x) (Producer ByteString m x)
unlines: Lens  #232 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)
lines, unlines = lines_and_unlines(b"\n")  #233 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def unwords(found: FreeT) -> Producer[bytes, T.Any]:  #236 (line in Coconut source)
    """
    unwords :: Monad m => FreeT (Producer ByteString m) m x -> Producer ByteString m x
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(intercalates)(yield_(b" "), found)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwords)  #236 (line in Coconut source)


__all__ = [  #243 (line in Coconut source)
    "take",  #244 (line in Coconut source)
    "takeWhile",  #245 (line in Coconut source)
    "head",  #246 (line in Coconut source)
    "last",  #247 (line in Coconut source)
    "null",  #248 (line in Coconut source)
    "length",  #249 (line in Coconut source)
    "maximum",  #250 (line in Coconut source)
    "minimum",  #251 (line in Coconut source)
    "find",  #252 (line in Coconut source)
    "index",  #253 (line in Coconut source)
    "splitAt",  #254 (line in Coconut source)
    "span",  #255 (line in Coconut source)
    "break_",  #256 (line in Coconut source)
    "breakOn",  #257 (line in Coconut source)
    "groupBy",  #258 (line in Coconut source)
    "group",  #259 (line in Coconut source)
    "word",  #260 (line in Coconut source)
    "line",  #261 (line in Coconut source)
    "drop",  #262 (line in Coconut source)
    "dropWhile",  #263 (line in Coconut source)
    "intersperse",  #264 (line in Coconut source)
    "pack",  #265 (line in Coconut source)
    "unpack",  #266 (line in Coconut source)
    "chunksOf",  #267 (line in Coconut source)
    "chunksOf_",  #268 (line in Coconut source)
    "splitsWith",  #269 (line in Coconut source)
    "splits",  #270 (line in Coconut source)
    "splitOn",  #271 (line in Coconut source)
    "groupsBy",  #272 (line in Coconut source)
    "groups",  #273 (line in Coconut source)
    "concatMap",  #274 (line in Coconut source)
    "elem",  #275 (line in Coconut source)
    "notElem",  #276 (line in Coconut source)
    "words",  #277 (line in Coconut source)
    "map",  #278 (line in Coconut source)
    "filter",  #279 (line in Coconut source)
    "any",  #280 (line in Coconut source)
    "all",  #281 (line in Coconut source)
    "scan",  #282 (line in Coconut source)
    "count",  #283 (line in Coconut source)
    "fromLazy",  #284 (line in Coconut source)
    "stdin",  #285 (line in Coconut source)
    "fromHandle",  #286 (line in Coconut source)
    "hGetSome",  #287 (line in Coconut source)
    "hGetNonBlocking",  #288 (line in Coconut source)
    "hGet",  #289 (line in Coconut source)
    "hGetRange",  #290 (line in Coconut source)
    "hGetSomeN",  #291 (line in Coconut source)
    "hGetN",  #292 (line in Coconut source)
    "stdout",  #293 (line in Coconut source)
    "toHandle",  #294 (line in Coconut source)
    "elemIndices",  #295 (line in Coconut source)
    "findIndices",  #296 (line in Coconut source)
    "toLazy",  #297 (line in Coconut source)
    "toLazyM",  #298 (line in Coconut source)
    "toLazyM_",  #299 (line in Coconut source)
    "foldBytes",  #300 (line in Coconut source)
    "elemIndex",  #301 (line in Coconut source)
    "findIndex",  #302 (line in Coconut source)
    "nextByte",  #303 (line in Coconut source)
    "drawByte",  #304 (line in Coconut source)
    "unDrawByte",  #305 (line in Coconut source)
    "peekByte",  #306 (line in Coconut source)
    "isEndOfBytes",  #307 (line in Coconut source)
    "lines",  #308 (line in Coconut source)
    "unlines",  #309 (line in Coconut source)
    "unwords",  #310 (line in Coconut source)
    "intercalates",  #311 (line in Coconut source)
    "concats",  #312 (line in Coconut source)
    "FreeT",  #313 (line in Coconut source)
    "Parser"]  #314 (line in Coconut source)
