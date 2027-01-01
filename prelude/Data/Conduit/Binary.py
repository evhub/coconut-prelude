#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc5b4e7ac

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Conduit/Binary.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Conduit.Binary (from the conduit-extra package): streams of bytes. Import
it qualified: as in Data.Conduit.List, take is a sink that returns what it
takes, and isolate passes it on.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

import prelude.Data.ByteString as _B  #9 (line in Coconut source)
import prelude.Data.Conduit.Combinators as _C  #10 (line in Coconut source)
import prelude.System.IO as _IO  #11 (line in Coconut source)
from prelude.base.classes import asTypeOf  #12 (line in Coconut source)
from prelude.base.classes import liftIO  #12 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import allocate  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import release  #14 (line in Coconut source)
from prelude.Data.Conduit import Conduit  #15 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #15 (line in Coconut source)
from prelude.Data.Conduit import Sink  #15 (line in Coconut source)
from prelude.Data.Conduit import Source  #15 (line in Coconut source)
from prelude.Data.Conduit import awaitForever  #15 (line in Coconut source)
from prelude.Data.Conduit import bracketP  #15 (line in Coconut source)
from prelude.Data.Conduit import fuse  #15 (line in Coconut source)
from prelude.Data.Conduit import _Action  #15 (line in Coconut source)
from prelude.Data.Conduit import _await_with  #15 (line in Coconut source)
from prelude.Data.Conduit import _done  #15 (line in Coconut source)
from prelude.Data.Conduit import _Return  #15 (line in Coconut source)
from prelude.Data.Conduit import _Then  #15 (line in Coconut source)
from prelude.Data.Conduit import _Under  #15 (line in Coconut source)
from prelude.Data.Conduit import _Yield  #15 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkFile  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkFileCautious  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkHandle  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkHandleBuilder  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkHandleFlush  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkIOHandle  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkSystemTempFile  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkTempFile  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceFile  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceHandle  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceHandleUnsafe  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceIOHandle  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import withSinkFile  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import withSinkFileBuilder  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import withSinkFileCautious  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import withSourceFile  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _chunkSize  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _discard  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _run  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _then  # NOQA (some are re-exported)  #31 (line in Coconut source)
from prelude.System.Directory import getTemporaryDirectory  #53 (line in Coconut source)

# These are the ones of Data.Conduit.Combinators that work on the elements of chunks:

sourceLbs = _C.sourceLazy  #57 (line in Coconut source)
head = _C.headE  #58 (line in Coconut source)
dropWhile = _C.dropWhileE  #59 (line in Coconut source)
drop = _C.dropE  #60 (line in Coconut source)
mapM_ = _C.mapM_E  #61 (line in Coconut source)
isolate = _C.takeE  #62 (line in Coconut source)
takeWhile = _C.takeWhileE  #63 (line in Coconut source)
lines = _C.linesUnboundedAscii  #64 (line in Coconut source)

