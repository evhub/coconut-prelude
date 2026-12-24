#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7f4fc85d

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../../prelude-source/Network/Wreq/Internal/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wreq.Internal: how Network.Wreq and Network.Wreq.Session prepare and
run requests.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import asIO  #10 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #12 (line in Coconut source)
from prelude.Network.HTTP.Client import BodyReader  #13 (line in Coconut source)
from prelude.Network.HTTP.Client import HistoriedResponse  #13 (line in Coconut source)
from prelude.Network.HTTP.Client import Manager  #13 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #13 (line in Coconut source)
from prelude.Network.HTTP.Client import Response  #13 (line in Coconut source)
from prelude.Network.HTTP.Client import applyBasicAuth  #13 (line in Coconut source)
from prelude.Network.HTTP.Client import brConsume  #13 (line in Coconut source)
from prelude.Network.HTTP.Client import brRead  #13 (line in Coconut source)
from prelude.Network.HTTP.Client import parseUrlThrow  #13 (line in Coconut source)
from prelude.Network.HTTP.Client import withManager  #13 (line in Coconut source)
from prelude.Network.HTTP.Client import withResponse  #13 (line in Coconut source)
from prelude.Network.HTTP.Client import withResponseHistory  #13 (line in Coconut source)
from prelude.Network.HTTP.Client import _replace_header  #13 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import tlsManagerSettings  #28 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import HeaderName  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_header  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAuthorization  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderSimpleQuery  #30 (line in Coconut source)
import prelude.Network.Wreq.Internal.AWS as _AWS  #31 (line in Coconut source)
from prelude.Network.Wreq.Types import AWSAuth  #32 (line in Coconut source)
from prelude.Network.Wreq.Types import AWSFullAuth  #32 (line in Coconut source)
from prelude.Network.Wreq.Types import Auth  #32 (line in Coconut source)
from prelude.Network.Wreq.Types import BasicAuth  #32 (line in Coconut source)
from prelude.Network.Wreq.Types import Mgr  #32 (line in Coconut source)
from prelude.Network.Wreq.Types import OAuth1  #32 (line in Coconut source)
from prelude.Network.Wreq.Types import OAuth2Bearer  #32 (line in Coconut source)
from prelude.Network.Wreq.Types import OAuth2Token  #32 (line in Coconut source)
from prelude.Network.Wreq.Types import Options  #32 (line in Coconut source)
from prelude.Network.Wreq.Types import Req  #32 (line in Coconut source)
from prelude.Network.Wreq.Types import patchPayload  #32 (line in Coconut source)
from prelude.Network.Wreq.Types import postPayload  #32 (line in Coconut source)
from prelude.Network.Wreq.Types import putPayload  #32 (line in Coconut source)
import prelude.Web.Authenticate.OAuth as _OAuth  #47 (line in Coconut source)


defaultManagerSettings = tlsManagerSettings  #50 (line in Coconut source)

#: defaults :: Options
#: -- follows up to 10 redirects, and throws for a response that isn't a success
defaults: Options = Options()  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


# Preparing requests:


@_coconut_tco  #60 (line in Coconut source)
def _add_query(params: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], req: Request) -> Request:  #60 (line in Coconut source)
    _coconut_where_added_0 = renderSimpleQuery(  #62 (line in Coconut source)
        False, [(name.encode(), value.encode()) for name, value in params])  #63 (line in Coconut source)


    if params:  #61 (line in Coconut source)
        return _coconut_tail_call_of(req._replace)(queryString=b"&".join((part for part in (req.queryString, _coconut_where_added_0) if part.strip(b"?"))))  #61 (line in Coconut source)
    return req  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_query)  #60 (line in Coconut source)


