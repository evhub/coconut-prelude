#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7e9e8660

# Compiled with Coconut version 3.4.0-post_dev144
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
    _coconut_where_added_0 = renderSimpleQuery(  #69 (line in Coconut source)
        False, [(name.encode(), value.encode()) for name, value in params])  #70 (line in Coconut source)


    if params:  #66 (line in Coconut source)
        return _coconut_tail_call_of(req._replace)(  #61 (line in Coconut source)
                queryString=b"&".join(  #62 (line in Coconut source)
                    (part for part in (req.queryString, _coconut_where_added_0) if part.strip(b"?"))))  #63 (line in Coconut source)
    return req  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_query)  #60 (line in Coconut source)


_hSecurityToken: HeaderName = mk(b"X-Amz-Security-Token")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _add_session(token: Maybe[bytes], req: Request) -> Request:  #77 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(req, lambda value: _replace_header(_hSecurityToken, value, req), token)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_session)  #77 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def _authenticate(auth: Auth, req: Request) -> IO[Request]:  #81 (line in Coconut source)
        """The request with a header that says who it's from, which can depend on everything else in it."""  #81 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #81 (line in Coconut source)
            if _coconut.isinstance(auth, _coconut.unhandled_data_type(BasicAuth, 2)[0] or BasicAuth) or _coconut.isinstance(auth, _coconut.unhandled_data_type(OAuth2Bearer, 1)[0] or OAuth2Bearer) or _coconut.isinstance(auth, _coconut.unhandled_data_type(OAuth2Token, 1)[0] or OAuth2Token) or _coconut.isinstance(auth, _coconut.unhandled_data_type(AWSAuth, 4)[0] or AWSAuth) or _coconut.isinstance(auth, _coconut.unhandled_data_type(AWSFullAuth, 5)[0] or AWSFullAuth) or _coconut.isinstance(auth, _coconut.unhandled_data_type(OAuth1, 4)[0] or OAuth1):  #81 (line in Coconut source)
                pass  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(auth)  #81 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, BasicAuth, 'BasicAuth', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, OAuth2Bearer, 'OAuth2Bearer', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, OAuth2Token, 'OAuth2Token', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, AWSAuth, 'AWSAuth', 4)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, AWSFullAuth, 'AWSFullAuth', 5)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, OAuth1, 'OAuth1', 4)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        if _coconut.isinstance(auth, BasicAuth):  #84 (line in Coconut source)
            user = _coconut.data_fields_tuple(_coconut.fields_of(BasicAuth)(auth))[0]  #84 (line in Coconut source)
            password = _coconut.data_fields_tuple(_coconut.fields_of(BasicAuth)(auth))[1]  #84 (line in Coconut source)
            return IO.__pure__(  #84 (line in Coconut source)
                applyBasicAuth(user, password, req))  #85 (line in Coconut source)
        if _coconut.isinstance(auth, OAuth2Bearer):  #87 (line in Coconut source)
            _coconut_case_token_0 = _coconut.data_fields_tuple(_coconut.fields_of(OAuth2Bearer)(auth))[0]  #87 (line in Coconut source)
            return IO.__pure__(  #87 (line in Coconut source)
                _replace_header(hAuthorization, b"Bearer " + _coconut_case_token_0, req))  #88 (line in Coconut source)
        if _coconut.isinstance(auth, OAuth2Token):  #90 (line in Coconut source)
            _coconut_case_token_1 = _coconut.data_fields_tuple(_coconut.fields_of(OAuth2Token)(auth))[0]  #90 (line in Coconut source)
            return IO.__pure__(  #90 (line in Coconut source)
                _replace_header(hAuthorization, b"token " + _coconut_case_token_1, req))  #91 (line in Coconut source)
        if _coconut.isinstance(auth, AWSAuth):  #93 (line in Coconut source)
            _coconut_case_version_0 = _coconut.data_fields_tuple(_coconut.fields_of(AWSAuth)(auth))[0]  #93 (line in Coconut source)
            _coconut_case_key_0 = _coconut.data_fields_tuple(_coconut.fields_of(AWSAuth)(auth))[1]  #93 (line in Coconut source)
            _coconut_case_secret_0 = _coconut.data_fields_tuple(_coconut.fields_of(AWSAuth)(auth))[2]  #93 (line in Coconut source)
            _coconut_case_session_0 = _coconut.data_fields_tuple(_coconut.fields_of(AWSAuth)(auth))[3]  #93 (line in Coconut source)
            return _AWS.signRequest(_coconut_case_version_0, _coconut_case_key_0, _coconut_case_secret_0, _add_session(_coconut_case_session_0, req))  #94 (line in Coconut source)
        if _coconut.isinstance(auth, AWSFullAuth):  #95 (line in Coconut source)
            _coconut_case_version_1 = _coconut.data_fields_tuple(_coconut.fields_of(AWSFullAuth)(auth))[0]  #95 (line in Coconut source)
            _coconut_case_key_1 = _coconut.data_fields_tuple(_coconut.fields_of(AWSFullAuth)(auth))[1]  #95 (line in Coconut source)
            _coconut_case_secret_1 = _coconut.data_fields_tuple(_coconut.fields_of(AWSFullAuth)(auth))[2]  #95 (line in Coconut source)
            _coconut_case_session_1 = _coconut.data_fields_tuple(_coconut.fields_of(AWSFullAuth)(auth))[3]  #95 (line in Coconut source)
            where_ = _coconut.data_fields_tuple(_coconut.fields_of(AWSFullAuth)(auth))[4]  #95 (line in Coconut source)
            return _AWS.signRequestFull(_coconut_case_version_1, _coconut_case_key_1, _coconut_case_secret_1, where_, _add_session(_coconut_case_session_1, req))  #96 (line in Coconut source)
        if _coconut.isinstance(auth, OAuth1):  #97 (line in Coconut source)
            consumer = _coconut.data_fields_tuple(_coconut.fields_of(OAuth1)(auth))[0]  #97 (line in Coconut source)
            consumer_secret = _coconut.data_fields_tuple(_coconut.fields_of(OAuth1)(auth))[1]  #97 (line in Coconut source)
            _coconut_case_token_2 = _coconut.data_fields_tuple(_coconut.fields_of(OAuth1)(auth))[2]  #97 (line in Coconut source)
            _coconut_case_secret_2 = _coconut.data_fields_tuple(_coconut.fields_of(OAuth1)(auth))[3]  #97 (line in Coconut source)
            app = _OAuth.newOAuth._replace(  #98 (line in Coconut source)
                oauthConsumerKey=consumer, oauthConsumerSecret=consumer_secret)  #99 (line in Coconut source)
            return _OAuth.signOAuth(app, _OAuth.newCredential(_coconut_case_token_2, _coconut_case_secret_2), req)  #101 (line in Coconut source)


        raise _coconut.NotImplementedError  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('1 auth, req', {"auth": 'Auth', "req": 'Request', "return": 'IO[Request]'})  #81 (line in Coconut source)
    def _authenticate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """The request with a header that says who it's from, which can depend on everything else in it."""  #81 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #84 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, BasicAuth if TYPE_CHECKING or _coconut_type(BasicAuth) is _coconut_type else _coconut_checkable(BasicAuth)):  #84 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, BasicAuth, 'BasicAuth', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_1  #84 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_user = _coconut_match_temp_2[0]  #84 (line in Coconut source)
                        _coconut_match_set_name_password = _coconut_match_temp_2[1]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #84 (line in Coconut source)
                        _coconut_match_check_0 = None  #84 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, BasicAuth, 'BasicAuth', 2, ())  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                user = _coconut_match_set_name_user  #84 (line in Coconut source)
                password = _coconut_match_set_name_password  #84 (line in Coconut source)
                req = _coconut_match_set_name_req  #84 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(  #84 (line in Coconut source)
                    applyBasicAuth(user, password, req))  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, OAuth2Bearer if TYPE_CHECKING or _coconut_type(OAuth2Bearer) is _coconut_type else _coconut_checkable(OAuth2Bearer)):  #87 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, OAuth2Bearer, 'OAuth2Bearer', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_4  #87 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_5[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #87 (line in Coconut source)
                        _coconut_match_check_0 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, OAuth2Bearer, 'OAuth2Bearer', 1, ())  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                token = _coconut_match_set_name_token  #87 (line in Coconut source)
                req = _coconut_match_set_name_req  #87 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(  #87 (line in Coconut source)
                    _replace_header(hAuthorization, b"Bearer " + token, req))  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, OAuth2Token if TYPE_CHECKING or _coconut_type(OAuth2Token) is _coconut_type else _coconut_checkable(OAuth2Token)):  #90 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, OAuth2Token, 'OAuth2Token', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_7  #90 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_8[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #90 (line in Coconut source)
                        _coconut_match_check_0 = None  #90 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, OAuth2Token, 'OAuth2Token', 1, ())  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                token = _coconut_match_set_name_token  #90 (line in Coconut source)
                req = _coconut_match_set_name_req  #90 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(  #90 (line in Coconut source)
                    _replace_header(hAuthorization, b"token " + token, req))  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, AWSAuth if TYPE_CHECKING or _coconut_type(AWSAuth) is _coconut_type else _coconut_checkable(AWSAuth)):  #93 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, AWSAuth, 'AWSAuth', 4)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_10  #93 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_11[0]  #93 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_11[1]  #93 (line in Coconut source)
                        _coconut_match_set_name_secret = _coconut_match_temp_11[2]  #93 (line in Coconut source)
                        _coconut_match_set_name_session = _coconut_match_temp_11[3]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #93 (line in Coconut source)
                        _coconut_match_check_0 = None  #93 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, AWSAuth, 'AWSAuth', 4, ())  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                version = _coconut_match_set_name_version  #93 (line in Coconut source)
                key = _coconut_match_set_name_key  #93 (line in Coconut source)
                secret = _coconut_match_set_name_secret  #93 (line in Coconut source)
                session = _coconut_match_set_name_session  #93 (line in Coconut source)
                req = _coconut_match_set_name_req  #93 (line in Coconut source)

                return _coconut_tail_call_of(_AWS.signRequest)(version, key, secret, _add_session(session, req))  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #95 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, AWSFullAuth if TYPE_CHECKING or _coconut_type(AWSFullAuth) is _coconut_type else _coconut_checkable(AWSFullAuth)):  #95 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, AWSFullAuth, 'AWSFullAuth', 5)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_13  #95 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_14[0]  #95 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_14[1]  #95 (line in Coconut source)
                        _coconut_match_set_name_secret = _coconut_match_temp_14[2]  #95 (line in Coconut source)
                        _coconut_match_set_name_session = _coconut_match_temp_14[3]  #95 (line in Coconut source)
                        _coconut_match_set_name_where_ = _coconut_match_temp_14[4]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #95 (line in Coconut source)
                        _coconut_match_check_0 = None  #95 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, AWSFullAuth, 'AWSFullAuth', 5, ())  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                version = _coconut_match_set_name_version  #95 (line in Coconut source)
                key = _coconut_match_set_name_key  #95 (line in Coconut source)
                secret = _coconut_match_set_name_secret  #95 (line in Coconut source)
                session = _coconut_match_set_name_session  #95 (line in Coconut source)
                where_ = _coconut_match_set_name_where_  #95 (line in Coconut source)
                req = _coconut_match_set_name_req  #95 (line in Coconut source)

                return _coconut_tail_call_of(_AWS.signRequestFull)(version, key, secret, where_, _add_session(session, req))  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #97 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, OAuth1 if TYPE_CHECKING or _coconut_type(OAuth1) is _coconut_type else _coconut_checkable(OAuth1)):  #97 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, OAuth1, 'OAuth1', 4)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_16  #97 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_consumer = _coconut_match_temp_17[0]  #97 (line in Coconut source)
                        _coconut_match_set_name_consumer_secret = _coconut_match_temp_17[1]  #97 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_17[2]  #97 (line in Coconut source)
                        _coconut_match_set_name_secret = _coconut_match_temp_17[3]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #97 (line in Coconut source)
                        _coconut_match_check_0 = None  #97 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, OAuth1, 'OAuth1', 4, ())  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                consumer = _coconut_match_set_name_consumer  #97 (line in Coconut source)
                consumer_secret = _coconut_match_set_name_consumer_secret  #97 (line in Coconut source)
                token = _coconut_match_set_name_token  #97 (line in Coconut source)
                secret = _coconut_match_set_name_secret  #97 (line in Coconut source)
                req = _coconut_match_set_name_req  #97 (line in Coconut source)

                app = _OAuth.newOAuth._replace(  #98 (line in Coconut source)
                    oauthConsumerKey=consumer, oauthConsumerSecret=consumer_secret)  #99 (line in Coconut source)
                return _coconut_tail_call_of(_OAuth.signOAuth)(app, _OAuth.newCredential(token, secret), req)  #101 (line in Coconut source)



        if not _coconut_match_check_0:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _authenticate', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #81 (line in Coconut source)




