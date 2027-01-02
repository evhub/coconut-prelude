#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x40fc658b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/http2_helpers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""A server of HTTP/2 to test, and a client that sends any frames it likes."""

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



import contextlib  #3 (line in Coconut source)
import socket as _socket  #4 (line in Coconut source)
import time as _time  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #13 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #13 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #13 (line in Coconut source)
from prelude.Control.Exception import try_  #14 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #15 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #16 (line in Coconut source)
from prelude.Data.IORef import IORef  #17 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #17 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #18 (line in Coconut source)
from prelude.Network.HPACK.HeaderBlock import encodeHeader  #19 (line in Coconut source)
from prelude.Network.HPACK.Table import newDynamicTableForEncoding  #20 (line in Coconut source)
from prelude.Network.HPACK.Types import EncodeStrategy  #21 (line in Coconut source)
from prelude.Network.HPACK.Types import Static  #21 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import noContent204  #22 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import notFound404  #22 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import notModified304  #22 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import ok200  #22 (line in Coconut source)
from prelude.Network.HTTP2.Frame import ContinuationFrame  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import DataFrame  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import EncodeInfo  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameHeader  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FramePayload  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameType  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import GoAwayFrame  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import HeadersFrame  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import RSTStreamFrame  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsFrame  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import connectionPreface  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import decodeFrameHeader  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import encodeFrame  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import framePayloadOf  #25 (line in Coconut source)
from prelude.Network.HTTP2.Frame import testEndStream  #25 (line in Coconut source)
import prelude.Network.HTTP2.Client as C  #42 (line in Coconut source)
import prelude.Network.HTTP2.Server as H  #43 (line in Coconut source)
from prelude.Network.Run.TCP import runTCPClient  #44 (line in Coconut source)
from prelude.Network.Run.TCP import runTCPServerWithSocket  #44 (line in Coconut source)
from prelude.Network.Socket.Types import Socket  #45 (line in Coconut source)


END_STREAM, END_HEADERS = 1, 4  #48 (line in Coconut source)


@do  #51 (line in Coconut source)
@_coconut_lazy_annotated  #52 (line in Coconut source)
async def request_body(req: H.Request) -> IO[bytes]:  #52 (line in Coconut source)
    chunk = await H.getRequestBodyChunk(req)  #53 (line in Coconut source)
    return IO.__pure__(chunk) if not chunk else request_body(req).__fmap__((_coconut_left_section(_coconut.operator.add, chunk)))  #54 (line in Coconut source)



@do  #57 (line in Coconut source)
@_coconut_lazy_annotated  #58 (line in Coconut source)
async def response_body(res: C.Response) -> IO[bytes]:  #58 (line in Coconut source)
    chunk = await C.getResponseBodyChunk(res)  #59 (line in Coconut source)
    return IO.__pure__(chunk) if not chunk else response_body(res).__fmap__((_coconut_left_section(_coconut.operator.add, chunk)))  #60 (line in Coconut source)


#: what the handler of /record got of its request's body

RECORDS: IORef[Maybe[Either[BaseException, int]]] = IORef(nothing)  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def text(s: bytes) -> H.Response:  #67 (line in Coconut source)
    return _coconut_tail_call_of(H.responseBuilder)(  #67 (line in Coconut source)
        ok200, [(mk(b"content-type"), b"text/plain"),], byteString(s))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #67 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _endless(write: T.Any, flush: IO) -> IO:  #72 (line in Coconut source)
    return _coconut_tail_call_of((bind))((seqM)(write(byteString(b"x" * 65536)), flush), (lambda _: _endless(write, flush)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_endless)  #72 (line in Coconut source)


def _with_length(maker: T.Any) -> T.Any:  #77 (line in Coconut source)
    return (lambda piece: IO.__pure__(H.Trailers([(mk(b"x-end"), b"yes"),])) if  #78 (line in Coconut source)
        (isinstance)(piece, Nothing)  #79 (line in Coconut source)
        else IO.__pure__(H.NextTrailersMaker(maker)))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_length)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _trailers(piece: Maybe[bytes]) -> IO:  #84 (line in Coconut source)
    return _coconut_tail_call_of(_with_length(_trailers))(piece)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trailers)  #84 (line in Coconut source)


def _failing(write: T.Any, flush: IO) -> IO:  #87 (line in Coconut source)
    raise ValueError("no more of it")  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing)  #87 (line in Coconut source)