#: sinkLbs :: Monad m => ConduitT ByteString o m LazyByteString
sinkLbs: Sink[bytes, bytes] = _C.sinkLazy.__fmap__(_coconut_complex_partial(asTypeOf, {1: b""}, 2, ()))  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def take(n: int) -> Sink[bytes, bytes]:  #70 (line in Coconut source)
    """
    take :: Monad m => Int -> ConduitT ByteString o m LazyByteString
    -- the next n bytes, or all of them if there are fewer
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(isolate(n), sinkLbs)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #70 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def sourceFileRange(path: str, offset: Maybe[int], most: Maybe[int]) -> Source[bytes]:  #78 (line in Coconut source)
    """
    sourceFileRange :: MonadResource m => FilePath -> Maybe Integer -> Maybe Integer -> ConduitT i ByteString m ()
    -- the part of a file that starts at offset, of count bytes at most
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(bracketP)(  #83 (line in Coconut source)
        _IO.openBinaryFile(path, _IO.ReadMode()),  #84 (line in Coconut source)
        _IO.hClose,  #85 (line in Coconut source)
        _coconut_complex_partial(sourceHandleRange, {1: offset, 2: most}, 3, ()))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceFileRange)  #78 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def sourceHandleRange(  #90 (line in Coconut source)
    handle: T.Any,  #91 (line in Coconut source)
    offset: Maybe[int],  #92 (line in Coconut source)
    most: Maybe[int]  #93 (line in Coconut source)
    ) -> Source[bytes]:  #94 (line in Coconut source)
    """
    sourceHandleRange :: MonadIO m => Handle -> Maybe Integer -> Maybe Integer -> ConduitT i ByteString m ()
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(sourceHandleRangeWithBuffer)(handle, offset, most, _chunkSize)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceHandleRange)  #90 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def sourceHandleRangeWithBuffer(  #101 (line in Coconut source)
    handle: T.Any,  #102 (line in Coconut source)
    offset: Maybe[int],  #103 (line in Coconut source)
    most: Maybe[int],  #104 (line in Coconut source)
    size: int  #105 (line in Coconut source)
    ) -> Source[bytes]:  #106 (line in Coconut source)
    """
    sourceHandleRangeWithBuffer :: MonadIO m => Handle -> Maybe Integer -> Maybe Integer -> Int -> ConduitT i ByteString m ()
    -- in chunks of size bytes at most
    """  #110 (line in Coconut source)
    _coconut_where_seek_0 = (  #112 (line in Coconut source)
        _Action(liftIO(_IO.hSeek(handle, _IO.AbsoluteSeek(), offset.x)))  #113 (line in Coconut source)
        if (isinstance)(offset, Just)  #114 (line in Coconut source)
        else _done)  #115 (line in Coconut source)

    @_coconut_tco  #118 (line in Coconut source)
    def _coconut_where_reading_0(left: float) -> ConduitT[T.Any, T.Any, T.Any]:  #118 (line in Coconut source)
        if left > 0:  #121 (line in Coconut source)
            return _coconut_tail_call_of(_run)(liftIO(_B.hGetSome(handle, int(min(left, size)))), lambda bs: (  #119 (line in Coconut source)
                _then(_Yield(bs), lambda: _coconut_where_reading_0(left - len(bs))) if bs else _done))  #120 (line in Coconut source)
        return _done  #121 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_reading_0, None, lambda: {"float": lambda: float, "ConduitT": lambda: ConduitT, "T": lambda: T})  #118 (line in Coconut source)


    return _coconut_tail_call_of(_then)(_coconut_where_seek_0, lambda: _coconut_where_reading_0(most.x if (isinstance)(most, Just) else float("inf")))  #111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceHandleRangeWithBuffer)  #101 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def conduitFile(path: str) -> Conduit[bytes, bytes]:  #124 (line in Coconut source)
    """
    conduitFile :: MonadResource m => FilePath -> ConduitT ByteString ByteString m ()
    -- passes everything on, and writes it to a file too
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(bracketP)(_IO.openBinaryFile(path, _IO.WriteMode()), _IO.hClose, conduitHandle)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conduitFile)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def conduitHandle(handle: T.Any) -> Conduit[bytes, bytes]:  #132 (line in Coconut source)
    """
    conduitHandle :: MonadIO m => Handle -> ConduitT ByteString ByteString m ()
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda bs: _then(_Action(liftIO(_B.hPut(handle, bs))), lambda: _Yield(bs)))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conduitHandle)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _caching(handle: T.Any, length: int) -> Sink[bytes, int]:  #139 (line in Coconut source)
    """Writes everything to handle, and counts it."""  #140 (line in Coconut source)
    if TYPE_CHECKING:  #142 (line in Coconut source)
        @_coconut_tco  #142 (line in Coconut source)
        def _coconut_where_go_on_0(chunk: Maybe[bytes]) -> ConduitT[T.Any, T.Any, T.Any]:  #142 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
            if _coconut.isinstance(chunk, Just):  #144 (line in Coconut source)
                bs = _coconut.data_fields_tuple(_coconut.fields_of(Just)(chunk))[0]  #144 (line in Coconut source)
                return _then(  #144 (line in Coconut source)
                    _Action(liftIO(_B.hPut(handle, bs))),  #145 (line in Coconut source)
                    lambda: _caching(handle, length + len(bs)))  #146 (line in Coconut source)
            return _Return(length)  #148 (line in Coconut source)


    #: sinkCacheLength :: (MonadResource m1, MonadResource m2) => ConduitT ByteString o m1 (Word64, ConduitT i ByteString m2 ())
    #: -- writes everything to a temporary file, and gives its length and a source
    #: --  that reads it back (once: that removes the file)
    else:  #142 (line in Coconut source)
        @_coconut_tco  #142 (line in Coconut source)
        @_coconut_match_params('1 chunk', {"chunk": 'Maybe[bytes]', "return": 'ConduitT[T.Any, T.Any, T.Any]'}, closure={"Maybe": lambda: Maybe, "bytes": lambda: bytes, "ConduitT": lambda: ConduitT, "T": lambda: T})  #142 (line in Coconut source)
        def _coconut_where_go_on_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #142 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
            if not _coconut_match_check_0:  #144 (line in Coconut source)
                if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #144 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #144 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #144 (line in Coconut source)
                            _coconut_match_set_name_bs = _coconut_match_temp_1[0]  #144 (line in Coconut source)
                            if not _coconut_match_kwargs:  #144 (line in Coconut source)
                                _coconut_match_check_0 = True  #144 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #144 (line in Coconut source)
                            _coconut_match_check_0 = None  #144 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #144 (line in Coconut source)
                if _coconut_match_check_0:  #144 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #144 (line in Coconut source)

                    return _coconut_tail_call_of(_then)(  #144 (line in Coconut source)
                        _Action(liftIO(_B.hPut(handle, bs))),  #145 (line in Coconut source)
                        lambda: _caching(handle, length + len(bs)))  #146 (line in Coconut source)

            if not _coconut_match_check_0:  #148 (line in Coconut source)
                if _coconut_match_args_len == 1:  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_0 = True  #148 (line in Coconut source)
                if _coconut_match_check_0:  #148 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(length)  #148 (line in Coconut source)






            if not _coconut_match_check_0:  #142 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #142 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_go_on_0)  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caching)  #139 (line in Coconut source)


def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #154 (line in Coconut source)
    if TYPE_CHECKING:  #154 (line in Coconut source)
        directory = _coconut.typing.cast(_coconut.typing.Any, None)  #154 (line in Coconut source)
    else:  #154 (line in Coconut source)
        try: directory = _coconut_lambda_locals_0['directory'] if 'directory' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #154 (line in Coconut source)
        except _coconut.NameError: pass  #154 (line in Coconut source)
    if TYPE_CHECKING:  #154 (line in Coconut source)
        _coconut_lambda_0 = (  #156 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #155 (line in Coconut source)
                _Under(_caching(handle, 0), _Then(lambda length: (  #156 (line in Coconut source)
                    _run(liftIO(_IO.hClose(handle)), lambda _: (  #157 (line in Coconut source)
                        _Return((length, _then(sourceFile(path), lambda: _Action(release(key)))))))))))) for  #158 (line in Coconut source)
            [key, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [path, handle] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #155 (line in Coconut source)
    else:  #154 (line in Coconut source)
        @_coconut_tco  #154 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #154 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_set_name_key = _coconut.unmatched  #154 (line in Coconut source)
                _coconut_match_set_name_path = _coconut.unmatched  #154 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut.unmatched  #154 (line in Coconut source)
                key = _coconut.unmatched  #154 (line in Coconut source)
                path = _coconut.unmatched  #154 (line in Coconut source)
                handle = _coconut.unmatched  #154 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #154 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((key, (path, handle)))', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #154 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #154 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((key, (path, handle)))', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_match_temp_2[0]  #154 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_temp_2[1]  #154 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #154 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((key, (path, handle)))', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_3[0]  #154 (line in Coconut source)
            _coconut_match_set_name_handle = _coconut_match_temp_3[1]  #154 (line in Coconut source)
            if _coconut_match_kwargs:  #154 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((key, (path, handle)))', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)
            key = _coconut_match_set_name_key  #154 (line in Coconut source)
            path = _coconut_match_set_name_path  #154 (line in Coconut source)
            handle = _coconut_match_set_name_handle  #154 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #154 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((key, (path, handle)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #154 (line in Coconut source)
            return _coconut_tail_call_of(_Under)(_caching(handle, 0), _Then(lambda length: (  #156 (line in Coconut source)
                        _run(liftIO(_IO.hClose(handle)), lambda _: (  #157 (line in Coconut source)
                            _Return((length, _then(sourceFile(path), lambda: _Action(release(key))))))))))  #158 (line in Coconut source)

    return _coconut_lambda_0  #154 (line in Coconut source)
sinkCacheLength: Sink[bytes, (_coconut.typing.Tuple[int, Source[bytes]])] = _run(liftIO(getTemporaryDirectory), lambda directory: (  #154 (line in Coconut source)
    _run(allocate(_IO.openBinaryTempFile(directory, "conduit.cache"), _discard), ((lambda _coconut_lambda_arg_0: ([((  #155 (line in Coconut source)
        _Under(_caching(handle, 0), _Then(lambda length: (  #156 (line in Coconut source)
            _run(liftIO(_IO.hClose(handle)), lambda _: (  #157 (line in Coconut source)
                _Return((length, _then(sourceFile(path), lambda: _Action(release(key)))))))))))) for  #158 (line in Coconut source)
    [key, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [path, handle] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: directory, )))))))  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)


__all__ = [  #165 (line in Coconut source)
    "sinkFile",  #166 (line in Coconut source)
    "sinkFileCautious",  #167 (line in Coconut source)
    "sinkHandle",  #168 (line in Coconut source)
    "sinkHandleBuilder",  #169 (line in Coconut source)
    "sinkHandleFlush",  #170 (line in Coconut source)
    "sinkIOHandle",  #171 (line in Coconut source)
    "sinkSystemTempFile",  #172 (line in Coconut source)
    "sinkTempFile",  #173 (line in Coconut source)
    "sourceFile",  #174 (line in Coconut source)
    "sourceHandle",  #175 (line in Coconut source)
    "sourceHandleUnsafe",  #176 (line in Coconut source)
    "sourceIOHandle",  #177 (line in Coconut source)
    "withSinkFile",  #178 (line in Coconut source)
    "withSinkFileBuilder",  #179 (line in Coconut source)
    "withSinkFileCautious",  #180 (line in Coconut source)
    "withSourceFile",  #181 (line in Coconut source)
    "sourceLbs",  #182 (line in Coconut source)
    "sinkLbs",  #183 (line in Coconut source)
    "head",  #184 (line in Coconut source)
    "dropWhile",  #185 (line in Coconut source)
    "drop",  #186 (line in Coconut source)
    "mapM_",  #187 (line in Coconut source)
    "isolate",  #188 (line in Coconut source)
    "takeWhile",  #189 (line in Coconut source)
    "lines",  #190 (line in Coconut source)
    "take",  #191 (line in Coconut source)
    "sourceFileRange",  #192 (line in Coconut source)
    "sourceHandleRange",  #193 (line in Coconut source)
    "sourceHandleRangeWithBuffer",  #194 (line in Coconut source)
    "conduitFile",  #195 (line in Coconut source)
    "conduitHandle",  #196 (line in Coconut source)
    "sinkCacheLength"]  #197 (line in Coconut source)