@do  #104 (line in Coconut source)
@_coconut_lazy_annotated  #105 (line in Coconut source)
async def prepare(  #105 (line in Coconut source)
    modify: _coconut.typing.Callable[[Request], IO[Request]],  #106 (line in Coconut source)
    opts: Options,  #107 (line in Coconut source)
    url: str  #108 (line in Coconut source)
    ) -> IO[Request]:  #109 (line in Coconut source)
    req = await asIO(parseUrlThrow(url))  #110 (line in Coconut source)
    with_options = _add_query(opts.params, req._replace(  #111 (line in Coconut source)
        requestHeaders=[*map(_to_header, opts.headers), *req.requestHeaders],  #112 (line in Coconut source)
        proxy=opts.proxy,  #113 (line in Coconut source)
        checkResponse=maybe(req.checkResponse, ident, opts.checkResponse),  #114 (line in Coconut source)
        redirectCount=opts.redirects,  #115 (line in Coconut source)
        cookieJar=opts.cookies))  #116 (line in Coconut source)
    modified = await modify(with_options)  #118 (line in Coconut source)
    return maybe(IO.__pure__(modified), _coconut_complex_partial(_authenticate, {1: modified}, 2, ()), opts.auth)  #119 (line in Coconut source)



@_coconut_tco  #122 (line in Coconut source)
def _prepared(modify: _coconut.typing.Callable[[Request], IO[Request]], opts: Options, url: str) -> IO[Req]:  #122 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(Req, opts.manager), prepare(modify, opts, url))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepared)  #122 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def prepareMethod(name: bytes, opts: Options, url: str) -> IO[Req]:  #126 (line in Coconut source)
    """
    prepareMethod :: Method -> Options -> String -> IO Req
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_prepared)(_coconut_base_compose(_coconut.operator.methodcaller("_replace", method=name), (IO.__pure__, 0, False)), opts, url)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepareMethod)  #126 (line in Coconut source)


prepareGet: _coconut.typing.Callable[[Options, str], IO[Req]] = _coconut_partial(prepareMethod, b"GET")  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)
prepareHead: _coconut.typing.Callable[[Options, str], IO[Req]] = _coconut_partial(prepareMethod, b"HEAD")  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)
prepareOptions: _coconut.typing.Callable[[Options, str], IO[Req]] = _coconut_partial(prepareMethod, b"OPTIONS")  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)
prepareDelete: _coconut.typing.Callable[[Options, str], IO[Req]] = _coconut_partial(prepareMethod, b"DELETE")  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def preparePayloadMethod(  #139 (line in Coconut source)
    name: bytes,  #140 (line in Coconut source)
    opts: Options,  #141 (line in Coconut source)
    url: str,  #142 (line in Coconut source)
    payload: T.Any  #143 (line in Coconut source)
    ) -> IO[Req]:  #144 (line in Coconut source)
    """
    preparePayloadMethod :: Postable a => Method -> Options -> String -> a -> IO Req
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(_prepared)(_coconut_base_compose(_coconut.operator.methodcaller("_replace", method=name), (_coconut_partial(postPayload, payload), 0, False)), opts, url)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preparePayloadMethod)  #139 (line in Coconut source)