@do  #91 (line in Coconut source)
@_coconut_lazy_annotated  #92 (line in Coconut source)
async def server(req: H.Request, aux: H.Aux, respond: T.Any) -> IO:  #92 (line in Coconut source)
    """Answers by the request's path."""  #93 (line in Coconut source)
    method = fromMaybe(b"", H.requestMethod(req))  #94 (line in Coconut source)
    parts = fromMaybe(b"", H.requestPath(req)).split(b"/")[1:]  #95 (line in Coconut source)
    _coconut_case_match_to_0 = parts  #96 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #97 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #97 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #97 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == b"echo"):  #97 (line in Coconut source)
            _coconut_case_match_check_0 = True  #97 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #97 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"echo"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #97 (line in Coconut source)
        return respond(H.responseStreaming(  #98 (line in Coconut source)
            ok200, [], lambda write, flush: _echo(req, write, flush)), [])  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #101 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #101 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #101 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == b"count"):  #101 (line in Coconut source)
                _coconut_case_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #101 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"count"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #101 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #101 (line in Coconut source)
            body = await request_body(req)  #102 (line in Coconut source)
            return respond(text(str(len(body)).encode()), [])  #103 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #104 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #104 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #104 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == b"unread"):  #104 (line in Coconut source)
                _coconut_case_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #104 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"unread"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #104 (line in Coconut source)
            return respond(text(b"never mind"), [])  #105 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #106 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #106 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #106 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == b"record"):  #106 (line in Coconut source)
                _coconut_case_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #106 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"record"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #106 (line in Coconut source)
            outcome = await try_(request_body(req).__fmap__(len))  #107 (line in Coconut source)
            await writeIORef(RECORDS, Just(outcome))  #108 (line in Coconut source)
            return respond(text(b"recorded"), [])  #109 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #110 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #110 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == b"stream"):  #110 (line in Coconut source)
                _coconut_case_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #110 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"stream"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #110 (line in Coconut source)
            return respond(H.responseStreaming(  #111 (line in Coconut source)
                ok200, [], lambda write, flush:  #112 (line in Coconut source)
                    ((seqM)(  #115 (line in Coconut source)
                    (seqM)(  #114 (line in Coconut source)
                    write(byteString(b"first ")),  #113 (line in Coconut source)
                    flush),  #114 (line in Coconut source)
                    write(byteString(b"second"))))), [])  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #118 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #118 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #118 (line in Coconut source)
                n = _coconut.unmatched  #118 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == b"exact"):  #118 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_case_match_to_0[1]  #118 (line in Coconut source)
                _coconut_case_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_case_match_check_0:  #118 (line in Coconut source)
                n = _coconut_match_set_name_n  #118 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #118 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"exact", n]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
            return respond(H.responseStreaming(  #119 (line in Coconut source)
                ok200, [],  #120 (line in Coconut source)
                lambda write, flush: (seqM)(write(byteString(b"a" * int(n))), flush)), [])  #122 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #124 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #124 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #124 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #124 (line in Coconut source)
                n = _coconut.unmatched  #124 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == b"trailers"):  #124 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_case_match_to_0[1]  #124 (line in Coconut source)
                _coconut_case_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_case_match_check_0:  #124 (line in Coconut source)
                n = _coconut_match_set_name_n  #124 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #124 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"trailers", n]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
            return respond(H.setResponseTrailersMaker(H.responseStreaming(  #125 (line in Coconut source)
                ok200, [],  #126 (line in Coconut source)
                lambda write, flush: (seqM)(write(byteString(b"a" * int(n))), flush))  #128 (line in Coconut source)
                , _trailers), [])  #129 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #130 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #130 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == b"endless"):  #130 (line in Coconut source)
                _coconut_case_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #130 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"endless"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #130 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
            return respond(H.responseStreaming(ok200, [], _endless), [])  #131 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #132 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == b"none"):  #132 (line in Coconut source)
                _coconut_case_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #132 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"none"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
            return respond(H.responseNoBody(ok200, []), [])  #133 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #134 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #134 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == b"not-modified"):  #134 (line in Coconut source)
                _coconut_case_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #134 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"not-modified"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #134 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
            return respond(H.responseNoBody(  #135 (line in Coconut source)
                notModified304, [(mk(b"content-length"), b"5"),]), [])  #136 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #138 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #138 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #138 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == b"no-content"):  #138 (line in Coconut source)
                _coconut_case_match_check_0 = True  #138 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #138 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"no-content"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #138 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #138 (line in Coconut source)
            return respond(H.responseBuilder(noContent204, [], byteString(b"hello")), [])  #139 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #140 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #140 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #140 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == b"hints"):  #140 (line in Coconut source)
                _coconut_case_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #140 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"hints"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
            await aux.auxSendInformational(  #141 (line in Coconut source)
                EARLY_HINTS, [(mk(b"link"), b"</style.css>; rel=preload"),])  #142 (line in Coconut source)
            return respond(text(b"styled"), [])  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #145 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #145 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #145 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == b"throw"):  #145 (line in Coconut source)
                _coconut_case_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #145 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"throw"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
            raise ValueError("as asked")  #146 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #147 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #147 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #147 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == b"throw-body"):  #147 (line in Coconut source)
                _coconut_case_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #147 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"throw-body"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #147 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
            return respond(H.responseStreaming(ok200, [], _failing), [])  #148 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #149 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #149 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #149 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut.unmatched  #149 (line in Coconut source)
                ms = _coconut.unmatched  #149 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == b"slow"):  #149 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_case_match_to_0[1]  #149 (line in Coconut source)
                _coconut_case_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_case_match_check_0:  #149 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #149 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #149 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"slow", ms]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #149 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
            await threadDelay(int(ms) * 1000)  #150 (line in Coconut source)
            return respond(text(b"slow"), [])  #151 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #152 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #152 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #152 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #152 (line in Coconut source)
                n = _coconut.unmatched  #152 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == b"push-long"):  #152 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_case_match_to_0[1]  #152 (line in Coconut source)
                _coconut_case_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_case_match_check_0:  #152 (line in Coconut source)
                n = _coconut_match_set_name_n  #152 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #152 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"push-long", n]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #152 (line in Coconut source)
            return respond(text(b"pushing"), [  #153 (line in Coconut source)
                H.pushPromise(b"/" + b"y" * int(n), text(b"pushed"), 16),])  #154 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #156 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #156 (line in Coconut source)
            _coconut_match_set_name_path = _coconut.unmatched  #156 (line in Coconut source)
            path = _coconut.unmatched  #156 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)):  #156 (line in Coconut source)
            _coconut_match_temp_0 = _coconut.list(_coconut_case_match_to_0) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_0) is not _coconut.list else _coconut_case_match_to_0  #156 (line in Coconut source)
            if (_coconut.len(_coconut_match_temp_0) >= 1) and (_coconut_match_temp_0[0] == b"push"):  #156 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[1:]  #156 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_1  #156 (line in Coconut source)
                _coconut_case_match_check_0 = True  #156 (line in Coconut source)
        if _coconut_case_match_check_0:  #156 (line in Coconut source)
            path = _coconut_match_set_name_path  #156 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #156 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"push", *path]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
            pushed = b"/" + b"/".join(path)  #157 (line in Coconut source)
            return respond(text(b"pushing"), [  #158 (line in Coconut source)
                H.pushPromise(pushed, H.responseBuilder(  #159 (line in Coconut source)
                    ok200, [(mk(b"x-push"), b"yes"),], byteString(b"pushed"))  #160 (line in Coconut source)
                , 16),])  #161 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #163 (line in Coconut source)
        if TYPE_CHECKING:  #163 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #163 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #163 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == b""):  #163 (line in Coconut source)
            _coconut_case_match_check_0 = True  #163 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #163 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b""]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #163 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #163 (line in Coconut source)
            return respond(text(b"" if method == b"HEAD" else b"Hello!"), [])  #164 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #165 (line in Coconut source)
        return respond(H.responseNoBody(notFound404, []), [])  #166 (line in Coconut source)