_hSecurityToken: HeaderName = mk(b"X-Amz-Security-Token")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _add_session(token: Maybe[bytes], req: Request) -> Request:  #70 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(req, lambda value: _replace_header(_hSecurityToken, value, req), token)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_session)  #70 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def _authenticate(auth: Auth, req: Request) -> IO[Request]:  #74 (line in Coconut source)
        """The request with a header that says who it's from, which can depend on everything else in it."""  #74 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #74 (line in Coconut source)
            if _coconut.isinstance(auth, _coconut.unhandled_data_type(BasicAuth, 2)[0] or BasicAuth) or _coconut.isinstance(auth, _coconut.unhandled_data_type(OAuth2Bearer, 1)[0] or OAuth2Bearer) or _coconut.isinstance(auth, _coconut.unhandled_data_type(OAuth2Token, 1)[0] or OAuth2Token) or _coconut.isinstance(auth, _coconut.unhandled_data_type(AWSAuth, 4)[0] or AWSAuth) or _coconut.isinstance(auth, _coconut.unhandled_data_type(AWSFullAuth, 5)[0] or AWSFullAuth) or _coconut.isinstance(auth, _coconut.unhandled_data_type(OAuth1, 4)[0] or OAuth1):  #74 (line in Coconut source)
                pass  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                _coconut.match_must_be_total(auth)  #74 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, BasicAuth, 'BasicAuth', 2)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, OAuth2Bearer, 'OAuth2Bearer', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, OAuth2Token, 'OAuth2Token', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, AWSAuth, 'AWSAuth', 4)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, AWSFullAuth, 'AWSFullAuth', 5)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, OAuth1, 'OAuth1', 4)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        if _coconut.isinstance(auth, BasicAuth):  #77 (line in Coconut source)
            user = _coconut.fields_of(BasicAuth)(auth)[0]  #77 (line in Coconut source)
            password = _coconut.fields_of(BasicAuth)(auth)[1]  #77 (line in Coconut source)
            return IO.__pure__(  #77 (line in Coconut source)
                applyBasicAuth(user, password, req))  #78 (line in Coconut source)
        if _coconut.isinstance(auth, OAuth2Bearer):  #80 (line in Coconut source)
            _coconut_case_token_0 = _coconut.fields_of(OAuth2Bearer)(auth)[0]  #80 (line in Coconut source)
            return IO.__pure__(  #80 (line in Coconut source)
                _replace_header(hAuthorization, b"Bearer " + _coconut_case_token_0, req))  #81 (line in Coconut source)
        if _coconut.isinstance(auth, OAuth2Token):  #83 (line in Coconut source)
            _coconut_case_token_1 = _coconut.fields_of(OAuth2Token)(auth)[0]  #83 (line in Coconut source)
            return IO.__pure__(  #83 (line in Coconut source)
                _replace_header(hAuthorization, b"token " + _coconut_case_token_1, req))  #84 (line in Coconut source)
        if _coconut.isinstance(auth, AWSAuth):  #86 (line in Coconut source)
            _coconut_case_version_0 = _coconut.fields_of(AWSAuth)(auth)[0]  #86 (line in Coconut source)
            _coconut_case_key_0 = _coconut.fields_of(AWSAuth)(auth)[1]  #86 (line in Coconut source)
            _coconut_case_secret_0 = _coconut.fields_of(AWSAuth)(auth)[2]  #86 (line in Coconut source)
            _coconut_case_session_0 = _coconut.fields_of(AWSAuth)(auth)[3]  #86 (line in Coconut source)
            return _AWS.signRequest(_coconut_case_version_0, _coconut_case_key_0, _coconut_case_secret_0, _add_session(_coconut_case_session_0, req))  #87 (line in Coconut source)
        if _coconut.isinstance(auth, AWSFullAuth):  #88 (line in Coconut source)
            _coconut_case_version_1 = _coconut.fields_of(AWSFullAuth)(auth)[0]  #88 (line in Coconut source)
            _coconut_case_key_1 = _coconut.fields_of(AWSFullAuth)(auth)[1]  #88 (line in Coconut source)
            _coconut_case_secret_1 = _coconut.fields_of(AWSFullAuth)(auth)[2]  #88 (line in Coconut source)
            _coconut_case_session_1 = _coconut.fields_of(AWSFullAuth)(auth)[3]  #88 (line in Coconut source)
            where_ = _coconut.fields_of(AWSFullAuth)(auth)[4]  #88 (line in Coconut source)
            return _AWS.signRequestFull(_coconut_case_version_1, _coconut_case_key_1, _coconut_case_secret_1, where_, _add_session(_coconut_case_session_1, req))  #89 (line in Coconut source)
        if _coconut.isinstance(auth, OAuth1):  #90 (line in Coconut source)
            consumer = _coconut.fields_of(OAuth1)(auth)[0]  #90 (line in Coconut source)
            consumer_secret = _coconut.fields_of(OAuth1)(auth)[1]  #90 (line in Coconut source)
            _coconut_case_token_2 = _coconut.fields_of(OAuth1)(auth)[2]  #90 (line in Coconut source)
            _coconut_case_secret_2 = _coconut.fields_of(OAuth1)(auth)[3]  #90 (line in Coconut source)
            app = _OAuth.newOAuth._replace(  #91 (line in Coconut source)
                oauthConsumerKey=consumer, oauthConsumerSecret=consumer_secret)  #92 (line in Coconut source)
            return _OAuth.signOAuth(app, _OAuth.newCredential(_coconut_case_token_2, _coconut_case_secret_2), req)  #94 (line in Coconut source)


        raise _coconut.NotImplementedError  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('1 auth, req', {"auth": 'Auth', "req": 'Request', "return": 'IO[Request]'})  #75 (line in Coconut source)
    def _authenticate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """The request with a header that says who it's from, which can depend on everything else in it."""  #74 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #77 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, BasicAuth):  #77 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, BasicAuth, 'BasicAuth', 2)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_1  #77 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #77 (line in Coconut source)
                        _coconut_match_set_name_user = _coconut_match_temp_2[0]  #77 (line in Coconut source)
                        _coconut_match_set_name_password = _coconut_match_temp_2[1]  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                user = _coconut_match_set_name_user  #77 (line in Coconut source)
                password = _coconut_match_set_name_password  #77 (line in Coconut source)
                req = _coconut_match_set_name_req  #77 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(  #77 (line in Coconut source)
                    applyBasicAuth(user, password, req))  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, OAuth2Bearer):  #80 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, OAuth2Bearer, 'OAuth2Bearer', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_4  #80 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_5[0]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                token = _coconut_match_set_name_token  #80 (line in Coconut source)
                req = _coconut_match_set_name_req  #80 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(  #80 (line in Coconut source)
                    _replace_header(hAuthorization, b"Bearer " + token, req))  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, OAuth2Token):  #83 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, OAuth2Token, 'OAuth2Token', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_7  #83 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_8[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                token = _coconut_match_set_name_token  #83 (line in Coconut source)
                req = _coconut_match_set_name_req  #83 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(  #83 (line in Coconut source)
                    _replace_header(hAuthorization, b"token " + token, req))  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, AWSAuth):  #86 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, AWSAuth, 'AWSAuth', 4)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_10  #86 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_11[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_11[1]  #86 (line in Coconut source)
                        _coconut_match_set_name_secret = _coconut_match_temp_11[2]  #86 (line in Coconut source)
                        _coconut_match_set_name_session = _coconut_match_temp_11[3]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                version = _coconut_match_set_name_version  #86 (line in Coconut source)
                key = _coconut_match_set_name_key  #86 (line in Coconut source)
                secret = _coconut_match_set_name_secret  #86 (line in Coconut source)
                session = _coconut_match_set_name_session  #86 (line in Coconut source)
                req = _coconut_match_set_name_req  #86 (line in Coconut source)

                return _coconut_tail_call_of(_AWS.signRequest)(version, key, secret, _add_session(session, req))  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, AWSFullAuth):  #88 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, AWSFullAuth, 'AWSFullAuth', 5)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_13  #88 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_14[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_14[1]  #88 (line in Coconut source)
                        _coconut_match_set_name_secret = _coconut_match_temp_14[2]  #88 (line in Coconut source)
                        _coconut_match_set_name_session = _coconut_match_temp_14[3]  #88 (line in Coconut source)
                        _coconut_match_set_name_where_ = _coconut_match_temp_14[4]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                version = _coconut_match_set_name_version  #88 (line in Coconut source)
                key = _coconut_match_set_name_key  #88 (line in Coconut source)
                secret = _coconut_match_set_name_secret  #88 (line in Coconut source)
                session = _coconut_match_set_name_session  #88 (line in Coconut source)
                where_ = _coconut_match_set_name_where_  #88 (line in Coconut source)
                req = _coconut_match_set_name_req  #88 (line in Coconut source)

                return _coconut_tail_call_of(_AWS.signRequestFull)(version, key, secret, where_, _add_session(session, req))  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, OAuth1):  #90 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, OAuth1, 'OAuth1', 4)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_16  #90 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_consumer = _coconut_match_temp_17[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_consumer_secret = _coconut_match_temp_17[1]  #90 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_17[2]  #90 (line in Coconut source)
                        _coconut_match_set_name_secret = _coconut_match_temp_17[3]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                consumer = _coconut_match_set_name_consumer  #90 (line in Coconut source)
                consumer_secret = _coconut_match_set_name_consumer_secret  #90 (line in Coconut source)
                token = _coconut_match_set_name_token  #90 (line in Coconut source)
                secret = _coconut_match_set_name_secret  #90 (line in Coconut source)
                req = _coconut_match_set_name_req  #90 (line in Coconut source)

                app = _OAuth.newOAuth._replace(  #91 (line in Coconut source)
                    oauthConsumerKey=consumer, oauthConsumerSecret=consumer_secret)  #92 (line in Coconut source)
                return _coconut_tail_call_of(_OAuth.signOAuth)(app, _OAuth.newCredential(token, secret), req)  #94 (line in Coconut source)



        if _coconut_match_check_0 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _authenticate:', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




