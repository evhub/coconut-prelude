#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x44c40bc0

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Network/Wreq/Internal/AWS.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wreq.Internal.AWS: signs requests to Amazon's services (Signature
Version 4).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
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
from prelude.Network.HTTP.Types.URI import parseSimpleQuery  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import urlEncode  #25 (line in Coconut source)
from prelude.Network.Wreq.Types import AWSAuthVersion  #26 (line in Coconut source)


_hDate: HeaderName = mk(b"X-Amz-Date")  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)
_hContentHash: HeaderName = mk(b"X-Amz-Content-Sha256")  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def _hex_hash(s: bytes) -> bytes:  #33 (line in Coconut source)
    return _coconut_tail_call_of(show(hashWith(SHA256(), s)).encode)()  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hex_hash)  #33 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def _body_of(req: Request) -> bytes:  #36 (line in Coconut source)
    _coconut_case_match_to_0 = _simplify(req.requestBody)  #37 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
    if TYPE_CHECKING:  #38 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #38 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #38 (line in Coconut source)
        contents = _coconut_sentinel  #38 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #38 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #38 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_0[0]  #38 (line in Coconut source)
            _coconut_case_match_check_0 = True  #38 (line in Coconut source)
    if _coconut_case_match_check_0:  #38 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #38 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #38 (line in Coconut source)
        return contents  #38 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #39 (line in Coconut source)
        if TYPE_CHECKING:  #39 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #39 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #39 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #39 (line in Coconut source)
                _coconut_case_match_check_0 = True  #39 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #39 (line in Coconut source)
            return _coconut_tail_call_of(_raise_streamed)()  #39 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #37 (line in Coconut source)
        if TYPE_CHECKING:  #37 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #37 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #37 (line in Coconut source)
                _coconut.match_already_handled()  #37 (line in Coconut source)
            else:  #37 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #37 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #37 (line in Coconut source)

    raise _coconut_MatchError('match _simplify(req.requestBody):', _coconut_case_match_to_0)  #37 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_of)  #36 (line in Coconut source)


def _raise_streamed() -> T.NoReturn:  #42 (line in Coconut source)
    raise ValueError("signing a request to AWS needs its whole body, not a stream")  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_streamed)  #42 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def signRequest(  #46 (line in Coconut source)
    version: AWSAuthVersion,  #47 (line in Coconut source)
    key: bytes,  #48 (line in Coconut source)
    secret: bytes,  #49 (line in Coconut source)
    req: Request  #50 (line in Coconut source)
    ) -> IO[Request]:  #51 (line in Coconut source)
    """
    signRequest :: AWSAuthVersion -> ByteString -> ByteString -> Request -> IO Request
    -- the service and region are found from the host
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(signRequestFull)(version, key, secret, nothing, req)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signRequest)  #46 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def signRequestFull(  #59 (line in Coconut source)
    version: AWSAuthVersion,  #60 (line in Coconut source)
    key: bytes,  #61 (line in Coconut source)
    secret: bytes,  #62 (line in Coconut source)
    service_and_region: Maybe[(_coconut.typing.Tuple[bytes, bytes])],  #63 (line in Coconut source)
    req: Request  #64 (line in Coconut source)
    ) -> IO[Request]:  #65 (line in Coconut source)
    """
    signRequestFull :: AWSAuthVersion -> ByteString -> ByteString -> Maybe (ByteString, ByteString) -> Request -> IO Request
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #69 (line in Coconut source)
        lambda: _sign(  #70 (line in Coconut source)
            _datetime.datetime.now(_datetime.timezone.utc),  #71 (line in Coconut source)
            key,  #72 (line in Coconut source)
            secret,  #73 (line in Coconut source)
            service_and_region,  #74 (line in Coconut source)
            req))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signRequestFull)  #59 (line in Coconut source)