EARLY_HINTS = ok200._replace(statusCode=103, statusMessage=b"Early Hints")  #169 (line in Coconut source)


@do  #172 (line in Coconut source)
@_coconut_lazy_annotated  #173 (line in Coconut source)
async def _echo(req: H.Request, write: T.Any, flush: IO) -> IO:  #173 (line in Coconut source)
    chunk = await H.getRequestBodyChunk(req)  #174 (line in Coconut source)
    return (  #175 (line in Coconut source)
        (bind)((seqM)(write(byteString(chunk)), flush), (lambda _: _echo(req, write, flush)))  #176 (line in Coconut source)
        if chunk  #177 (line in Coconut source)
        else IO.__pure__(()))  #178 (line in Coconut source)



@contextlib.contextmanager  #182 (line in Coconut source)
@_coconut_lazy_annotated  #183 (line in Coconut source)
def serving(  #183 (line in Coconut source)
    handler: T.Any=server,  #184 (line in Coconut source)
    sconfig: H.ServerConfig=H.defaultServerConfig,  #185 (line in Coconut source)
    timeout: int=0,  #186 (line in Coconut source)
    change: T.Any=ident,  #187 (line in Coconut source)
    run: T.Any=None  #188 (line in Coconut source)
    ) -> T.Any:  #189 (line in Coconut source)
    """A server, as the port that it listens on and the list of how its connections ended."""  #190 (line in Coconut source)
    listener = _socket.create_server(("127.0.0.1", 0))  #191 (line in Coconut source)
    listener.setsockopt(_socket.IPPROTO_TCP, _socket.TCP_NODELAY, 1)  #192 (line in Coconut source)
    ends = []  #193 (line in Coconut source)

    @_coconut_tco  # NOQA (so that tests can look at it)  #195 (line in Coconut source)
    def serve(s: Socket) -> IO:  # NOQA (so that tests can look at it)  #195 (line in Coconut source)
        return _coconut_tail_call_of(H.allocSimpleConfig_(s, 4096, timeout).__bind__(lambda config: try_((((lambda config: H.run(sconfig, config, handler)) if run is None else run))(change(config)), BaseException)).__bind__)(lambda end: IO(lambda: ends.append(end)))  # NOQA (so that tests can look at it)  #195 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(serve, None, lambda: {"Socket": lambda: Socket, "IO": lambda: IO})  # NOQA (so that tests can look at it)  #195 (line in Coconut source)


    thread = unIO(forkIO(runTCPServerWithSocket(Socket(listener), serve)))  #199 (line in Coconut source)
    try:  #200 (line in Coconut source)
        yield (listener.getsockname()[1], ends)  #201 (line in Coconut source)
    finally:  #202 (line in Coconut source)
        unIO(killThread(thread))  #203 (line in Coconut source)
        listener.close()  #204 (line in Coconut source)