@do  #97 (line in Coconut source)
async def prepare(  #98 (line in Coconut source)
    modify: _coconut.typing.Callable[[Request], IO[Request]],  #99 (line in Coconut source)
    opts: Options,  #100 (line in Coconut source)
    url: str  #101 (line in Coconut source)
    ) -> IO[Request]:  #102 (line in Coconut source)
    req = await asIO(parseUrlThrow(url))  #103 (line in Coconut source)
    with_options = _add_query(opts.params, req._replace(  #104 (line in Coconut source)
        requestHeaders=[*map(_to_header, opts.headers), *req.requestHeaders],  #105 (line in Coconut source)
        proxy=opts.proxy,  #106 (line in Coconut source)
        checkResponse=maybe(req.checkResponse, ident, opts.checkResponse),  #107 (line in Coconut source)
        redirectCount=opts.redirects,  #108 (line in Coconut source)
        cookieJar=opts.cookies))  #109 (line in Coconut source)
    modified = await modify(with_options)  #111 (line in Coconut source)
    return maybe(IO.__pure__(modified), _coconut_complex_partial(_authenticate, {1: modified}, 2, ()), opts.auth)  #112 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepare)  #97 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _prepared(modify: _coconut.typing.Callable[[Request], IO[Request]], opts: Options, url: str) -> IO[Req]:  #115 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(Req, opts.manager), prepare(modify, opts, url))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepared)  #115 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def prepareMethod(name: bytes, opts: Options, url: str) -> IO[Req]:  #119 (line in Coconut source)
    """
    prepareMethod :: Method -> Options -> String -> IO Req
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(_prepared)(_coconut_base_compose(_coconut.operator.methodcaller("_replace", method=name), (IO.__pure__, 0, False)), opts, url)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepareMethod)  #119 (line in Coconut source)


prepareGet: _coconut.typing.Callable[[Options, str], IO[Req]] = _coconut_partial(prepareMethod, b"GET")  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)
prepareHead: _coconut.typing.Callable[[Options, str], IO[Req]] = _coconut_partial(prepareMethod, b"HEAD")  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)
prepareOptions: _coconut.typing.Callable[[Options, str], IO[Req]] = _coconut_partial(prepareMethod, b"OPTIONS")  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)
prepareDelete: _coconut.typing.Callable[[Options, str], IO[Req]] = _coconut_partial(prepareMethod, b"DELETE")  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def preparePayloadMethod(  #132 (line in Coconut source)
    name: bytes,  #133 (line in Coconut source)
    opts: Options,  #134 (line in Coconut source)
    url: str,  #135 (line in Coconut source)
    payload: T.Any  #136 (line in Coconut source)
    ) -> IO[Req]:  #137 (line in Coconut source)
    """
    preparePayloadMethod :: Postable a => Method -> Options -> String -> a -> IO Req
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(_prepared)(_coconut_base_compose(_coconut.operator.methodcaller("_replace", method=name), (_coconut_partial(postPayload, payload), 0, False)), opts, url)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preparePayloadMethod)  #132 (line in Coconut source)