def _canonical(  #80 (line in Coconut source)
    service: bytes,  #81 (line in Coconut source)
    req: Request,  #82 (line in Coconut source)
    headers: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])],  #83 (line in Coconut source)
    body_hash: bytes  #84 (line in Coconut source)
    ) -> bytes:  #85 (line in Coconut source)
    """Everything about a request that's signed."""  #86 (line in Coconut source)
    # (only S3 takes a path as it is)
    _coconut_where_path_0 = (  #97 (line in Coconut source)
        req.path if service == b"s3"  #98 (line in Coconut source)
        else b"/".join((urlEncode(True, part) for part in req.path.split(b"/")))  #99 (line in Coconut source)
        ) or b"/"  #100 (line in Coconut source)
    _coconut_where_query_0 = sorted(  #101 (line in Coconut source)
        ((urlEncode(True, name), urlEncode(True, value))  #102 (line in Coconut source)
        for name, value in parseSimpleQuery(req.queryString)))  #103 (line in Coconut source)


    return b"\n".join((  #87 (line in Coconut source)
        req.method,  #88 (line in Coconut source)
        _coconut_where_path_0,  #89 (line in Coconut source)
        b"&".join((b"%b=%b" % pair for pair in _coconut_where_query_0)),  #90 (line in Coconut source)
        *(name + b":" + value for name, value in headers),  #91 (line in Coconut source)
        b"",  #92 (line in Coconut source)
        b";".join((name for name, _value in headers)),  #93 (line in Coconut source)
        body_hash))  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_canonical)  #80 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _sign(  #107 (line in Coconut source)
    now: _datetime.datetime,  #108 (line in Coconut source)
    key: bytes,  #109 (line in Coconut source)
    secret: bytes,  #110 (line in Coconut source)
    service_and_region: Maybe[(_coconut.typing.Tuple[bytes, bytes])],  #111 (line in Coconut source)
    req: Request  #112 (line in Coconut source)
    ) -> Request:  #113 (line in Coconut source)
    """The request, signed at a time."""  #114 (line in Coconut source)
    host = req.host if req.port == (443 if req.secure else 80) else _host_and_port(req)  #115 (line in Coconut source)
    service, region = maybe(_service_and_region(req.host), ident, service_and_region)  #116 (line in Coconut source)
    stamp = now.strftime("%Y%m%dT%H%M%SZ").encode()  #117 (line in Coconut source)
    body_hash = _hex_hash(_body_of(req))  #118 (line in Coconut source)
    dated = _replace_header(  #119 (line in Coconut source)
        _hDate,  #120 (line in Coconut source)
        stamp,  #121 (line in Coconut source)
        req._replace(requestHeaders=[*map(_to_header, req.requestHeaders),]))  #122 (line in Coconut source)
    ready = (  #124 (line in Coconut source)
        _replace_header(_hContentHash, body_hash, dated) if service == b"s3" else dated)  #125 (line in Coconut source)
    headers = sorted(  #127 (line in Coconut source)
        ((name.foldedCase, _re.sub(br"[ \t]+", b" ", value.strip()))  #128 (line in Coconut source)
        for name,  #129 (line in Coconut source)
        value in [  #130 (line in Coconut source)
            (hHost, host),  #131 (line in Coconut source)
            *(header for header in ready.requestHeaders if header[0] != hHost)]))  #132 (line in Coconut source)
    scope = b"/".join((stamp[:8], region, service, b"aws4_request"))  #135 (line in Coconut source)
    to_sign = b"\n".join((  #136 (line in Coconut source)
        b"AWS4-HMAC-SHA256",  #137 (line in Coconut source)
        stamp,  #138 (line in Coconut source)
        scope,  #139 (line in Coconut source)
        _hex_hash(_canonical(service, ready, headers, body_hash))))  #140 (line in Coconut source)
    signing_key = reduce(  #142 (line in Coconut source)
        lambda so_far, part: convert(hmac(SHA256(), so_far, part)),  #143 (line in Coconut source)
        (stamp[:8], region, service, b"aws4_request"),  #144 (line in Coconut source)
        b"AWS4" + secret)  #145 (line in Coconut source)
    authorization = b", ".join((  #147 (line in Coconut source)
        b"AWS4-HMAC-SHA256 Credential=%b/%b" % (key, scope),  #148 (line in Coconut source)
        b"SignedHeaders=" + b";".join((name for name, _value in headers)),  #149 (line in Coconut source)
        b"Signature=" + convert(hmac(SHA256(), signing_key, to_sign)).hex().encode()))  #150 (line in Coconut source)
    return _coconut_tail_call_of(_replace_header)(hAuthorization, authorization, ready)  #152 (line in Coconut source)