@_coconut_tco  #207 (line in Coconut source)
def eventually(check: _coconut.typing.Callable[[], T.Any], seconds: float=10) -> T.Any:  #207 (line in Coconut source)
    """What a function gives, once that's true."""  #208 (line in Coconut source)
    while True:  #207 (line in Coconut source)
        found = check()  #209 (line in Coconut source)
        if found or seconds <= 0:  #210 (line in Coconut source)
            return found  #211 (line in Coconut source)
        _time.sleep(0.02)  #212 (line in Coconut source)
        try:  #213 (line in Coconut source)
            _coconut_tre_check_0 = eventually is _coconut_recursive_func_0  #213 (line in Coconut source)
        except _coconut.NameError:  #213 (line in Coconut source)
            _coconut_tre_check_0 = False  #213 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #213 (line in Coconut source)
            (check, seconds,) = (check, seconds - 0.02,)  #213 (line in Coconut source)
            continue  #213 (line in Coconut source)
        else:  #213 (line in Coconut source)
            return _coconut_tail_call_of(eventually)(check, seconds - 0.02)  #213 (line in Coconut source)
        return None  #207 (line in Coconut source)





_coconut_recursive_func_0 = eventually  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(eventually)  #207 (line in Coconut source)


# Clients:
@_coconut_tco  #219 (line in Coconut source)
def asking(  #219 (line in Coconut source)
    port: int,  #220 (line in Coconut source)
    client: T.Any,  #221 (line in Coconut source)
    cconfig: C.ClientConfig=C.defaultClientConfig,  #222 (line in Coconut source)
    change: T.Any=ident  #223 (line in Coconut source)
    ) -> T.Any:  #224 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runTCPClient("127.0.0.1", str(port), lambda s: C.allocSimpleConfig(s, 4096).__bind__(  #225 (line in Coconut source)
        lambda config: C.run(cconfig, change(config), client))))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asking)  #219 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def get(path: bytes, method: bytes=b"GET", *headers: T.Any) -> C.Request:  #230 (line in Coconut source)
    return _coconut_tail_call_of(C.requestNoBody)(method, path, headers)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #230 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def status_of(res: C.Response) -> _coconut.typing.Optional[int]:  #234 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(None, ((lambda _coconut_obj: _coconut_obj.statusCode) if TYPE_CHECKING else _coconut.operator.attrgetter("statusCode")), C.responseStatus(res))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(status_of)  #234 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def status_and_body(res: C.Response) -> IO:  #238 (line in Coconut source)
    return _coconut_tail_call_of(response_body(res).__fmap__)(lambda body: (status_of(res), body))  #239 (line in Coconut source)


# Any frames:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(status_and_body)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def frame(payload: FramePayload, sid: int=0, flags: int=0) -> bytes:  #245 (line in Coconut source)
    return _coconut_tail_call_of(encodeFrame)(  #245 (line in Coconut source)
        EncodeInfo(flags, sid, nothing), payload)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frame)  #245 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def block(*fields: (_coconut.typing.Tuple[bytes, bytes])) -> bytes:  #250 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #250 (line in Coconut source)
        newDynamicTableForEncoding(4096).__bind__(lambda table: encodeHeader(  #251 (line in Coconut source)
            EncodeStrategy(Static(), False), 1000000, table, [(mk(k), v) for k, v in fields])))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(block)  #250 (line in Coconut source)


def fields(path: bytes=b"/", method: bytes=b"GET") -> _coconut.typing.Sequence[T.Any]:  #257 (line in Coconut source)
    return ((b":method", method),  #258 (line in Coconut source)
        (b":scheme", b"http"),  #259 (line in Coconut source)
        (b":path", path),  #260 (line in Coconut source)
        (b":authority", b"127.0.0.1"))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fields)  #257 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def headers(  #265 (line in Coconut source)
    sid: int,  #266 (line in Coconut source)
    *given: T.Any,  #267 (line in Coconut source)
    flags: int=END_STREAM | END_HEADERS  #268 (line in Coconut source)
    ) -> bytes:  #269 (line in Coconut source)
    return _coconut_tail_call_of(frame)(  #269 (line in Coconut source)
        HeadersFrame(nothing, block(*(given or fields()))), sid, flags)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headers)  #265 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def post(sid: int, path: bytes, *more: T.Any) -> bytes:  #274 (line in Coconut source)
    return _coconut_tail_call_of(headers)(  #274 (line in Coconut source)
        sid, *fields(path, b"POST"), *more, flags=END_HEADERS)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(post)  #274 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def data(sid: int, body: bytes, isLast: bool=False) -> bytes:  #279 (line in Coconut source)
    return _coconut_tail_call_of(frame)(  #279 (line in Coconut source)
        DataFrame(body), sid, END_STREAM if isLast else 0)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(data)  #279 (line in Coconut source)


SETTINGS = frame(SettingsFrame([]))  #284 (line in Coconut source)
SETTINGS_ACK = frame(SettingsFrame([]), 0, 1)  #285 (line in Coconut source)


