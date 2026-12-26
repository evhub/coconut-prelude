#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x28c07e9f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Network/Wai/Middleware/RequestLogger/JSON.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Middleware.RequestLogger.JSON (from the wai-extra package): a log
with a line of JSON for each request.

    mkRequestLogger(defaultRequestLoggerSettings._replace(
        outputFormat=CustomOutputFormatWithDetailsAndHeaders(formatAsJSONWithHeaders)
    ))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.Data.Aeson import Value  #13 (line in Coconut source)
from prelude.Data.Aeson import encode  #13 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #13 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #14 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDiffTimeToSeconds  #14 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import HeaderName  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hCookie  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hSetCookie  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #16 (line in Coconut source)
from prelude.Network.Wai import KnownLength  #17 (line in Coconut source)
from prelude.Network.Wai import Request  #17 (line in Coconut source)


@_coconut_tco  #20 (line in Coconut source)
def formatAsJSON(  #20 (line in Coconut source)
    now: str,  #21 (line in Coconut source)
    req: Request,  #22 (line in Coconut source)
    status: Status,  #23 (line in Coconut source)
    size: Maybe[int],  #24 (line in Coconut source)
    took: NominalDiffTime,  #25 (line in Coconut source)
    body: bytes,  #26 (line in Coconut source)
    response: bytes  #27 (line in Coconut source)
    ) -> str:  #28 (line in Coconut source)
    """
    formatAsJSON :: OutputFormatterWithDetails
    -- which has the response's body too, if it's an error
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(_line)(now, req, took, body, _response(status, size, response))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatAsJSON)  #20 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def formatAsJSONWithHeaders(  #36 (line in Coconut source)
    now: str,  #37 (line in Coconut source)
    req: Request,  #38 (line in Coconut source)
    status: Status,  #39 (line in Coconut source)
    size: Maybe[int],  #40 (line in Coconut source)
    took: NominalDiffTime,  #41 (line in Coconut source)
    body: bytes,  #42 (line in Coconut source)
    response: bytes,  #43 (line in Coconut source)
    headers: _coconut.typing.Sequence[Header]  #44 (line in Coconut source)
    ) -> str:  #45 (line in Coconut source)
    """
    formatAsJSONWithHeaders :: OutputFormatterWithDetailsAndHeaders
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(_line)(  #49 (line in Coconut source)
        now,  #50 (line in Coconut source)
        req,  #51 (line in Coconut source)
        took,  #52 (line in Coconut source)
        body,  #53 (line in Coconut source)
        {**_response(status, size, response), "headers": _headers(hSetCookie, headers)})  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatAsJSONWithHeaders)  #36 (line in Coconut source)


def _line(  #58 (line in Coconut source)
    now: str,  #59 (line in Coconut source)
    req: Request,  #60 (line in Coconut source)
    took: NominalDiffTime,  #61 (line in Coconut source)
    body: bytes,  #62 (line in Coconut source)
    response: T.Any  #63 (line in Coconut source)
    ) -> str:  #64 (line in Coconut source)
    return (  #65 (line in Coconut source)
        encode({  #66 (line in Coconut source)
                "request": requestToJSON(req, body, Just(took)),  #68 (line in Coconut source)
                "response": response,  #69 (line in Coconut source)
                "time": now}  #70 (line in Coconut source)
        ).decode()  #72 (line in Coconut source)
        + "\n")  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #58 (line in Coconut source)


def _response(  #77 (line in Coconut source)
    status: Status,  #78 (line in Coconut source)
    size: Maybe[int],  #79 (line in Coconut source)
    response: bytes  #80 (line in Coconut source)
    ) -> T.Dict[str, T.Any]:  #81 (line in Coconut source)
    return {"status": status.statusCode,  #82 (line in Coconut source)
        "size": size,  #83 (line in Coconut source)
        "body": _text(response) if status.statusCode >= 400 else None}  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_response)  #77 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def requestToJSON(req: Request, body: bytes, took: Maybe[NominalDiffTime]) -> Value:  #88 (line in Coconut source)
    """
    requestToJSON :: Request -> [ByteString] -> Maybe NominalDiffTime -> Value
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(toJSON)({  #92 (line in Coconut source)
        "method": _text(req.requestMethod),  #93 (line in Coconut source)
        "path": _text(req.rawPathInfo),  #94 (line in Coconut source)
        "queryString": [  #95 (line in Coconut source)
            [_text(name), maybe(None, _text, value)] for name, value in req.queryString],  #96 (line in Coconut source)
        "size": req.requestBodyLength.size if (isinstance)(req.requestBodyLength, KnownLength) else "Unknown",  #98 (line in Coconut source)
        "body": _text(body),  #99 (line in Coconut source)
        "remoteHost": {"port": req.remoteHost.port, "hostAddress": req.remoteHost.host},  #100 (line in Coconut source)
        "httpVersion": f"{req.httpVersion.httpMajor}.{req.httpVersion.httpMinor}",  #101 (line in Coconut source)
        "headers": _headers(hCookie, req.requestHeaders),  #102 (line in Coconut source)
        **maybe({},  #103 (line in Coconut source)
            lambda t: {"durationMs": round(float(nominalDiffTimeToSeconds(t)) * 1000, 2)},  #105 (line in Coconut source)
            took)})  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestToJSON)  #88 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _text(s: bytes) -> str:  #111 (line in Coconut source)
    return _coconut_tail_call_of(s.decode)("utf-8", "replace")  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #111 (line in Coconut source)


def _headers(secret: HeaderName, headers: _coconut.typing.Sequence[Header]) -> T.Any:  #114 (line in Coconut source)
    """All of them, but not what's in cookies."""  #115 (line in Coconut source)
    return [  #116 (line in Coconut source)
        [_text(name.original), "-RDCT-" if name == secret else _text(value)]  #117 (line in Coconut source)
        for name, value in headers]  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers)  #114 (line in Coconut source)


__all__ = [  #122 (line in Coconut source)
    "formatAsJSON",  #123 (line in Coconut source)
    "formatAsJSONWithHeaders",  #124 (line in Coconut source)
    "requestToJSON"]  #125 (line in Coconut source)
