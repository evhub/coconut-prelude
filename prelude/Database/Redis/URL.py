#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x83cc51e2

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Database/Redis/URL.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.URL: where to connect to, written as a URL.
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



import ssl as _ssl  #5 (line in Coconut source)

from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Database.Redis.Connection import ConnInfo  #10 (line in Coconut source)
from prelude.Database.Redis.ConnectionContext import ConnectAddrHostPort  #11 (line in Coconut source)
from prelude.Database.Redis.ConnectionContext import ConnectAddrUnixSocket  #11 (line in Coconut source)
from prelude.Network.HTTP.Types import parseSimpleQuery  #14 (line in Coconut source)
from prelude.Network.URI import URI  #15 (line in Coconut source)
from prelude.Network.URI import URIAuth  #15 (line in Coconut source)
from prelude.Network.URI import parseURI  #15 (line in Coconut source)
from prelude.Network.URI import unEscapeString  #15 (line in Coconut source)


@_coconut_tco  #18 (line in Coconut source)
def parseConnectInfo(url: str) -> Either[str, ConnInfo]:  #18 (line in Coconut source)
    """
    parseConnectInfo :: String -> Either String ConnectInfo
    -- from redis://user:password@host:port/database, where everything after
    --  redis:// is optional; rediss:// for TLS, or
    --  redis-socket:///path/to/socket?database=1
    """  #24 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_noted("Invalid URI", parseURI(url)), _from_uri)  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseConnectInfo)  #18 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)

@_coconut_tco  #29 (line in Coconut source)
def _noted(problem: str, found: Maybe[_coconut_typevar_A_0]) -> Either[str, _coconut_typevar_A_0]:  #28 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Left(problem), Right, found)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_noted)  #28 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _number(problem: str, digits: str) -> Either[str, int]:  #32 (line in Coconut source)
    if digits.isdecimal():  #33 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(digits))  #33 (line in Coconut source)
    return _coconut_tail_call_of(Left)(problem)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #32 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def _from_uri(uri: URI) -> Either[str, ConnInfo]:  #37 (line in Coconut source)

        if _coconut.isinstance(uri, URI) and _coconut.bool():  #39 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(URI)(uri))[0]  #39 (line in Coconut source)
            assert _coconut_case_item_0 == "redis:"  #39 (line in Coconut source)
            _coconut_case_uri_0 = uri  #39 (line in Coconut source)
            return _from_host(_coconut_case_uri_0, nothing)  #39 (line in Coconut source)
        if _coconut.isinstance(uri, URI) and _coconut.bool():  #40 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(URI)(uri))[0]  #40 (line in Coconut source)
            assert _coconut_case_item_1 == "rediss:"  #40 (line in Coconut source)
            _coconut_case_uri_1 = uri  #40 (line in Coconut source)
            return _from_host(  #40 (line in Coconut source)
                _coconut_case_uri_1, Just(_ssl.create_default_context()))  #41 (line in Coconut source)
        if _coconut.isinstance(uri, URI) and _coconut.bool():  #43 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(URI)(uri))[0]  #43 (line in Coconut source)
            assert _coconut_case_item_2 == "redis-socket:"  #43 (line in Coconut source)
            _coconut_case_uri_2 = uri  #43 (line in Coconut source)
            return _from_socket(_coconut_case_uri_2)  #43 (line in Coconut source)
        return Left(f"Wrong scheme {uri.uriScheme}")  #44 (line in Coconut source)


else:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    @_coconut_match_params('0 uri', {"uri": 'URI', "return": 'Either[str, ConnInfo]'})  #37 (line in Coconut source)
    def _from_uri(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #37 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #37 (line in Coconut source)
        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("uri" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("uri")  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, URI):  #39 (line in Coconut source)
                    _coconut_match_set_name_uri = _coconut_match_temp_0  #39 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, URI, 'URI', 1, star=True)  #39 (line in Coconut source)
                    if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[0] == "redis:"):  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #39 (line in Coconut source)

                return _coconut_tail_call_of(_from_host)(uri, nothing)  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("uri" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("uri")  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, URI):  #40 (line in Coconut source)
                    _coconut_match_set_name_uri = _coconut_match_temp_2  #40 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, URI, 'URI', 1, star=True)  #40 (line in Coconut source)
                    if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == "rediss:"):  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #40 (line in Coconut source)

                return _coconut_tail_call_of(_from_host)(  #40 (line in Coconut source)
                    uri, Just(_ssl.create_default_context()))  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("uri" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("uri")  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, URI):  #43 (line in Coconut source)
                    _coconut_match_set_name_uri = _coconut_match_temp_4  #43 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, URI, 'URI', 1, star=True)  #43 (line in Coconut source)
                    if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[0] == "redis-socket:"):  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #43 (line in Coconut source)

                return _coconut_tail_call_of(_from_socket)(uri)  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("uri" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("uri")  #44 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_match_temp_6  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #44 (line in Coconut source)

                return _coconut_tail_call_of(Left)(f"Wrong scheme {uri.uriScheme}")  #44 (line in Coconut source)



        if _coconut_match_check_0 is False:  #37 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_uri', _coconut_match_args, _coconut_match_kwargs)  #37 (line in Coconut source)




def _credentials(auth: URIAuth) -> (_coconut.typing.Tuple[Maybe[str], Maybe[str]]):  #47 (line in Coconut source)
    """The user and the password; a name on its own is a password."""  #48 (line in Coconut source)
    _coconut_where_user_0, _coconut_where___0, _coconut_where_password_0 = (  #54 (line in Coconut source)
        (map)(unEscapeString, auth.uriUserInfo.removesuffix("@").partition(":")))  #55 (line in Coconut source)


    return (  #49 (line in Coconut source)
        # (such as redis://:password@host)
        (Just(_coconut_where_user_0) if _coconut_where_user_0 else nothing, Just(_coconut_where_password_0)) if _coconut_where_password_0.strip()  #51 (line in Coconut source)
        else (nothing, Just(_coconut_where_user_0) if _coconut_where_user_0 else nothing))  #52 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_credentials)  #47 (line in Coconut source)


def _port(auth: URIAuth) -> int:  #59 (line in Coconut source)
    _coconut_where_digits_0 = auth.uriPort.removeprefix(":")  #60 (line in Coconut source)


    return int(_coconut_where_digits_0) if _coconut_where_digits_0 else 6379  #59 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_port)  #59 (line in Coconut source)


@do  #63 (line in Coconut source)
async def _from_host(uri: URI, tls: Maybe[_ssl.SSLContext]) -> Either[str, ConnInfo]:  #64 (line in Coconut source)
    auth = await _noted("Missing or invalid Authority", uri.uriAuthority)  #65 (line in Coconut source)
    database = uri.uriPath.lstrip("/")  #66 (line in Coconut source)
    db = await (  #67 (line in Coconut source)
        _number(f"Invalid port: {database}", database) if database else Right(0))  #68 (line in Coconut source)
    user, password = _credentials(auth)  #70 (line in Coconut source)
    return Right(ConnInfo(  #71 (line in Coconut source)
        ConnectAddrHostPort(auth.uriRegName or "localhost", _port(auth)),  #72 (line in Coconut source)
        password,  #73 (line in Coconut source)
        user,  #74 (line in Coconut source)
        db,  #75 (line in Coconut source)
        connectTLSParams=tls))  #76 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_host)  #63 (line in Coconut source)


@do  #80 (line in Coconut source)
async def _from_socket(uri: URI) -> Either[str, ConnInfo]:  #81 (line in Coconut source)
    auth = await _noted("Missing or invalid Authority", uri.uriAuthority)  #82 (line in Coconut source)
    database = dict(parseSimpleQuery(uri.uriQuery.encode())).get(b"database", b"0")  #83 (line in Coconut source)
    db = await _number("Invalid database", database.decode("utf-8", "replace"))  #84 (line in Coconut source)
    _, password = _credentials(auth)  #85 (line in Coconut source)
    return Right(ConnInfo(  #86 (line in Coconut source)
        ConnectAddrUnixSocket("/" + (auth.uriRegName + uri.uriPath).lstrip("/")),  #87 (line in Coconut source)
        password,  #88 (line in Coconut source)
        connectDatabase=db))  #89 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_socket)  #80 (line in Coconut source)


__all__ = ["parseConnectInfo",]  #93 (line in Coconut source)