def connected(port: int, *frames: bytes) -> _socket.socket:  #288 (line in Coconut source)
    """A connection on which the preface, settings, and these frames are sent."""  #289 (line in Coconut source)
    sock = _socket.create_connection(("127.0.0.1", port), 10)  #290 (line in Coconut source)
    sock.setsockopt(_socket.IPPROTO_TCP, _socket.TCP_NODELAY, 1)  #291 (line in Coconut source)
    sock.sendall(connectionPreface + SETTINGS + b"".join(frames))  #292 (line in Coconut source)
    return sock  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connected)  #288 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def _exactly(sock: _socket.socket, n: int, got: bytes=b"") -> _coconut.typing.Optional[bytes]:  #296 (line in Coconut source)
    while True:  #296 (line in Coconut source)
        if len(got) == n:  #297 (line in Coconut source)
            return got  #298 (line in Coconut source)
        try:  #299 (line in Coconut source)
            more = sock.recv(n - len(got))  #300 (line in Coconut source)
        except OSError:  #301 (line in Coconut source)
            return None  #302 (line in Coconut source)
        if more:  #303 (line in Coconut source)
            try:  #303 (line in Coconut source)
                _coconut_tre_check_0 = _exactly is _coconut_recursive_func_1  #303 (line in Coconut source)
            except _coconut.NameError:  #303 (line in Coconut source)
                _coconut_tre_check_0 = False  #303 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #303 (line in Coconut source)
                (sock, n, got,) = (sock, n, got + more,)  #303 (line in Coconut source)
                continue  #303 (line in Coconut source)
            else:  #303 (line in Coconut source)
                return _coconut_tail_call_of(_exactly)(sock, n, got + more)  #303 (line in Coconut source)
        return None  #303 (line in Coconut source)
        return None  #296 (line in Coconut source)


_coconut_recursive_func_1 = _exactly  #296 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #296 (line in Coconut source)


if TYPE_CHECKING:  #306 (line in Coconut source)
    Received = _coconut.TypeAliasType("Received", '(_coconut.typing.Tuple[FrameType, FrameHeader, T.Any])')  # type: _coconut.typing.TypeAlias  #306 (line in Coconut source)
else:  #306 (line in Coconut source)
    Received = _coconut_type_alias('Received', '(_coconut.typing.Tuple[FrameType, FrameHeader, T.Any])', _coconut.globals())  #306 (line in Coconut source)



def next_frame(sock: _socket.socket) -> _coconut.typing.Optional[Received]:  #309 (line in Coconut source)
    """The next frame, or None at the end, or after the socket's timeout."""  #310 (line in Coconut source)
    head = _exactly(sock, 9)  #311 (line in Coconut source)
    if head is None:  #312 (line in Coconut source)
        return None  #313 (line in Coconut source)
    kind, header = decodeFrameHeader(head)  #314 (line in Coconut source)
    body = _exactly(sock, header.payloadLength)  #315 (line in Coconut source)
    return None if body is None else (kind, header, framePayloadOf(kind, header, body))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_frame)  #309 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def frames_until(sock: _socket.socket, isLast: _coconut.typing.Callable[[Received], bool]) -> _coconut.typing.Sequence[Received]:  #319 (line in Coconut source)
    """The frames that come, up to one of a kind (or the end)."""  #320 (line in Coconut source)
    return _coconut_tail_call_of(_frames_until)(sock, isLast, [])  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frames_until)  #319 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def _frames_until(  #324 (line in Coconut source)
    sock: _socket.socket,  #325 (line in Coconut source)
    isLast: _coconut.typing.Callable[[Received], bool],  #326 (line in Coconut source)
    got: _coconut.typing.Sequence[Received]) -> _coconut.typing.Sequence[Received]:  #327 (line in Coconut source)
    while True:  #324 (line in Coconut source)
        new = next_frame(sock)  #329 (line in Coconut source)
        if new is None:  #330 (line in Coconut source)
            return got  #331 (line in Coconut source)
        if isLast(new):  #332 (line in Coconut source)
            return [*got, new]  #332 (line in Coconut source)
        try:  #332 (line in Coconut source)
            _coconut_tre_check_0 = _frames_until is _coconut_recursive_func_2  #332 (line in Coconut source)
        except _coconut.NameError:  #332 (line in Coconut source)
            _coconut_tre_check_0 = False  #332 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #332 (line in Coconut source)
            (sock, isLast, got,) = (sock, isLast, [*got, new],)  #332 (line in Coconut source)
            continue  #332 (line in Coconut source)
        else:  #332 (line in Coconut source)
            return _coconut_tail_call_of(_frames_until)(sock, isLast, [*got, new])  #332 (line in Coconut source)
        return None  #324 (line in Coconut source)


_coconut_recursive_func_2 = _frames_until  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frames_until)  #324 (line in Coconut source)