#: the services that are the same everywhere
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #107 (line in Coconut source)


_NO_REGION = frozenset({b"iam", b"sts", b"importexport", b"route53", b"cloudfront"})  #156 (line in Coconut source)
_DEFAULT_REGION = b"us-east-1"  #157 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    def _service_and_region(host: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #160 (line in Coconut source)
        """From the name of a host, such as dynamodb.us-west-2.amazonaws.com."""  #160 (line in Coconut source)

        if host.endswith((b".s3.amazonaws.com", b".s3-external-1.amazonaws.com")):  #164 (line in Coconut source)
            return (b"s3", _DEFAULT_REGION)  #165 (line in Coconut source)
        if host in (b"s3.amazonaws.com", b"s3-external-1.amazonaws.com"):  #167 (line in Coconut source)
            return (b"s3", _DEFAULT_REGION)  #168 (line in Coconut source)
        if b".s3-" in host:  #169 (line in Coconut source)
            return (b"s3", host.rpartition(b".s3-")[2].split(b".")[0])  #169 (line in Coconut source)
        if host.startswith(b"s3-"):  #170 (line in Coconut source)
            return (b"s3", host[3:].split(b".")[0])  #170 (line in Coconut source)
        if b".s3." in host:  #171 (line in Coconut source)
            return (b"s3", host.rpartition(b".s3.")[2].split(b".")[0])  #171 (line in Coconut source)
        if b".execute-api." in host:  #172 (line in Coconut source)
            return (b"execute-api", host.split(b".")[2])  #172 (line in Coconut source)
        if host.endswith(b".es.amazonaws.com"):  #173 (line in Coconut source)
            return (b"es", host.split(b".")[1])  #173 (line in Coconut source)
        if host.split(b".")[0].lower() in _NO_REGION:  #175 (line in Coconut source)
            return (host.split(b".")[0].lower(), _DEFAULT_REGION)  #176 (line in Coconut source)
        if host.count(b".") >= 1:  #177 (line in Coconut source)
            return (host.split(b".")[0], host.split(b".")[1])  #177 (line in Coconut source)
        return (host, _DEFAULT_REGION)  #178 (line in Coconut source)


