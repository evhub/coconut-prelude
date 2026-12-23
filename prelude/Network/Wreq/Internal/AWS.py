#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x94d1f159

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../prelude-source/Network/Wreq/Internal/AWS.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wreq.Internal.AWS: signs requests to Amazon's services (Signature
Version 4).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
import datetime as _datetime  #7 (line in Coconut source)
import re as _re  #8 (line in Coconut source)

from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Crypto.Hash import SHA256  #13 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #13 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import hmac  #14 (line in Coconut source)
from prelude.Data.ByteArray import convert  #15 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #16 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import _host_and_port  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import _replace_header  #17 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import _simplify  #18 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import HeaderName  #19 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_header  #19 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAuthorization  #19 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hHost  #19 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import parseSimpleQuery  #20 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import urlEncode  #20 (line in Coconut source)
from prelude.Network.Wreq.Types import AWSAuthVersion  #21 (line in Coconut source)


_hDate: HeaderName = mk(b"X-Amz-Date")  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)
_hContentHash: HeaderName = mk(b"X-Amz-Content-Sha256")  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def _hex_hash(s: bytes) -> bytes:  #28 (line in Coconut source)
    return _coconut_tail_call_of(show(hashWith(SHA256(), s)).encode)()  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hex_hash)  #28 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def _body_of(req: Request) -> bytes:  #31 (line in Coconut source)
    _coconut_case_match_to_0 = _simplify(req.requestBody)  #32 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #33 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #33 (line in Coconut source)
        contents = _coconut_sentinel  #33 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #33 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #33 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_0[0]  #33 (line in Coconut source)
            _coconut_case_match_check_0 = True  #33 (line in Coconut source)
    if _coconut_case_match_check_0:  #33 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #33 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #33 (line in Coconut source)
        return contents  #33 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #34 (line in Coconut source)
        if TYPE_CHECKING:  #34 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #34 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #34 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #34 (line in Coconut source)
                _coconut_case_match_check_0 = True  #34 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #34 (line in Coconut source)
            return _coconut_tail_call_of(_raise_streamed)()  #34 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #32 (line in Coconut source)
        if TYPE_CHECKING:  #32 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #32 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #32 (line in Coconut source)
                _coconut.match_already_handled()  #32 (line in Coconut source)
            else:  #32 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #32 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #32 (line in Coconut source)

    raise _coconut_MatchError('match _simplify(req.requestBody):', _coconut_case_match_to_0)  #32 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_of)  #31 (line in Coconut source)


def _raise_streamed() -> T.NoReturn:  #37 (line in Coconut source)
    raise ValueError("signing a request to AWS needs its whole body, not a stream")  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_streamed)  #37 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def signRequest(version: AWSAuthVersion, key: bytes, secret: bytes, req: Request) -> IO[Request]:  #41 (line in Coconut source)
    """
    signRequest :: AWSAuthVersion -> ByteString -> ByteString -> Request -> IO Request
    -- the service and region are found from the host
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(signRequestFull)(version, key, secret, nothing, req)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signRequest)  #41 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def signRequestFull(  #49 (line in Coconut source)
    version: AWSAuthVersion,  #50 (line in Coconut source)
    key: bytes,  #51 (line in Coconut source)
    secret: bytes,  #52 (line in Coconut source)
    service_and_region: Maybe[(_coconut.typing.Tuple[bytes, bytes])],  #53 (line in Coconut source)
    req: Request,  #54 (line in Coconut source)
    ) -> IO[Request]:  #55 (line in Coconut source)
    """
    signRequestFull :: AWSAuthVersion -> ByteString -> ByteString -> Maybe (ByteString, ByteString) -> Request -> IO Request
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sign(_datetime.datetime.now(_datetime.timezone.utc), key, secret, service_and_region, req))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signRequestFull)  #49 (line in Coconut source)