if TYPE_CHECKING:  #335 (line in Coconut source)
    def described(received: Received) -> _coconut.typing.Optional[str]:  #335 (line in Coconut source)
        """What a frame says, if it's about streams."""  #335 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, HeadersFrame, 'HeadersFrame', 2)  # type: _coconut_matched_fields  #338 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, DataFrame, 'DataFrame', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RSTStreamFrame, 'RSTStreamFrame', 1)  # type: _coconut_matched_fields  #344 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, GoAwayFrame, 'GoAwayFrame', 3)  # type: _coconut_matched_fields  #347 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((received,)))  #338 (line in Coconut source)
        if _coconut.isinstance(received, _coconut.abc.Sequence) and not _coconut.isinstance(received, (_coconut.str, _coconut.bytes)) and _coconut.len(received) == 3 and _coconut.bool():  #338 (line in Coconut source)
            _coconut_case_item_0 = received[2]  # pyright: ignore[reportGeneralTypeIssues]  #338 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, HeadersFrame)  #338 (line in Coconut source)
            _coconut_case_header_0 = received[1]  # pyright: ignore[reportGeneralTypeIssues]  #338 (line in Coconut source)
            return (f"HEADERS {_coconut_case_header_0.streamId}{_end(_coconut_case_header_0)}")  #339 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((received,)))  #341 (line in Coconut source)
        if _coconut.isinstance(received, _coconut.abc.Sequence) and not _coconut.isinstance(received, (_coconut.str, _coconut.bytes)) and _coconut.len(received) == 3 and _coconut.bool():  #341 (line in Coconut source)
            _coconut_case_item_1 = received[2]  # pyright: ignore[reportGeneralTypeIssues]  #341 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, DataFrame)  #341 (line in Coconut source)
            _coconut_case_header_1 = received[1]  # pyright: ignore[reportGeneralTypeIssues]  #341 (line in Coconut source)
            body = _coconut.data_fields_tuple(_coconut.fields_of(DataFrame)(_coconut_case_item_1))[0]  #341 (line in Coconut source)
            return (f"DATA {_coconut_case_header_1.streamId} {len(body)}{_end(_coconut_case_header_1)}")  #342 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((received,)))  #344 (line in Coconut source)
        if _coconut.isinstance(received, _coconut.abc.Sequence) and not _coconut.isinstance(received, (_coconut.str, _coconut.bytes)) and _coconut.len(received) == 3 and _coconut.bool():  #344 (line in Coconut source)
            _coconut_case_item_2 = received[2]  # pyright: ignore[reportGeneralTypeIssues]  #344 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, RSTStreamFrame)  #344 (line in Coconut source)
            _coconut_case_header_2 = received[1]  # pyright: ignore[reportGeneralTypeIssues]  #344 (line in Coconut source)
            _coconut_case_code_0 = _coconut.data_fields_tuple(_coconut.fields_of(RSTStreamFrame)(_coconut_case_item_2))[0]  #344 (line in Coconut source)
            return (f"RST_STREAM {_coconut_case_header_2.streamId} {show(_coconut_case_code_0)}")  #345 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((received,)))  #347 (line in Coconut source)
        if _coconut.isinstance(received, _coconut.abc.Sequence) and not _coconut.isinstance(received, (_coconut.str, _coconut.bytes)) and _coconut.len(received) == 3 and _coconut.bool():  #347 (line in Coconut source)
            _coconut_case_item_3 = received[2]  # pyright: ignore[reportGeneralTypeIssues]  #347 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, GoAwayFrame)  #347 (line in Coconut source)
            last = _coconut.data_fields_tuple(_coconut.fields_of(GoAwayFrame)(_coconut_case_item_3))[0]  #347 (line in Coconut source)
            _coconut_case_code_1 = _coconut.data_fields_tuple(_coconut.fields_of(GoAwayFrame)(_coconut_case_item_3))[1]  #347 (line in Coconut source)
            return f"GOAWAY {last} {show(_coconut_case_code_1)}"  #347 (line in Coconut source)
        return None  #348 (line in Coconut source)