else:  #160 (line in Coconut source)
    @_coconut_match_params('0 host', {"host": 'bytes', "return": '(_coconut.typing.Tuple[bytes, bytes])'})  #160 (line in Coconut source)
    def _service_and_region(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
        """From the name of a host, such as dynamodb.us-west-2.amazonaws.com."""  #160 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #160 (line in Coconut source)
        if not _coconut_match_check_0:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #163 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_2  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_0 = True  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)
                host = _coconut_match_set_name_host  #163 (line in Coconut source)
                if host.endswith((b".s3.amazonaws.com", b".s3-external-1.amazonaws.com")):  #164 (line in Coconut source)

                    return (b"s3", _DEFAULT_REGION)  #165 (line in Coconut source)
                else:  #164 (line in Coconut source)
                    _coconut_match_check_0 = False  #163 (line in Coconut source)

        if not _coconut_match_check_0:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #166 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_3  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_0 = True  #166 (line in Coconut source)
            if _coconut_match_check_0:  #166 (line in Coconut source)
                host = _coconut_match_set_name_host  #166 (line in Coconut source)
                if host in (b"s3.amazonaws.com", b"s3-external-1.amazonaws.com"):  #167 (line in Coconut source)

                    return (b"s3", _DEFAULT_REGION)  #168 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    _coconut_match_check_0 = False  #166 (line in Coconut source)

        if not _coconut_match_check_0:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #169 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_4  #169 (line in Coconut source)
                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                    _coconut_match_check_0 = True  #169 (line in Coconut source)
            if _coconut_match_check_0:  #169 (line in Coconut source)
                host = _coconut_match_set_name_host  #169 (line in Coconut source)
                if b".s3-" in host:  #169 (line in Coconut source)

                    return (b"s3", host.rpartition(b".s3-")[2].split(b".")[0])  #169 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    _coconut_match_check_0 = False  #169 (line in Coconut source)

        if not _coconut_match_check_0:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #170 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_5  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_0 = True  #170 (line in Coconut source)
            if _coconut_match_check_0:  #170 (line in Coconut source)
                host = _coconut_match_set_name_host  #170 (line in Coconut source)
                if host.startswith(b"s3-"):  #170 (line in Coconut source)

                    return (b"s3", host[3:].split(b".")[0])  #170 (line in Coconut source)
                else:  #170 (line in Coconut source)
                    _coconut_match_check_0 = False  #170 (line in Coconut source)

        if not _coconut_match_check_0:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #171 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_6  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_0 = True  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)
                host = _coconut_match_set_name_host  #171 (line in Coconut source)
                if b".s3." in host:  #171 (line in Coconut source)

                    return (b"s3", host.rpartition(b".s3.")[2].split(b".")[0])  #171 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut_match_check_0 = False  #171 (line in Coconut source)

        if not _coconut_match_check_0:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #172 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_7  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_0 = True  #172 (line in Coconut source)
            if _coconut_match_check_0:  #172 (line in Coconut source)
                host = _coconut_match_set_name_host  #172 (line in Coconut source)
                if b".execute-api." in host:  #172 (line in Coconut source)

                    return (b"execute-api", host.split(b".")[2])  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut_match_check_0 = False  #172 (line in Coconut source)

        if not _coconut_match_check_0:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #173 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_8  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_0 = True  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)
                host = _coconut_match_set_name_host  #173 (line in Coconut source)
                if host.endswith(b".es.amazonaws.com"):  #173 (line in Coconut source)

                    return (b"es", host.split(b".")[1])  #173 (line in Coconut source)
                else:  #173 (line in Coconut source)
                    _coconut_match_check_0 = False  #173 (line in Coconut source)

        if not _coconut_match_check_0:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #174 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_9  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                host = _coconut_match_set_name_host  #174 (line in Coconut source)
                if host.split(b".")[0].lower() in _NO_REGION:  #175 (line in Coconut source)

                    return (host.split(b".")[0].lower(), _DEFAULT_REGION)  #176 (line in Coconut source)
                else:  #175 (line in Coconut source)
                    _coconut_match_check_0 = False  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #177 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_10  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_0 = True  #177 (line in Coconut source)
            if _coconut_match_check_0:  #177 (line in Coconut source)
                host = _coconut_match_set_name_host  #177 (line in Coconut source)
                if host.count(b".") >= 1:  #177 (line in Coconut source)

                    return (host.split(b".")[0], host.split(b".")[1])  #177 (line in Coconut source)
                else:  #177 (line in Coconut source)
                    _coconut_match_check_0 = False  #177 (line in Coconut source)

        if not _coconut_match_check_0:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #178 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_11  #178 (line in Coconut source)
                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                    _coconut_match_check_0 = True  #178 (line in Coconut source)
            if _coconut_match_check_0:  #178 (line in Coconut source)
                host = _coconut_match_set_name_host  #178 (line in Coconut source)

                return (host, _DEFAULT_REGION)  #178 (line in Coconut source)



        if _coconut_match_check_0 is False:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _service_and_region', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)




__all__ = [  #181 (line in Coconut source)
    "signRequest",  #182 (line in Coconut source)
    "signRequestFull"]  #183 (line in Coconut source)
