#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4c3f7cd

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_warp_http2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of HTTP/2 in Network.Wai.Handler.Warp."""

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
import shutil  #4 (line in Coconut source)
import subprocess  #5 (line in Coconut source)
import time  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #15 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #15 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #15 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently  #16 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #17 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #18 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #19 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import NextTrailersMaker  #20 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Trailers  #20 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #21 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hRange  #21 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import ok200  #22 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #22 (line in Coconut source)
from prelude.Network.Wai import Request  #23 (line in Coconut source)
from prelude.Network.Wai import Response  #23 (line in Coconut source)
from prelude.Network.Wai import responseBuilder  #23 (line in Coconut source)
from prelude.Network.Wai import responseFile  #23 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #23 (line in Coconut source)
from prelude.Network.Wai import responseStream  #23 (line in Coconut source)
import prelude.Network.HTTP2.Client as C  #26 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameRSTStream  #27 (line in Coconut source)
from prelude.Network.HTTP2.Frame import ProtocolError  #27 (line in Coconut source)
import prelude.Network.Wai.Handler.Warp as Warp  #28 (line in Coconut source)
from prelude.Network.Wai.Handler.WarpTLS import runTLSSocket  #29 (line in Coconut source)
from prelude.Network.Wai.Handler.WarpTLS import tlsSettings  #29 (line in Coconut source)
from prelude.tests.helpers import certificate  #30 (line in Coconut source)
from prelude.tests.http2_helpers import asking  #31 (line in Coconut source)
from prelude.tests.http2_helpers import connected  #31 (line in Coconut source)
from prelude.tests.http2_helpers import data  #31 (line in Coconut source)
from prelude.tests.http2_helpers import described  #31 (line in Coconut source)
from prelude.tests.http2_helpers import eventually  #31 (line in Coconut source)
from prelude.tests.http2_helpers import exchanged  #31 (line in Coconut source)
from prelude.tests.http2_helpers import fields  #31 (line in Coconut source)
from prelude.tests.http2_helpers import frames_until  #31 (line in Coconut source)
from prelude.tests.http2_helpers import get  #31 (line in Coconut source)
from prelude.tests.http2_helpers import goodbye  #31 (line in Coconut source)
from prelude.tests.http2_helpers import headers  #31 (line in Coconut source)
from prelude.tests.http2_helpers import status_and_body  #31 (line in Coconut source)


_LINK = (mk(b"Link"), b"</style.css>; rel=preload")  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _plain(body: bytes) -> Response:  #50 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(  #50 (line in Coconut source)
        status200, [(hContentType, b"text/plain"),], body)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #50 (line in Coconut source)


def _described(req: Request) -> str:  #55 (line in Coconut source)
    return (f"{req.requestMethod.decode()} {req.httpVersion} {list(req.pathInfo)}"  #56 (line in Coconut source)
        + f" {req.rawQueryString.decode()} {req.isSecure}"  #57 (line in Coconut source)
        + f" {fromMaybe(b'', req.requestHeaderHost).decode()}")  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #55 (line in Coconut source)


@do  #62 (line in Coconut source)
@_coconut_lazy_annotated  #63 (line in Coconut source)
async def _whole(req: Request) -> IO[bytes]:  #63 (line in Coconut source)
    piece = await req.requestBody  #64 (line in Coconut source)
    return IO.__pure__(piece) if not piece else _whole(req).__fmap__((_coconut_left_section(_coconut.operator.add, piece)))  #65 (line in Coconut source)



@_coconut_tco  #68 (line in Coconut source)
def _last_trailers(piece: Maybe[bytes]) -> IO[T.Any]:  #68 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(  #68 (line in Coconut source)
        Trailers([(mk(b"x-end"), b"yes"),]) if  #69 (line in Coconut source)
        (isinstance)(piece, Nothing)  #70 (line in Coconut source)
        else NextTrailersMaker(_last_trailers))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_trailers)  #68 (line in Coconut source)


@do  #75 (line in Coconut source)
@_coconut_lazy_annotated  #76 (line in Coconut source)
async def _raising(write: T.Any, flush: IO) -> IO[T.Any]:  #76 (line in Coconut source)
    await write(b"some of it")  #77 (line in Coconut source)
    await flush  #78 (line in Coconut source)
    raise ValueError("no more")  #79 (line in Coconut source)



@_coconut_tco  #82 (line in Coconut source)
def _app(folder: T.Any, req: Request, respond: T.Any) -> IO[T.Any]:  #82 (line in Coconut source)
    style = str(folder / "style.css")  #83 (line in Coconut source)
    _coconut_case_match_to_0 = list(req.pathInfo)  #84 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #85 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #85 (line in Coconut source)
        if TYPE_CHECKING:  #85 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #85 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #85 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "request"):  #85 (line in Coconut source)
            _coconut_case_match_check_0 = True  #85 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #85 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["request"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #85 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #85 (line in Coconut source)
        return _coconut_tail_call_of(respond)(_plain(_described(req).encode()))  #86 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #87 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #87 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #87 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "echo"):  #87 (line in Coconut source)
                _coconut_case_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #87 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["echo"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #87 (line in Coconut source)
            return _coconut_tail_call_of(_whole(req).__bind__)(lambda body: respond(_plain(body)))  #88 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #89 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #89 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #89 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "length"):  #89 (line in Coconut source)
                _coconut_case_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #89 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["length"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #89 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #89 (line in Coconut source)
            return _coconut_tail_call_of(respond)(_plain(repr(req.requestBodyLength).encode()))  #90 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #91 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #91 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #91 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "stream"):  #91 (line in Coconut source)
                _coconut_case_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #91 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["stream"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #91 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseStream(ok200, [], lambda write, flush:  #92 (line in Coconut source)
                ((seqM)((seqM)(write(byteString(b"first ")), flush), write(b"second")))))  #93 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #95 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #95 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #95 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "file"):  #95 (line in Coconut source)
                _coconut_case_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #95 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["file"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #95 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseFile(ok200, [], style, nothing))  #96 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #97 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #97 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #97 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "no-file"):  #97 (line in Coconut source)
                _coconut_case_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #97 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["no-file"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #97 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseFile(ok200, [], str(folder / "missing"), nothing))  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #99 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #99 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #99 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "push"):  #99 (line in Coconut source)
                _coconut_case_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #99 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["push"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
            push = Warp.defaultPushPromise._replace(  #100 (line in Coconut source)
                promisedPath=b"/style.css",  #101 (line in Coconut source)
                promisedFile=style,  #102 (line in Coconut source)
                promisedResponseHeaders=[(hContentType, b"text/css"),])  #103 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(Warp.setHTTP2Data(req, Just(  #105 (line in Coconut source)
                Warp.defaultHTTP2Data._replace(http2dataPushPromise=[push,]))),  #106 (line in Coconut source)
                respond(_plain(b"pushing")))  #107 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #108 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "trailers"):  #108 (line in Coconut source)
                _coconut_case_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #108 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["trailers"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(Warp.modifyHTTP2Data(req, lambda _before: Just(  #109 (line in Coconut source)
                Warp.defaultHTTP2Data._replace(http2dataTrailers=_last_trailers))),  #110 (line in Coconut source)
                respond(_plain(b"with an end")))  #111 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #112 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #112 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "hints"):  #112 (line in Coconut source)
                _coconut_case_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #112 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["hints"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(req.requestSendEarlyHints([_LINK,]), respond(_plain(b"styled")))  #113 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #114 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #114 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "slow"):  #114 (line in Coconut source)
                _coconut_case_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #114 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["slow"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(threadDelay(300000), respond(_plain(b"slow")))  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #116 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #116 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #116 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "raise"):  #116 (line in Coconut source)
                _coconut_case_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #116 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["raise"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #116 (line in Coconut source)
            raise ValueError("as asked")  #117 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #118 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #118 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "raise-body"):  #118 (line in Coconut source)
                _coconut_case_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #118 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["raise-body"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseStream(ok200, [], _raising))  #119 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #120 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #120 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "silent"):  #120 (line in Coconut source)
                _coconut_case_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #120 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["silent"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #120 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(())  #121 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #122 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #122 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #122 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "connection"):  #122 (line in Coconut source)
                _coconut_case_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #122 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["connection"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #122 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseBuilder(  #123 (line in Coconut source)
                ok200,  #124 (line in Coconut source)
                [(mk(b"Connection"), b"close"), (mk(b"X-Mine"), b"1")],  #125 (line in Coconut source)
                byteString(b"")))  #126 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #128 (line in Coconut source)
        return _coconut_tail_call_of(respond)(_plain(b"Hello!"))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_app)  #82 (line in Coconut source)


@pytest.fixture  #132 (line in Coconut source)
def folder(tmp_path):  #133 (line in Coconut source)
    (tmp_path / "style.css").write_bytes(b"body { color: teal }")  #134 (line in Coconut source)
    return tmp_path  #135 (line in Coconut source)



@pytest.fixture  #138 (line in Coconut source)
def told():  #139 (line in Coconut source)
    return []  #140 (line in Coconut source)



@pytest.fixture  #143 (line in Coconut source)
def server(folder, told):  #144 (line in Coconut source)
    settings = ((Warp.setServerPushLogger)(lambda req, path, size: IO(lambda: ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := told.append(("push", req.rawPathInfo, path, size))) else () if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else () if (__coconut_none_coalesce_0__ := told.append(("push", req.rawPathInfo, path, size))) is None else __coconut_none_coalesce_0__)), (Warp.setLogger)(lambda req, status, size: IO(lambda: ((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := told.append((req.rawPathInfo, status.statusCode, size))) else () if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else () if (__coconut_none_coalesce_1__ := told.append((req.rawPathInfo, status.statusCode, size))) is None else __coconut_none_coalesce_1__)), (Warp.setOnException)(lambda _, err: IO(lambda: ((__coconut_none_coalesce_2__ if (__coconut_none_coalesce_2__ := told.append(repr(err))) else () if __coconut_none_coalesce_2__ is None else __coconut_none_coalesce_2__) if TYPE_CHECKING else () if (__coconut_none_coalesce_2__ := told.append(repr(err))) is None else __coconut_none_coalesce_2__)), Warp.defaultSettings))))  # NOQA (so that tests can look at it)  # NOQA (as above)  # NOQA (as above)  #145 (line in Coconut source)
    port, sock = unIO(Warp.openFreePort())  #155 (line in Coconut source)
    thread = unIO(forkIO(Warp.runSettingsSocket(settings, sock, _coconut_partial(_app, folder))))  #156 (line in Coconut source)
    yield port  #157 (line in Coconut source)
    unIO(killThread(thread))  #158 (line in Coconut source)



@_coconut_tco  #161 (line in Coconut source)
def _asked(  #161 (line in Coconut source)
    port: int,  #162 (line in Coconut source)
    *paths: bytes) -> _coconut.typing.Sequence[T.Any]:  #163 (line in Coconut source)
    return _coconut_tail_call_of(asking)(port, lambda send, _aux: mapConcurrently(  #164 (line in Coconut source)
        lambda path: send(get(path), status_and_body), list(paths)))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asked)  #161 (line in Coconut source)


def test_requests(server, told):  #169 (line in Coconut source)
    assert _asked(  #170 (line in Coconut source)
        server,  #171 (line in Coconut source)
        b"/request?a=1&b",  #172 (line in Coconut source)
        b"/stream",  #173 (line in Coconut source)
        b"/file",  #174 (line in Coconut source)
        b"/no-file",  #175 (line in Coconut source)
        b"/other",  #176 (line in Coconut source)
        b"/length"  #177 (line in Coconut source)
        ) == [  #178 (line in Coconut source)
        (200, b"GET HTTP/2.0 ['request'] ?a=1&b False localhost"),  #179 (line in Coconut source)
        (200, b"first second"),  #180 (line in Coconut source)
        (200, b"body { color: teal }"),  #181 (line in Coconut source)
        (404, b"File not found"),  #182 (line in Coconut source)
        (200, b"Hello!"),  #183 (line in Coconut source)
        (200, b"KnownLength(size=0)")]  #184 (line in Coconut source)
    assert sorted((path for path, _, _ in told)) == [  #186 (line in Coconut source)
        b"/file", b"/length", b"/no-file", b"/other", b"/request", b"/stream"]  #187 (line in Coconut source)



@pytest.mark.parametrize("size", (0, 1, 70000, 400000))  #191 (line in Coconut source)
def test_bodies(server, size):  #192 (line in Coconut source)
    body = bytes((i % 251 for i in range(size)))  #193 (line in Coconut source)
    assert asking(server, lambda send, _aux: send(  #194 (line in Coconut source)
        C.requestBuilder(b"POST", b"/echo", [], byteString(body)), status_and_body  #195 (line in Coconut source)
        )) == (200, body)  #196 (line in Coconut source)



def test_many_requests(server):  #199 (line in Coconut source)
    began = time.monotonic()  #200 (line in Coconut source)
    assert _asked(server, *(b"/slow",) * 10) == [(200, b"slow"),] * 10  #201 (line in Coconut source)
    # (they don't wait for each other)
    assert time.monotonic() - began < 2.5  #203 (line in Coconut source)



@pytest.mark.parametrize("given, status, body", (  #206 (line in Coconut source)
    ([(hRange, b"bytes=7-11"),], 206, b"color"),  #207 (line in Coconut source)
    ([(hRange, b"bytes=100-"),], 416, b""),  #208 (line in Coconut source)
    ([(mk(b"If-Modified-Since"), b"Fri, 01 Jan 2100 00:00:00 GMT"),], 304, b"")))  #209 (line in Coconut source)
def test_parts_of_files(server, given, status, body):  #211 (line in Coconut source)
    assert asking(server, lambda send, _aux: send(  #212 (line in Coconut source)
        get(b"/file", b"GET", *given), status_and_body  #213 (line in Coconut source)
        )) == (status, body)  #214 (line in Coconut source)



def _headers_of(res: C.Response) -> T.Any:  #217 (line in Coconut source)
    return {token.tokenKey: value for token, value in C.responseHeaders(res)[0]}  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers_of)  #217 (line in Coconut source)


def test_headers(server):  #222 (line in Coconut source)
    """The server adds its own, and those that are about connections are left out."""  #223 (line in Coconut source)

    @_coconut_tco  #225 (line in Coconut source)
    def asked(path: bytes, method: bytes=b"GET") -> T.Any:  #225 (line in Coconut source)
        return _coconut_tail_call_of(asking)(  #225 (line in Coconut source)
            server, lambda send, _aux: send(  #226 (line in Coconut source)
                get(path, method),  #227 (line in Coconut source)
                lambda res: status_and_body(res).__fmap__(_coconut_partial((_coconut_comma_op), _headers_of(res)))))  #228 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked, None, lambda: {"bytes": lambda: bytes, "T": lambda: T})  #225 (line in Coconut source)


    given, (_, _) = asked(b"/connection")  #232 (line in Coconut source)
    assert given[mk(b"x-mine")] == b"1" and mk(b"connection") not in given  #233 (line in Coconut source)
    assert given[mk(b"server")].startswith(b"Warp/") and mk(b"date") in given  #234 (line in Coconut source)
    file, answer = asked(b"/file", b"HEAD")  #235 (line in Coconut source)
    assert answer == (200, b"") and file[mk(b"content-length")] == b"20"  #236 (line in Coconut source)
    assert mk(b"last-modified") in file  #237 (line in Coconut source)
    assert asked(b"/other", b"HEAD")[1] == (200, b"")  #238 (line in Coconut source)



def test_push(server, told):  #241 (line in Coconut source)
    """A file that's sent before it's asked for."""  #242 (line in Coconut source)

    @do  #244 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #245 (line in Coconut source)
    async def client(send: T.Any, _aux: T.Any) -> IO[T.Any]:  #245 (line in Coconut source)
        page = await send(get(b"/push"), status_and_body)  #246 (line in Coconut source)
        style = await send(get(b"/style.css"), status_and_body)  #247 (line in Coconut source)
        return IO.__pure__((page, style))  #248 (line in Coconut source)


    assert asking(server, client) == ((200, b"pushing"), (200, b"body { color: teal }"))  #250 (line in Coconut source)
    assert eventually(lambda: len(told) >= 2)  #251 (line in Coconut source)
    assert told == [(b"/push", 200, nothing), ("push", b"/push", b"/style.css", 20)]  #252 (line in Coconut source)



def test_trailers(server):  #255 (line in Coconut source)
    @do  #256 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"C": lambda: not TYPE_CHECKING and C, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #257 (line in Coconut source)
    async def read(res: C.Response) -> IO[T.Any]:  #257 (line in Coconut source)
        answer = await status_and_body(res)  #258 (line in Coconut source)
        trailers: T.Any = await C.getResponseTrailers(res)  #259 (line in Coconut source)
        return IO.__pure__((answer, [(t.tokenKey, v) for t, v in trailers.x[0]]))  #260 (line in Coconut source)


    assert asking(server, lambda send, _aux: send(get(b"/trailers"), read)) == (  #262 (line in Coconut source)
        (200, b"with an end"), [(mk(b"x-end"), b"yes"),])  #263 (line in Coconut source)



def test_exceptions(server, told):  #267 (line in Coconut source)
    assert _asked(server, b"/raise", b"/silent") == [(500, b"Something went wrong"),] * 2  #268 (line in Coconut source)
    assert sorted(  #269 (line in Coconut source)
        (event for event in told if (_coconut.isinstance)(event, str))  #270 (line in Coconut source)
        ) == [  #271 (line in Coconut source)
        "RuntimeError(\"the application didn't respond\")", "ValueError('as asked')"]  #272 (line in Coconut source)
    told.clear()  # NOQA (a list for this)  #274 (line in Coconut source)
    # (whether what came before gets there is up to chance)
    with connected(server, headers(1, *fields(b"/raise-body"))) as sock:  #276 (line in Coconut source)
        got = frames_until(sock, lambda f: f[0] == FrameRSTStream)  #277 (line in Coconut source)
    assert described(got[-1]) == "RST_STREAM 1 InternalError"  #278 (line in Coconut source)
    assert eventually(lambda: "ValueError('no more')" in told)  #279 (line in Coconut source)



def test_clients_that_go_away(server, told):  #282 (line in Coconut source)
    """Nobody has to be told about them."""  #283 (line in Coconut source)
    with connected(server, headers(1, *fields(b"/slow"))) as sock:  #284 (line in Coconut source)
        frames_until(sock, const(True))  #285 (line in Coconut source)
    time.sleep(0.5)  #286 (line in Coconut source)
    assert [event for event in told if (_coconut.isinstance)(event, str)] == []  #287 (line in Coconut source)



def test_bad_frames(server, told):  #290 (line in Coconut source)
    assert goodbye(exchanged(server, data(1, b"what's this?")))[0] == ProtocolError  #291 (line in Coconut source)
    assert eventually(lambda: told)  #292 (line in Coconut source)
    assert _asked(server, b"/other") == [(200, b"Hello!"),]  #293 (line in Coconut source)



@contextlib.contextmanager  #296 (line in Coconut source)
@_coconut_lazy_annotated  #297 (line in Coconut source)
def _warp(  #297 (line in Coconut source)
    settings: Warp.Settings,  #298 (line in Coconut source)
    app: T.Any,  #299 (line in Coconut source)
    run: T.Any=Warp.runSettingsSocket  #300 (line in Coconut source)
    ) -> T.Any:  #301 (line in Coconut source)
    port, sock = unIO(Warp.openFreePort())  #302 (line in Coconut source)
    thread = unIO(forkIO(run(settings, sock, app)))  #303 (line in Coconut source)
    try:  #304 (line in Coconut source)
        yield port  #305 (line in Coconut source)
    finally:  #306 (line in Coconut source)
        unIO(killThread(thread))  #307 (line in Coconut source)



def test_disabled(folder):  #310 (line in Coconut source)
    settings = (Warp.setOnException)(  #311 (line in Coconut source)
        lambda _, _err: IO.__pure__(()),  #312 (line in Coconut source)
        (Warp.setHTTP2Disabled)(Warp.defaultSettings))  #311 (line in Coconut source)
    with _warp(settings, _coconut_partial(_app, folder)) as port:  #314 (line in Coconut source)
        with connected(port) as sock:  #315 (line in Coconut source)
            assert sock.recv(100).startswith(b"HTTP/1.1 400 ")  #316 (line in Coconut source)



def test_shutdown(folder):  #319 (line in Coconut source)
    """Requests that came in time are answered, and no others."""  #320 (line in Coconut source)
    stops: T.List[IO[T.Any]] = []  #321 (line in Coconut source)
    settings = (Warp.setInstallShutdownHandler)(lambda stop: IO(lambda: ((__coconut_none_coalesce_3__ if (__coconut_none_coalesce_3__ := stops.append(stop)) else () if __coconut_none_coalesce_3__ is None else __coconut_none_coalesce_3__) if TYPE_CHECKING else () if (__coconut_none_coalesce_3__ := stops.append(stop)) is None else __coconut_none_coalesce_3__)), Warp.defaultSettings)  # NOQA (so that the test can stop it)  #322 (line in Coconut source)
    with _warp(settings, _coconut_partial(_app, folder)) as port:  #325 (line in Coconut source)
        with connected(port, headers(1, *fields(b"/slow"))) as sock:  #326 (line in Coconut source)
            time.sleep(0.1)  #327 (line in Coconut source)
            unIO(stops[0])  #328 (line in Coconut source)
            got = frames_until(sock, const(False))  #329 (line in Coconut source)
    about = [d for d in map(described, got) if d is not None]  #330 (line in Coconut source)
    assert about[0] == "GOAWAY 2147483647 NoError" and about[-1] == "GOAWAY 1 NoError"  #331 (line in Coconut source)
    # (the other GOAWAY can come anywhere between those)
    assert [d for d in about if not d.startswith("GOAWAY")] == [  #333 (line in Coconut source)
        "HEADERS 1", "DATA 1 4 END_STREAM"]  #334 (line in Coconut source)



def test_timeout(folder):  #338 (line in Coconut source)
    settings = (Warp.setTimeout)(1, Warp.defaultSettings)  #339 (line in Coconut source)
    with _warp(settings, _coconut_partial(_app, folder)) as port:  #340 (line in Coconut source)
        began = time.monotonic()  #341 (line in Coconut source)
        with connected(port) as sock:  #342 (line in Coconut source)
            frames_until(sock, const(False))  #343 (line in Coconut source)
        assert 0.7 < time.monotonic() - began < 8  #344 (line in Coconut source)


# With curl, which has nghttp2:



def _curl_has_http2() -> bool:  #350 (line in Coconut source)
    return shutil.which("curl") is not None and b"HTTP2" in (  #350 (line in Coconut source)
        subprocess.run(["curl", "--version"], capture_output=True).stdout)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_curl_has_http2)  #350 (line in Coconut source)


needs_curl = pytest.mark.skipif(  #355 (line in Coconut source)
    not _curl_has_http2(), reason="there's no curl that knows HTTP/2")  #356 (line in Coconut source)


def _curl(*args: str) -> bytes:  #360 (line in Coconut source)
    return subprocess.run(  #360 (line in Coconut source)
        ["curl", "-sS", "--noproxy", "*", "--max-time", "60", *args],  #361 (line in Coconut source)
        capture_output=True,  #362 (line in Coconut source)
        check=True  #363 (line in Coconut source)
        ).stdout  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_curl)  #360 (line in Coconut source)


@needs_curl  #367 (line in Coconut source)
def test_curl(server):  #368 (line in Coconut source)
    url = f"http://localhost:{server}"  #369 (line in Coconut source)
    http2 = _coconut_partial(_curl, "--http2-prior-knowledge")  #370 (line in Coconut source)
    assert http2(f"{url}/request?x") == (  #371 (line in Coconut source)
        f"GET HTTP/2.0 ['request'] ?x False localhost:{server}".encode())  #372 (line in Coconut source)
    assert http2("-d", "some data", f"{url}/echo") == b"some data"  #374 (line in Coconut source)
    assert http2(f"{url}/stream", f"{url}/file") == b"first secondbody { color: teal }"  #375 (line in Coconut source)
    assert _curl(f"{url}/request").startswith(b"GET HTTP/1.1")  #376 (line in Coconut source)



@needs_curl  #379 (line in Coconut source)
def test_early_hints(server):  #380 (line in Coconut source)
    hints = [  #381 (line in Coconut source)
        _curl("-i", version, f"http://localhost:{server}/hints")  #382 (line in Coconut source)
        for version in ("--http1.1", "--http2-prior-knowledge")]  #383 (line in Coconut source)
    assert all((b" 103 " in got and got.endswith(b"styled") for got in hints))  #385 (line in Coconut source)
    assert all((b"\r\nlink: " in got.lower() for got in hints))  #386 (line in Coconut source)



@needs_curl  #389 (line in Coconut source)
def test_tls(folder, tmp_path):  #390 (line in Coconut source)
    cert, key = certificate(tmp_path)  #391 (line in Coconut source)
    run = _coconut_partial(runTLSSocket, tlsSettings(cert, key))  #392 (line in Coconut source)
    settings = Warp.defaultSettings  #393 (line in Coconut source)
    with _warp(settings, _coconut_partial(_app, folder), run) as port:  #394 (line in Coconut source)
        url = f"https://localhost:{port}"  #395 (line in Coconut source)
        curl = _coconut_partial(_curl, "--cacert", cert)  #396 (line in Coconut source)
        assert curl(f"{url}/request") == (  #397 (line in Coconut source)
            f"GET HTTP/2.0 ['request']  True localhost:{port}".encode())  #398 (line in Coconut source)
        assert curl("--http1.1", f"{url}/request").startswith(b"GET HTTP/1.1")  #400 (line in Coconut source)
        # (a large body both ways at once, which TLS makes harder)
        (tmp_path / "large").write_bytes(bytes(range(256)) * 4000)  #402 (line in Coconut source)
        assert curl("--data-binary", f"@{tmp_path / 'large'}", f"{url}/echo") == (  #403 (line in Coconut source)
            bytes(range(256)) * 4000)  #404 (line in Coconut source)
    with _warp(Warp.setHTTP2Disabled(settings), _coconut_partial(_app, folder), run) as other:  #406 (line in Coconut source)
        assert _curl("--cacert", cert, f"https://localhost:{other}/request").startswith(  #407 (line in Coconut source)
            b"GET HTTP/1.1")  #408 (line in Coconut source)