def _canonical(service: bytes, req: Request, headers: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])], body_hash: bytes) -> bytes:  #62 (line in Coconut source)
    """Everything about a request that's signed."""  #63 (line in Coconut source)
    _coconut_where_path_0 = (  #74 (line in Coconut source)
        req.path if service == b"s3"  #75 (line in Coconut source)
        else b"/".join((urlEncode(True, part) for part in req.path.split(b"/")))  #76 (line in Coconut source)
        ) or b"/"  #77 (line in Coconut source)
    _coconut_where_query_0 = sorted(  #78 (line in Coconut source)
        ((urlEncode(True, name), urlEncode(True, value)) for name, value in parseSimpleQuery(req.queryString)))  #79 (line in Coconut source)


    return b"\n".join((  #64 (line in Coconut source)
        req.method,  #65 (line in Coconut source)
        _coconut_where_path_0,  #66 (line in Coconut source)
        b"&".join((b"%b=%b" % pair for pair in _coconut_where_query_0)),  #67 (line in Coconut source)
        *(name + b":" + value for name, value in headers),  #68 (line in Coconut source)
        b"",  #69 (line in Coconut source)
        b";".join((name for name, _value in headers)),  #70 (line in Coconut source)
        body_hash))  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_canonical)  #62 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _sign(  #83 (line in Coconut source)
    now: _datetime.datetime,  #84 (line in Coconut source)
    key: bytes,  #85 (line in Coconut source)
    secret: bytes,  #86 (line in Coconut source)
    service_and_region: Maybe[(_coconut.typing.Tuple[bytes, bytes])],  #87 (line in Coconut source)
    req: Request,  #88 (line in Coconut source)
    ) -> Request:  #89 (line in Coconut source)
    """The request, signed at a time."""  #90 (line in Coconut source)
    host = req.host if req.port == (443 if req.secure else 80) else _host_and_port(req)  #91 (line in Coconut source)
    service, region = maybe(_service_and_region(req.host), ident, service_and_region)  #92 (line in Coconut source)
    stamp = now.strftime("%Y%m%dT%H%M%SZ").encode()  #93 (line in Coconut source)
    body_hash = _hex_hash(_body_of(req))  #94 (line in Coconut source)
    dated = _replace_header(_hDate, stamp, req._replace(requestHeaders=[*map(_to_header, req.requestHeaders),]))  #95 (line in Coconut source)
    ready = _replace_header(_hContentHash, body_hash, dated) if service == b"s3" else dated  #96 (line in Coconut source)
    headers = sorted(  #97 (line in Coconut source)
        ((name.foldedCase, _re.sub(br"[ \t]+", b" ", value.strip()))  #98 (line in Coconut source)
        for name, value in [(hHost, host), *(header for header in ready.requestHeaders if header[0] != hHost)]))  #99 (line in Coconut source)
    scope = b"/".join((stamp[:8], region, service, b"aws4_request"))  #101 (line in Coconut source)
    to_sign = b"\n".join((  #102 (line in Coconut source)
        b"AWS4-HMAC-SHA256",  #103 (line in Coconut source)
        stamp,  #104 (line in Coconut source)
        scope,  #105 (line in Coconut source)
        _hex_hash(_canonical(service, ready, headers, body_hash))))  #106 (line in Coconut source)
    signing_key = reduce(  #108 (line in Coconut source)
        lambda so_far, part: convert(hmac(SHA256(), so_far, part)),  #109 (line in Coconut source)
        (stamp[:8], region, service, b"aws4_request"),  #110 (line in Coconut source)
        b"AWS4" + secret)  #111 (line in Coconut source)
    authorization = b", ".join((  #113 (line in Coconut source)
        b"AWS4-HMAC-SHA256 Credential=%b/%b" % (key, scope),  #114 (line in Coconut source)
        b"SignedHeaders=" + b";".join((name for name, _value in headers)),  #115 (line in Coconut source)
        b"Signature=" + convert(hmac(SHA256(), signing_key, to_sign)).hex().encode()))  #116 (line in Coconut source)
    return _coconut_tail_call_of(_replace_header)(hAuthorization, authorization, ready)  #118 (line in Coconut source)


#: the services that are the same everywhere
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #83 (line in Coconut source)


_NO_REGION = frozenset({b"iam", b"sts", b"importexport", b"route53", b"cloudfront"})  #122 (line in Coconut source)
_DEFAULT_REGION = b"us-east-1"  #123 (line in Coconut source)