preparePost: _coconut.typing.Callable[[Options, str, T.Any], IO[Req]] = _coconut_partial(preparePayloadMethod, b"POST")  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def preparePut(opts: Options, url: str, payload: T.Any) -> IO[Req]:  #147 (line in Coconut source)
    """
    preparePut :: Putable a => Options -> String -> a -> IO Req
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(_prepared)(_coconut_base_compose(_coconut.operator.methodcaller("_replace", method=b"PUT"), (_coconut_partial(putPayload, payload), 0, False)), opts, url)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preparePut)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def preparePatch(opts: Options, url: str, payload: T.Any) -> IO[Req]:  #154 (line in Coconut source)
    """
    preparePatch :: Patchable a => Options -> String -> a -> IO Req
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(_prepared)(_coconut_base_compose(_coconut.operator.methodcaller("_replace", method=b"PATCH"), (_coconut_partial(patchPayload, payload), 0, False)), opts, url)  #158 (line in Coconut source)


# Running them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preparePatch)  #154 (line in Coconut source)


if TYPE_CHECKING:  #164 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def _with_manager(mgr: Mgr, use: _coconut.typing.Callable[[Manager], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #164 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #164 (line in Coconut source)
            if _coconut.isinstance(mgr, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(mgr, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #164 (line in Coconut source)
                pass  #164 (line in Coconut source)
            else:  #164 (line in Coconut source)
                _coconut.match_must_be_total(mgr)  #164 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        if _coconut.isinstance(mgr, Left):  #166 (line in Coconut source)
            settings = _coconut.fields_of(Left)(mgr)[0]  #166 (line in Coconut source)
            return withManager(settings, use)  #166 (line in Coconut source)
        if _coconut.isinstance(mgr, Right):  #167 (line in Coconut source)
            manager = _coconut.fields_of(Right)(mgr)[0]  #167 (line in Coconut source)
            return use(manager)  #167 (line in Coconut source)


        raise _coconut.NotImplementedError  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    @_coconut_match_params('1 mgr, use', {"mgr": 'Mgr'})  #165 (line in Coconut source)
    def _with_manager(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #164 (line in Coconut source)
        if not _coconut_match_check_1:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("use" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #166 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("use")  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Left):  #166 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Left, 'Left', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_19  #166 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_settings = _coconut_match_temp_20[0]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #166 (line in Coconut source)
                use = _coconut_match_set_name_use  #166 (line in Coconut source)

                return _coconut_tail_call_of(withManager)(settings, use)  #166 (line in Coconut source)

        if not _coconut_match_check_1:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #167 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("use" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #167 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("use")  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Right):  #167 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Right, 'Right', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_22  #167 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #167 (line in Coconut source)
                        _coconut_match_set_name_manager = _coconut_match_temp_23[0]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)
                manager = _coconut_match_set_name_manager  #167 (line in Coconut source)
                use = _coconut_match_set_name_use  #167 (line in Coconut source)

                return _coconut_tail_call_of(use)(manager)  #167 (line in Coconut source)



        if _coconut_match_check_1 is False:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_manager[A]:', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)




@_coconut_tco  #170 (line in Coconut source)
def readResponse(res: Response[BodyReader]) -> IO[Response[bytes]]:  #170 (line in Coconut source)
    """
    readResponse :: Response BodyReader -> IO (Response ByteString)
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda pieces: fmap(const(b"".join(pieces)), res), brConsume(res.responseBody))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readResponse)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def ignoreResponse(res: Response[BodyReader]) -> IO[Response[Unit]]:  #177 (line in Coconut source)
    """
    ignoreResponse :: Response BodyReader -> IO (Response ())
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.methodcaller("__fmap__", const(())), readResponse(res))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreResponse)  #177 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def _run(use: _coconut.typing.Callable[[Response[BodyReader]], IO[_coconut_typevar_A_1]], req: Req) -> IO[_coconut_typevar_A_1]:  #184 (line in Coconut source)
    return _coconut_tail_call_of(_with_manager)(req.reqManager, lambda manager: withResponse(req.reqRequest, manager, use))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #184 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def runRead(req: Req) -> IO[Response[bytes]]:  #188 (line in Coconut source)
    """
    runRead :: Run ByteString
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(_run)(readResponse, req)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRead)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def runIgnore(req: Req) -> IO[Response[Unit]]:  #195 (line in Coconut source)
    """
    runIgnore :: Run ()
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(_run)(ignoreResponse, req)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIgnore)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def runReadHistory(req: Req) -> IO[HistoriedResponse[bytes]]:  #202 (line in Coconut source)
    """
    runReadHistory :: RunHistory ByteString
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(_with_manager)(  #206 (line in Coconut source)
        req.reqManager,  #207 (line in Coconut source)
        lambda manager: withResponseHistory(req.reqRequest, manager, _read_final))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReadHistory)  #202 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def _read_final(res: HistoriedResponse[BodyReader]) -> IO[HistoriedResponse[bytes]]:  #212 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda pieces: fmap(const(b"".join(pieces)), res),  #214 (line in Coconut source)
        brConsume(  #212 (line in Coconut source)
        res.hrFinalResponse.responseBody))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_final)  #212 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def foldResponseBody(  #217 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_2, bytes], IO[_coconut_typevar_A_2]],  #218 (line in Coconut source)
    acc: _coconut_typevar_A_2,  #219 (line in Coconut source)
    res: Response[BodyReader]  #220 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #221 (line in Coconut source)
    """
    foldResponseBody :: (a -> ByteString -> IO a) -> a -> Response BodyReader -> IO a
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(brRead(res.responseBody).__bind__)(lambda piece: (  #225 (line in Coconut source)
        func(acc, piece).__bind__(lambda new: foldResponseBody(func, new, res))  #226 (line in Coconut source)
        if piece  #227 (line in Coconut source)
        else IO.__pure__(acc)))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldResponseBody)  #217 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #232 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def foldRequest(func:  #232 (line in Coconut source)
    _coconut.typing.Callable[[_coconut_typevar_A_3, bytes], IO[_coconut_typevar_A_3]],  #233 (line in Coconut source)
    init: _coconut_typevar_A_3,  #234 (line in Coconut source)
    req: Req  #235 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #236 (line in Coconut source)
    return _coconut_tail_call_of(_run)(_coconut_partial(foldResponseBody, func, init), req)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldRequest)  #232 (line in Coconut source)


__all__ = [  #239 (line in Coconut source)
    "defaultManagerSettings",  #240 (line in Coconut source)
    "defaults",  #241 (line in Coconut source)
    "prepare",  #242 (line in Coconut source)
    "prepareMethod",  #243 (line in Coconut source)
    "prepareGet",  #244 (line in Coconut source)
    "prepareHead",  #245 (line in Coconut source)
    "prepareOptions",  #246 (line in Coconut source)
    "prepareDelete",  #247 (line in Coconut source)
    "preparePayloadMethod",  #248 (line in Coconut source)
    "preparePost",  #249 (line in Coconut source)
    "preparePut",  #250 (line in Coconut source)
    "preparePatch",  #251 (line in Coconut source)
    "readResponse",  #252 (line in Coconut source)
    "ignoreResponse",  #253 (line in Coconut source)
    "runRead",  #254 (line in Coconut source)
    "runIgnore",  #255 (line in Coconut source)
    "runReadHistory",  #256 (line in Coconut source)
    "foldResponseBody",  #257 (line in Coconut source)
    "foldRequest"]  #258 (line in Coconut source)