else:  #335 (line in Coconut source)
    @_coconut_match_params('1 received', {"received": 'Received', "return": '_coconut.typing.Optional[str]'})  #335 (line in Coconut source)
    def described(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #335 (line in Coconut source)
        """What a frame says, if it's about streams."""  #335 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #335 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #335 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #335 (line in Coconut source)
        if not _coconut_match_check_0:  #338 (line in Coconut source)
            if not TYPE_CHECKING:  #338 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #338 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #338 (line in Coconut source)
                if _coconut_match_args_len == 1:  #338 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #338 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 3):  #338 (line in Coconut source)
                        _coconut_match_set_name_header = _coconut_match_temp_2[1]  #338 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[2]  #338 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, HeadersFrame if TYPE_CHECKING or _coconut_type(HeadersFrame) is _coconut_type else _coconut_checkable(HeadersFrame)):  #338 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, HeadersFrame, 'HeadersFrame', 2)  # type: _coconut_matched_fields  #338 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #338 (line in Coconut source)
                                if not _coconut_match_kwargs:  #338 (line in Coconut source)
                                    _coconut_match_check_0 = True  #338 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #338 (line in Coconut source)
                                _coconut_match_check_0 = None  #338 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_3, HeadersFrame, 'HeadersFrame', 2, ())  #338 (line in Coconut source)
                if _coconut_match_check_0:  #338 (line in Coconut source)
                    header = _coconut_match_set_name_header  #338 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #338 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, header, HeadersFrame(_, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #338 (line in Coconut source)

                    return (f"HEADERS {header.streamId}{_end(header)}")  #339 (line in Coconut source)

        if not _coconut_match_check_0:  #341 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #341 (line in Coconut source)
                if _coconut_match_args_len == 1:  #341 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #341 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 3):  #341 (line in Coconut source)
                        _coconut_match_set_name_header = _coconut_match_temp_5[1]  #341 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[2]  #341 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, DataFrame if TYPE_CHECKING or _coconut_type(DataFrame) is _coconut_type else _coconut_checkable(DataFrame)):  #341 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, DataFrame, 'DataFrame', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #341 (line in Coconut source)
                                _coconut_match_set_name_body = _coconut_match_temp_7[0]  #341 (line in Coconut source)
                                if not _coconut_match_kwargs:  #341 (line in Coconut source)
                                    _coconut_match_check_0 = True  #341 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #341 (line in Coconut source)
                                _coconut_match_check_0 = None  #341 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_6, DataFrame, 'DataFrame', 1, ())  #341 (line in Coconut source)
                if _coconut_match_check_0:  #341 (line in Coconut source)
                    header = _coconut_match_set_name_header  #341 (line in Coconut source)
                    body = _coconut_match_set_name_body  #341 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #341 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, header, DataFrame(body)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #341 (line in Coconut source)

                    return (f"DATA {header.streamId} {len(body)}{_end(header)}")  #342 (line in Coconut source)

        if not _coconut_match_check_0:  #344 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #344 (line in Coconut source)
                if _coconut_match_args_len == 1:  #344 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #344 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 3):  #344 (line in Coconut source)
                        _coconut_match_set_name_header = _coconut_match_temp_8[1]  #344 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[2]  #344 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, RSTStreamFrame if TYPE_CHECKING or _coconut_type(RSTStreamFrame) is _coconut_type else _coconut_checkable(RSTStreamFrame)):  #344 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, RSTStreamFrame, 'RSTStreamFrame', 1)  # type: _coconut_matched_fields  #344 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #344 (line in Coconut source)
                                _coconut_match_set_name_code = _coconut_match_temp_10[0]  #344 (line in Coconut source)
                                if not _coconut_match_kwargs:  #344 (line in Coconut source)
                                    _coconut_match_check_0 = True  #344 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #344 (line in Coconut source)
                                _coconut_match_check_0 = None  #344 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_9, RSTStreamFrame, 'RSTStreamFrame', 1, ())  #344 (line in Coconut source)
                if _coconut_match_check_0:  #344 (line in Coconut source)
                    header = _coconut_match_set_name_header  #344 (line in Coconut source)
                    code = _coconut_match_set_name_code  #344 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #344 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, header, RSTStreamFrame(code)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #344 (line in Coconut source)

                    return (f"RST_STREAM {header.streamId} {show(code)}")  #345 (line in Coconut source)

        if not _coconut_match_check_0:  #347 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #347 (line in Coconut source)
                if _coconut_match_args_len == 1:  #347 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #347 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 3):  #347 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[2]  #347 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, GoAwayFrame if TYPE_CHECKING or _coconut_type(GoAwayFrame) is _coconut_type else _coconut_checkable(GoAwayFrame)):  #347 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, GoAwayFrame, 'GoAwayFrame', 3)  # type: _coconut_matched_fields  #347 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #347 (line in Coconut source)
                                _coconut_match_set_name_last = _coconut_match_temp_13[0]  #347 (line in Coconut source)
                                _coconut_match_set_name_code = _coconut_match_temp_13[1]  #347 (line in Coconut source)
                                if not _coconut_match_kwargs:  #347 (line in Coconut source)
                                    _coconut_match_check_0 = True  #347 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #347 (line in Coconut source)
                                _coconut_match_check_0 = None  #347 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_12, GoAwayFrame, 'GoAwayFrame', 3, ())  #347 (line in Coconut source)
                if _coconut_match_check_0:  #347 (line in Coconut source)
                    last = _coconut_match_set_name_last  #347 (line in Coconut source)
                    code = _coconut_match_set_name_code  #347 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #347 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, _, GoAwayFrame(last, code, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #347 (line in Coconut source)

                    return f"GOAWAY {last} {show(code)}"  #347 (line in Coconut source)

        if not _coconut_match_check_0:  #348 (line in Coconut source)
            if _coconut_match_args_len == 1:  #348 (line in Coconut source)
                if not _coconut_match_kwargs:  #348 (line in Coconut source)
                    _coconut_match_check_0 = True  #348 (line in Coconut source)
            if _coconut_match_check_0:  #348 (line in Coconut source)

                return None  #348 (line in Coconut source)



        if not _coconut_match_check_0:  #335 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def described', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #335 (line in Coconut source)




def _end(header: FrameHeader) -> str:  #351 (line in Coconut source)
    return (" END_STREAM" if testEndStream(header.flags) else "")  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end)  #351 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def exchange(port: int, *frames: bytes, n: _coconut.typing.Optional[int]=None) -> _coconut.typing.Sequence[str]:  #356 (line in Coconut source)
    """What comes back about streams, as exchanged gives it."""  #357 (line in Coconut source)
    return _coconut_tail_call_of(described_all)(exchanged(port, *frames, n=n))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exchange)  #356 (line in Coconut source)