if TYPE_CHECKING:  #126 (line in Coconut source)
    def _service_and_region(host: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #126 (line in Coconut source)
        """From the name of a host, such as dynamodb.us-west-2.amazonaws.com."""  #126 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    @_coconut_match_params('0 host', {"host": 'bytes', "return": '(_coconut.typing.Tuple[bytes, bytes])'})  #126 (line in Coconut source)
    def _service_and_region(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
        """From the name of a host, such as dynamodb.us-west-2.amazonaws.com."""  #126 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #126 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #126 (line in Coconut source)
        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #129 (line in Coconut source)
                host = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #129 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_2  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                host = _coconut_match_set_name_host  #129 (line in Coconut source)
                if host.endswith((b".s3.amazonaws.com", b".s3-external-1.amazonaws.com")):  #129 (line in Coconut source)

                    return (b"s3", _DEFAULT_REGION)  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut_match_check_0 = False  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #130 (line in Coconut source)
                host = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #130 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_3  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                host = _coconut_match_set_name_host  #130 (line in Coconut source)
                if host in (b"s3.amazonaws.com", b"s3-external-1.amazonaws.com"):  #130 (line in Coconut source)

                    return (b"s3", _DEFAULT_REGION)  #130 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut_match_check_0 = False  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #131 (line in Coconut source)
                host = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #131 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_4  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                host = _coconut_match_set_name_host  #131 (line in Coconut source)
                if b".s3-" in host:  #131 (line in Coconut source)

                    return (b"s3", host.rpartition(b".s3-")[2].split(b".")[0])  #131 (line in Coconut source)
                else:  #131 (line in Coconut source)
                    _coconut_match_check_0 = False  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #132 (line in Coconut source)
                host = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #132 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_5  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                host = _coconut_match_set_name_host  #132 (line in Coconut source)
                if host.startswith(b"s3-"):  #132 (line in Coconut source)

                    return (b"s3", host[3:].split(b".")[0])  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_0 = False  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #133 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #133 (line in Coconut source)
                host = _coconut_sentinel  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #133 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_6  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                host = _coconut_match_set_name_host  #133 (line in Coconut source)
                if b".s3." in host:  #133 (line in Coconut source)

                    return (b"s3", host.rpartition(b".s3.")[2].split(b".")[0])  #133 (line in Coconut source)
                else:  #133 (line in Coconut source)
                    _coconut_match_check_0 = False  #133 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #134 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #134 (line in Coconut source)
                host = _coconut_sentinel  #134 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #134 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_7  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                host = _coconut_match_set_name_host  #134 (line in Coconut source)
                if b".execute-api." in host:  #134 (line in Coconut source)

                    return (b"execute-api", host.split(b".")[2])  #134 (line in Coconut source)
                else:  #134 (line in Coconut source)
                    _coconut_match_check_0 = False  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #135 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #135 (line in Coconut source)
                host = _coconut_sentinel  #135 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #135 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_8  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                host = _coconut_match_set_name_host  #135 (line in Coconut source)
                if host.endswith(b".es.amazonaws.com"):  #135 (line in Coconut source)

                    return (b"es", host.split(b".")[1])  #135 (line in Coconut source)
                else:  #135 (line in Coconut source)
                    _coconut_match_check_0 = False  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #136 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #136 (line in Coconut source)
                host = _coconut_sentinel  #136 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #136 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_9  #136 (line in Coconut source)
                if not _coconut_match_kwargs:  #136 (line in Coconut source)
                    _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                host = _coconut_match_set_name_host  #136 (line in Coconut source)
                if host.split(b".")[0].lower() in _NO_REGION:  #136 (line in Coconut source)

                    return (host.split(b".")[0].lower(), _DEFAULT_REGION)  #136 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    _coconut_match_check_0 = False  #136 (line in Coconut source)

        if not _coconut_match_check_0:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #137 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #137 (line in Coconut source)
                host = _coconut_sentinel  #137 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #137 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_10  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                host = _coconut_match_set_name_host  #137 (line in Coconut source)
                if host.count(b".") >= 1:  #137 (line in Coconut source)

                    return (host.split(b".")[0], host.split(b".")[1])  #137 (line in Coconut source)
                else:  #137 (line in Coconut source)
                    _coconut_match_check_0 = False  #137 (line in Coconut source)

        if not _coconut_match_check_0:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #138 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #138 (line in Coconut source)
                host = _coconut_sentinel  #138 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #138 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_11  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_0 = True  #138 (line in Coconut source)
            if _coconut_match_check_0:  #138 (line in Coconut source)
                host = _coconut_match_set_name_host  #138 (line in Coconut source)

                return (host, _DEFAULT_REGION)  #138 (line in Coconut source)



        if _coconut_match_check_0 is False:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _service_and_region:', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




__all__ = [  #141 (line in Coconut source)
    "signRequest",  #142 (line in Coconut source)
    "signRequestFull"]  #143 (line in Coconut source)