preparePost: _coconut.typing.Callable[[Options, str, T.Any], IO[Req]] = _coconut_partial(preparePayloadMethod, b"POST")  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def preparePut(opts: Options, url: str, payload: T.Any) -> IO[Req]:  #154 (line in Coconut source)
    """
    preparePut :: Putable a => Options -> String -> a -> IO Req
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(_prepared)(_coconut_base_compose(_coconut.operator.methodcaller("_replace", method=b"PUT"), (_coconut_partial(putPayload, payload), 0, False)), opts, url)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preparePut)  #154 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def preparePatch(opts: Options, url: str, payload: T.Any) -> IO[Req]:  #161 (line in Coconut source)
    """
    preparePatch :: Patchable a => Options -> String -> a -> IO Req
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(_prepared)(_coconut_base_compose(_coconut.operator.methodcaller("_replace", method=b"PATCH"), (_coconut_partial(patchPayload, payload), 0, False)), opts, url)  #165 (line in Coconut source)


# Running them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preparePatch)  #161 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _with_manager(mgr: Mgr, use: _coconut.typing.Callable[[Manager], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #171 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #171 (line in Coconut source)
            if _coconut.isinstance(mgr, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(mgr, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #171 (line in Coconut source)
                pass  #171 (line in Coconut source)
            else:  #171 (line in Coconut source)
                _coconut.match_must_be_total(mgr)  #171 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        if _coconut.isinstance(mgr, Left):  #173 (line in Coconut source)
            settings = _coconut.data_fields_tuple(_coconut.fields_of(Left)(mgr))[0]  #173 (line in Coconut source)
            return withManager(settings, use)  #173 (line in Coconut source)
        if _coconut.isinstance(mgr, Right):  #174 (line in Coconut source)
            manager = _coconut.data_fields_tuple(_coconut.fields_of(Right)(mgr))[0]  #174 (line in Coconut source)
            return use(manager)  #174 (line in Coconut source)


        raise _coconut.NotImplementedError  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('1 mgr, use', {"mgr": 'Mgr'})  #171 (line in Coconut source)
    def _with_manager(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
        if not _coconut_match_check_1:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("use" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("use")  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #173 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Left, 'Left', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_19  #173 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_settings = _coconut_match_temp_20[0]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_1 = True  #173 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #173 (line in Coconut source)
                        _coconut_match_check_1 = None  #173 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, Left, 'Left', 1, ())  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #173 (line in Coconut source)
                use = _coconut_match_set_name_use  #173 (line in Coconut source)

                return _coconut_tail_call_of(withManager)(settings, use)  #173 (line in Coconut source)

        if not _coconut_match_check_1:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("use" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("use")  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #174 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Right, 'Right', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_22  #174 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_manager = _coconut_match_temp_23[0]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_1 = True  #174 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #174 (line in Coconut source)
                        _coconut_match_check_1 = None  #174 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, Right, 'Right', 1, ())  #174 (line in Coconut source)
            if _coconut_match_check_1:  #174 (line in Coconut source)
                manager = _coconut_match_set_name_manager  #174 (line in Coconut source)
                use = _coconut_match_set_name_use  #174 (line in Coconut source)

                return _coconut_tail_call_of(use)(manager)  #174 (line in Coconut source)



        if not _coconut_match_check_1:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_manager[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #171 (line in Coconut source)




@_coconut_tco  #177 (line in Coconut source)
def readResponse(res: Response[BodyReader]) -> IO[Response[bytes]]:  #177 (line in Coconut source)
    """
    readResponse :: Response BodyReader -> IO (Response ByteString)
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda pieces: fmap(const(b"".join(pieces)), res), brConsume(res.responseBody))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readResponse)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def ignoreResponse(res: Response[BodyReader]) -> IO[Response[Unit]]:  #184 (line in Coconut source)
    """
    ignoreResponse :: Response BodyReader -> IO (Response ())
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.methodcaller("__fmap__", const(())), readResponse(res))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreResponse)  #184 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def _run(use: _coconut.typing.Callable[[Response[BodyReader]], IO[_coconut_typevar_A_1]], req: Req) -> IO[_coconut_typevar_A_1]:  #191 (line in Coconut source)
    return _coconut_tail_call_of(_with_manager)(req.reqManager, lambda manager: withResponse(req.reqRequest, manager, use))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #191 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def runRead(req: Req) -> IO[Response[bytes]]:  #195 (line in Coconut source)
    """
    runRead :: Run ByteString
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(_run)(readResponse, req)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRead)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def runIgnore(req: Req) -> IO[Response[Unit]]:  #202 (line in Coconut source)
    """
    runIgnore :: Run ()
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(_run)(ignoreResponse, req)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIgnore)  #202 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def runReadHistory(req: Req) -> IO[HistoriedResponse[bytes]]:  #209 (line in Coconut source)
    """
    runReadHistory :: RunHistory ByteString
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(_with_manager)(  #213 (line in Coconut source)
        req.reqManager,  #214 (line in Coconut source)
        lambda manager: withResponseHistory(req.reqRequest, manager, _read_final))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReadHistory)  #209 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def _read_final(  #219 (line in Coconut source)
    res: HistoriedResponse[BodyReader]  #220 (line in Coconut source)
    ) -> IO[HistoriedResponse[bytes]]:  #221 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda pieces: fmap(const(b"".join(pieces)), res),  #223 (line in Coconut source)
        brConsume(  #221 (line in Coconut source)
        res.hrFinalResponse.responseBody))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_final)  #219 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def foldResponseBody(  #226 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_2, bytes], IO[_coconut_typevar_A_2]],  #227 (line in Coconut source)
    acc: _coconut_typevar_A_2,  #228 (line in Coconut source)
    res: Response[BodyReader]  #229 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #230 (line in Coconut source)
    """
    foldResponseBody :: (a -> ByteString -> IO a) -> a -> Response BodyReader -> IO a
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(brRead(res.responseBody).__bind__)(lambda piece: (  #234 (line in Coconut source)
        func(acc, piece).__bind__(lambda new: foldResponseBody(func, new, res))  #235 (line in Coconut source)
        if piece  #236 (line in Coconut source)
        else IO.__pure__(acc)))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldResponseBody)  #226 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #241 (line in Coconut source)

@_coconut_tco  #241 (line in Coconut source)
def foldRequest(func:  #241 (line in Coconut source)
    _coconut.typing.Callable[[_coconut_typevar_A_3, bytes], IO[_coconut_typevar_A_3]],  #242 (line in Coconut source)
    init: _coconut_typevar_A_3,  #243 (line in Coconut source)
    req: Req  #244 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #245 (line in Coconut source)
    return _coconut_tail_call_of(_run)(_coconut_partial(foldResponseBody, func, init), req)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldRequest)  #241 (line in Coconut source)


__all__ = [  #248 (line in Coconut source)
    "defaultManagerSettings",  #249 (line in Coconut source)
    "defaults",  #250 (line in Coconut source)
    "prepare",  #251 (line in Coconut source)
    "prepareMethod",  #252 (line in Coconut source)
    "prepareGet",  #253 (line in Coconut source)
    "prepareHead",  #254 (line in Coconut source)
    "prepareOptions",  #255 (line in Coconut source)
    "prepareDelete",  #256 (line in Coconut source)
    "preparePayloadMethod",  #257 (line in Coconut source)
    "preparePost",  #258 (line in Coconut source)
    "preparePut",  #259 (line in Coconut source)
    "preparePatch",  #260 (line in Coconut source)
    "readResponse",  #261 (line in Coconut source)
    "ignoreResponse",  #262 (line in Coconut source)
    "runRead",  #263 (line in Coconut source)
    "runIgnore",  #264 (line in Coconut source)
    "runReadHistory",  #265 (line in Coconut source)
    "foldResponseBody",  #266 (line in Coconut source)
    "foldRequest"]  #267 (line in Coconut source)