def exchanged(port: int, *frames: bytes, n: _coconut.typing.Optional[int]=None) -> _coconut.typing.Sequence[Received]:  #361 (line in Coconut source)
    """
    What comes back for some frames, until the connection is closed, or right
    after so many frames about streams.
    """  #365 (line in Coconut source)
    with connected(port, *frames) as sock:  #366 (line in Coconut source)
        if n is None:  #367 (line in Coconut source)
            return frames_until(sock, const(False))  #368 (line in Coconut source)
        got = _about_streams(sock, n, [])  #369 (line in Coconut source)
        sock.settimeout(0.05)  #370 (line in Coconut source)
        return [*got, *frames_until(sock, const(False))]  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exchanged)  #361 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def _about_streams(sock: _socket.socket, n: int, got: _coconut.typing.Sequence[Received]) -> _coconut.typing.Sequence[Received]:  #374 (line in Coconut source)
    while True:  #374 (line in Coconut source)
        new = next_frame(sock) if n > 0 else None  #375 (line in Coconut source)
        if new is None:  #378 (line in Coconut source)
            return got  #378 (line in Coconut source)
        try:  #379 (line in Coconut source)
            _coconut_tre_check_0 = _about_streams is _coconut_recursive_func_3  #379 (line in Coconut source)
        except _coconut.NameError:  #379 (line in Coconut source)
            _coconut_tre_check_0 = False  #379 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #379 (line in Coconut source)
            (sock, n, got,) = (sock, n - (described(new) is not None), [*got, new],)  #379 (line in Coconut source)
            continue  #379 (line in Coconut source)
        else:  #379 (line in Coconut source)
            return _coconut_tail_call_of(_about_streams)(sock, n - (described(new) is not None), [*got, new])  #379 (line in Coconut source)
        return None  #374 (line in Coconut source)


_coconut_recursive_func_3 = _about_streams  #374 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_about_streams)  #374 (line in Coconut source)


def described_all(frames: _coconut.typing.Sequence[Received]) -> _coconut.typing.Sequence[str]:  #383 (line in Coconut source)
    return [d for d in map(described, frames) if d is not None]  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(described_all)  #383 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def continuation(sid: int, fragment: bytes, isLast: bool=True) -> bytes:  #388 (line in Coconut source)
    return _coconut_tail_call_of(frame)(  #388 (line in Coconut source)
        ContinuationFrame(fragment), sid, END_HEADERS if isLast else 0)  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(continuation)  #388 (line in Coconut source)


def goodbye(frames: _coconut.typing.Sequence[Received]) -> T.Any:  #393 (line in Coconut source)
    """Why the other side went away, if it did."""  #394 (line in Coconut source)
    reasons = [  #395 (line in Coconut source)
        (payload.error, payload.debug)  #396 (line in Coconut source)
        for _, _, payload in frames  #397 (line in Coconut source)
        if (isinstance)(payload, GoAwayFrame)]  #398 (line in Coconut source)
    return reasons[-1] if reasons else None  #400 (line in Coconut source)


#: for handlers that don't do anything
if not TYPE_CHECKING: _coconut_lazy_annotate_def(goodbye)  #393 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def silent(_req: T.Any, _aux: T.Any, _respond: T.Any) -> IO:  #404 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(silent)  #404 (line in Coconut source)


if TYPE_CHECKING:  #407 (line in Coconut source)
    def outcome(result: Either[BaseException, T.Any]) -> T.Any:  #407 (line in Coconut source)
        """An Either as something to compare."""  #407 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #407 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #407 (line in Coconut source)
                pass  #407 (line in Coconut source)
            else:  #407 (line in Coconut source)
                _coconut.match_must_be_total(result)  #407 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #410 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #411 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #410 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #410 (line in Coconut source)
            return x  #410 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #411 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #411 (line in Coconut source)
            return err  #411 (line in Coconut source)

        raise _coconut.NotImplementedError  #407 (line in Coconut source)
else:  #407 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'T.Any'})  #407 (line in Coconut source)
    def outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #407 (line in Coconut source)
        """An Either as something to compare."""  #407 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #407 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #407 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #407 (line in Coconut source)
        if not _coconut_match_check_1:  #410 (line in Coconut source)
            if _coconut_match_args_len == 1:  #410 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #410 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #410 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Right, 'Right', 1)  # type: _coconut_matched_fields  #410 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #410 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #410 (line in Coconut source)
                        if not _coconut_match_kwargs:  #410 (line in Coconut source)
                            _coconut_match_check_1 = True  #410 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #410 (line in Coconut source)
                        _coconut_match_check_1 = None  #410 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, Right, 'Right', 1, ())  #410 (line in Coconut source)
            if _coconut_match_check_1:  #410 (line in Coconut source)
                x = _coconut_match_set_name_x  #410 (line in Coconut source)

                return x  #410 (line in Coconut source)

        if not _coconut_match_check_1:  #411 (line in Coconut source)
            if _coconut_match_args_len == 1:  #411 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #411 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #411 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Left, 'Left', 1)  # type: _coconut_matched_fields  #411 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #411 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_17[0]  #411 (line in Coconut source)
                        if not _coconut_match_kwargs:  #411 (line in Coconut source)
                            _coconut_match_check_1 = True  #411 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #411 (line in Coconut source)
                        _coconut_match_check_1 = None  #411 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, Left, 'Left', 1, ())  #411 (line in Coconut source)
            if _coconut_match_check_1:  #411 (line in Coconut source)
                err = _coconut_match_set_name_err  #411 (line in Coconut source)

                return err  #411 (line in Coconut source)


        if not _coconut_match_check_1:  #407 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def outcome', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #407 (line in Coconut source)
