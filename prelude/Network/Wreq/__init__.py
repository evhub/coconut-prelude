#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x79d4663c

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../prelude-source/Network/Wreq/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wreq (the wreq package): the easiest way to use a web service, with
lenses for the options of a request, and for what's in its response.

    from prelude.Network.Wreq import *
    from prelude.Control.Lens import operator ^., operator ^?, operator .~

    r = unIO(get("https://httpbin.org/get"))
    r ^. responseStatus .. statusCode              # 200
    r ^? responseHeader("Content-Type")            # Just(b"application/json")
    r ^? responseBody .. key("url") .. _String     # with Data.Aeson.Lens

    opts = defaults |> param("q") .~ ["haskell"] |> header("Accept") .~ ["application/json"]
    getWith(opts, "https://httpbin.org/get")

    post(url, [("name", "Ann"), ("age", 3)])       # a form
    post(url, [partText("title", "Me"), partFile("photo", "me.jpg")])  # with files
    post(url, toJSON({"name": "Ann"}))             # JSON
    asJSON(User, r)                                # a Response[User]

    getWith(defaults |> auth .~ Just(basicAuth(b"user", b"pass")), url)

A response that isn't a success throws an HttpException, unless checkResponse
says otherwise. To send several requests that share cookies and connections,
use Network.Wreq.Session, which has the same functions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #28 (line in Coconut source)

from prelude.base.classes import fmap  #30 (line in Coconut source)
from prelude.base.classes import bind  #30 (line in Coconut source)
from prelude.base.classes import pure  #30 (line in Coconut source)
from prelude.base.io import IO  #31 (line in Coconut source)
from prelude.base.show import show  #32 (line in Coconut source)
from prelude.base.types import Just  #33 (line in Coconut source)
from prelude.base.types import Left  #33 (line in Coconut source)
from prelude.base.types import Maybe  #33 (line in Coconut source)
from prelude.base.types import Right  #33 (line in Coconut source)
from prelude.base.types import Unit  #33 (line in Coconut source)
from prelude.base.types import nothing  #33 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #34 (line in Coconut source)
from prelude.Data.Aeson import Value  #35 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #35 (line in Coconut source)
from prelude.Network.HTTP.Client import HistoriedResponse  #36 (line in Coconut source)
from prelude.Network.HTTP.Client import Proxy  #36 (line in Coconut source)
from prelude.Network.HTTP.Client import Response  #36 (line in Coconut source)
from prelude.Network.HTTP.Client import withManager as _withManager  #36 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import Part  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partBS  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partFile  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partFileSource  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partLBS  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #43 (line in Coconut source)
from prelude.Network.Wreq.Internal import defaultManagerSettings  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import defaults  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import foldRequest  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareDelete  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareGet  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareHead  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareMethod  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareOptions  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import preparePatch  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import preparePayloadMethod  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import preparePost  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import preparePut  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import runIgnore  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import runRead  #44 (line in Coconut source)
from prelude.Network.Wreq.Internal import runReadHistory  #44 (line in Coconut source)
from prelude.Network.Wreq.Lens import Cookie  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import Link  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import Status  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import atto  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import atto_  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import auth  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import checkResponse  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookie  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookieDomain  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookieExpiryTime  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookieName  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookiePath  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookieValue  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookies  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import header  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import headers  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import hrFinalRequest  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import hrFinalResponse  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import hrRedirects  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import linkParams  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import linkURL  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import manager  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import param  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import params  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import partContentType  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import partFileName  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import partGetBody  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import partName  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import proxy  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import redirects  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseBody  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseCookie  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseCookieJar  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseHeader  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseHeaders  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseLink  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseStatus  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import statusCode  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Lens import statusMessage  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Network.Wreq.Types import AWSAuth  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Network.Wreq.Types import AWSAuthVersion  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Network.Wreq.Types import AWSFullAuth  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Network.Wreq.Types import AWSv4  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Network.Wreq.Types import Auth  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Network.Wreq.Types import BasicAuth  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Network.Wreq.Types import FormParam  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Network.Wreq.Types import JSONError  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Network.Wreq.Types import OAuth1  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Network.Wreq.Types import OAuth2Bearer  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Network.Wreq.Types import OAuth2Token  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Network.Wreq.Types import Options  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Network.Wreq.Types import Payload  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Network.Wreq.Types import Raw  # NOQA (re-exported)  #102 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def getWith(opts: Options, url: str) -> IO[Response[bytes]]:  #120 (line in Coconut source)
    """
    getWith :: Options -> String -> IO (Response ByteString)
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareGet(opts, url), runRead)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getWith)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def get(url: str) -> IO[Response[bytes]]:  #127 (line in Coconut source)
    """
    get :: String -> IO (Response ByteString)
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(getWith)(defaults, url)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def postWith(opts: Options, url: str, payload: T.Any) -> IO[Response[bytes]]:  #134 (line in Coconut source)
    """
    postWith :: Postable a => Options -> String -> a -> IO (Response ByteString)
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePost(opts, url, payload), runRead)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postWith)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def post(url: str, payload: T.Any) -> IO[Response[bytes]]:  #141 (line in Coconut source)
    """
    post :: Postable a => String -> a -> IO (Response ByteString)
    -- the payload is a form, Parts, bytes, or JSON (see putPayload)
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(postWith)(defaults, url, payload)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(post)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def putWith(opts: Options, url: str, payload: T.Any) -> IO[Response[bytes]]:  #149 (line in Coconut source)
    """
    putWith :: Putable a => Options -> String -> a -> IO (Response ByteString)
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePut(opts, url, payload), runRead)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWith)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def put(url: str, payload: T.Any) -> IO[Response[bytes]]:  #156 (line in Coconut source)
    """
    put :: Putable a => String -> a -> IO (Response ByteString)
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(putWith)(defaults, url, payload)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def patchWith(opts: Options, url: str, payload: T.Any) -> IO[Response[bytes]]:  #163 (line in Coconut source)
    """
    patchWith :: Patchable a => Options -> String -> a -> IO (Response ByteString)
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePatch(opts, url, payload), runRead)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patchWith)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def patch(url: str, payload: T.Any) -> IO[Response[bytes]]:  #170 (line in Coconut source)
    """
    patch :: Patchable a => String -> a -> IO (Response ByteString)
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(patchWith)(defaults, url, payload)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patch)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def headWith(opts: Options, url: str) -> IO[Response[Unit]]:  #177 (line in Coconut source)
    """
    headWith :: Options -> String -> IO (Response ())
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareHead(opts, url), runIgnore)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headWith)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def head_(url: str) -> IO[Response[Unit]]:  #184 (line in Coconut source)
    """
    head_ :: String -> IO (Response ())
    -- without following redirects
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(headWith)(defaults._replace(redirects=0), url)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head_)  #184 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def optionsWith(opts: Options, url: str) -> IO[Response[Unit]]:  #192 (line in Coconut source)
    """
    optionsWith :: Options -> String -> IO (Response ())
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareOptions(opts, url), runIgnore)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionsWith)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def options(url: str) -> IO[Response[Unit]]:  #199 (line in Coconut source)
    """
    options :: String -> IO (Response ())
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(optionsWith)(defaults, url)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(options)  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def deleteWith(opts: Options, url: str) -> IO[Response[bytes]]:  #206 (line in Coconut source)
    """
    deleteWith :: Options -> String -> IO (Response ByteString)
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareDelete(opts, url), runRead)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteWith)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def delete(url: str) -> IO[Response[bytes]]:  #213 (line in Coconut source)
    """
    delete :: String -> IO (Response ByteString)
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(deleteWith)(defaults, url)  #217 (line in Coconut source)


# Other methods:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #213 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def customMethodWith(name: str, opts: Options, url: str) -> IO[Response[bytes]]:  #223 (line in Coconut source)
    """
    customMethodWith :: String -> Options -> String -> IO (Response ByteString)
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareMethod(name.encode(), opts, url), runRead)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customMethodWith)  #223 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def customMethod(name: str, url: str) -> IO[Response[bytes]]:  #230 (line in Coconut source)
    """
    customMethod :: String -> String -> IO (Response ByteString)
    -- such as customMethod("TRACE", url)
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(customMethodWith)(name, defaults, url)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customMethod)  #230 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def customPayloadMethodWith(  #238 (line in Coconut source)
    name: str,  #239 (line in Coconut source)
    opts: Options,  #240 (line in Coconut source)
    url: str,  #241 (line in Coconut source)
    payload: T.Any  #242 (line in Coconut source)
    ) -> IO[Response[bytes]]:  #243 (line in Coconut source)
    """
    customPayloadMethodWith :: Postable a => String -> Options -> String -> a -> IO (Response ByteString)
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePayloadMethod(name.encode(), opts, url, payload), runRead)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customPayloadMethodWith)  #238 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def customPayloadMethod(name: str, url: str, payload: T.Any) -> IO[Response[bytes]]:  #250 (line in Coconut source)
    """
    customPayloadMethod :: Postable a => String -> String -> a -> IO (Response ByteString)
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(customPayloadMethodWith)(name, defaults, url, payload)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customPayloadMethod)  #250 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def customHistoriedMethodWith(  #257 (line in Coconut source)
    name: str,  #258 (line in Coconut source)
    opts: Options,  #259 (line in Coconut source)
    url: str  #260 (line in Coconut source)
    ) -> IO[HistoriedResponse[bytes]]:  #261 (line in Coconut source)
    """
    customHistoriedMethodWith :: String -> Options -> String -> IO (HistoriedResponse ByteString)
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareMethod(name.encode(), opts, url), runReadHistory)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customHistoriedMethodWith)  #257 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def customHistoriedMethod(name: str, url: str) -> IO[HistoriedResponse[bytes]]:  #268 (line in Coconut source)
    """
    customHistoriedMethod :: String -> String -> IO (HistoriedResponse ByteString)
    -- with the redirects that led to the response
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(customHistoriedMethodWith)(name, defaults, url)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customHistoriedMethod)  #268 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def customHistoriedPayloadMethodWith(  #276 (line in Coconut source)
    name: str,  #277 (line in Coconut source)
    opts: Options,  #278 (line in Coconut source)
    url: str,  #279 (line in Coconut source)
    payload: T.Any  #280 (line in Coconut source)
    ) -> IO[HistoriedResponse[bytes]]:  #281 (line in Coconut source)
    """
    customHistoriedPayloadMethodWith :: Postable a => String -> Options -> String -> a -> IO (HistoriedResponse ByteString)
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePayloadMethod(name.encode(), opts, url, payload), runReadHistory)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customHistoriedPayloadMethodWith)  #276 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def customHistoriedPayloadMethod(  #288 (line in Coconut source)
    name: str,  #289 (line in Coconut source)
    url: str,  #290 (line in Coconut source)
    payload: T.Any  #291 (line in Coconut source)
    ) -> IO[HistoriedResponse[bytes]]:  #292 (line in Coconut source)
    """
    customHistoriedPayloadMethod :: Postable a => String -> String -> a -> IO (HistoriedResponse ByteString)
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(customHistoriedPayloadMethodWith)(name, defaults, url, payload)  #296 (line in Coconut source)


# Piece by piece:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customHistoriedPayloadMethod)  #288 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #302 (line in Coconut source)

@_coconut_tco  #310 (line in Coconut source)
def foldGetWith(  #302 (line in Coconut source)
    opts: Options,  #303 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_0, bytes], IO[_coconut_typevar_A_0]],  #304 (line in Coconut source)
    init: _coconut_typevar_A_0,  #305 (line in Coconut source)
    url: str  #306 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #307 (line in Coconut source)
    """
    foldGetWith :: Options -> (a -> ByteString -> IO a) -> a -> String -> IO a
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareGet(opts, url), _coconut_partial(foldRequest, func, init))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldGetWith)  #302 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def foldGet(func: _coconut.typing.Callable[[_coconut_typevar_A_1, bytes], IO[_coconut_typevar_A_1]], init: _coconut_typevar_A_1, url: str) -> IO[_coconut_typevar_A_1]:  #314 (line in Coconut source)
    """
    foldGet :: (a -> ByteString -> IO a) -> a -> String -> IO a
    -- a fold over a response's body as it arrives, so that all of it is never
    --  in memory
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(foldGetWith)(defaults, func, init, url)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldGet)  #314 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def withManager(use: _coconut.typing.Callable[[Options], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #323 (line in Coconut source)
    """
    withManager :: (Options -> IO a) -> IO a
    -- options that share connections
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(_withManager)(  #328 (line in Coconut source)
        defaultManagerSettings, lambda shared: use(defaults._replace(manager=Right(shared))))  #329 (line in Coconut source)


# JSON:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withManager)  #323 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def _is_json(content_type: bytes) -> bool:  #336 (line in Coconut source)
    _coconut_where_kind_0 = content_type.split(b";")[0].strip().lower()  #341 (line in Coconut source)


    if TYPE_CHECKING:  #336 (line in Coconut source)
        return (_coconut_where_kind_0 == b"application/json"  #337 (line in Coconut source)
            or _coconut_where_kind_0.startswith(b"application/")  #338 (line in Coconut source)
            and _coconut_where_kind_0.endswith(b"+json"))  #339 (line in Coconut source)
    else:  #337 (line in Coconut source)
        _coconut_tail_operand_0 = _coconut_where_kind_0 == b"application/json"  #337 (line in Coconut source)
        if _coconut_tail_operand_0:  #338 (line in Coconut source)
            return _coconut_tail_operand_0  #338 (line in Coconut source)
        _coconut_tail_operand_0 = _coconut_where_kind_0.startswith(b"application/")  #338 (line in Coconut source)
        if not _coconut_tail_operand_0:  #339 (line in Coconut source)
            return _coconut_tail_operand_0  #339 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_kind_0.endswith)(b"+json")  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_json)  #336 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def asJSON(tp: T.Any, res: Response[bytes]) -> T.Any:  #344 (line in Coconut source)
    """
    asJSON :: (MonadThrow m, FromJSON a) => Response ByteString -> m (Response a)
    -- the response with its body decoded as a type (which is given first), or
    --  a JSONError if it isn't one, or if the response isn't JSON at all
    """  #349 (line in Coconut source)
    _coconut_where_content_type_0 = dict(res.responseHeaders[::-1]).get(hContentType, b"unknown")  #357 (line in Coconut source)


    _coconut_case_match_to_0 = _is_json(_coconut_where_content_type_0), eitherDecode(tp, res.responseBody)  #350 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #351 (line in Coconut source)
    if TYPE_CHECKING:  #351 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #351 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #351 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is False):  #351 (line in Coconut source)
        _coconut_case_match_check_0 = True  #351 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #351 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #351 (line in Coconut source)
        return _coconut_tail_call_of(throwM)(  #351 (line in Coconut source)
            JSONError(f"content type of response is {show(_coconut_where_content_type_0)}"))  #352 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #354 (line in Coconut source)
        if not TYPE_CHECKING:  #354 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #354 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #354 (line in Coconut source)
            if TYPE_CHECKING:  #354 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #354 (line in Coconut source)
                assert _coconut_case_match_to_0[0] is not False  #354 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #354 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #354 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #354 (line in Coconut source)
                err = _coconut_sentinel  #354 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #354 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_case_match_to_0[1]  #354 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left):  #354 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #354 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #354 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_1[0]  #354 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #354 (line in Coconut source)
            if _coconut_case_match_check_0:  #354 (line in Coconut source)
                err = _coconut_match_set_name_err  #354 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #354 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Left(err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #354 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #354 (line in Coconut source)
            return _coconut_tail_call_of(throwM)(JSONError(err))  #354 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #355 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #355 (line in Coconut source)
            if TYPE_CHECKING:  #355 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #355 (line in Coconut source)
                assert _coconut_case_match_to_0[0] is not False  #355 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[1], _coconut.unhandled_data_type(Left, 1)[0] or Left)  #355 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #355 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #355 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #355 (line in Coconut source)
                value = _coconut_sentinel  #355 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #355 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0[1]  #355 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right):  #355 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #355 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #355 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_3[0]  #355 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #355 (line in Coconut source)
            if _coconut_case_match_check_0:  #355 (line in Coconut source)
                value = _coconut_match_set_name_value  #355 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #355 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Right(value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #355 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #355 (line in Coconut source)
            return _coconut_tail_call_of(pure)(fmap(const(value), res))  #355 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #350 (line in Coconut source)
        if TYPE_CHECKING:  #350 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #350 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #350 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #350 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut_case_match_to_0[1]  #350 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 is False:  #350 (line in Coconut source)
                    _coconut.match_already_handled()  #350 (line in Coconut source)
                else:  #350 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #350 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #350 (line in Coconut source)
                        _coconut.match_already_handled()  #350 (line in Coconut source)
                    else:  #350 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #350 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #350 (line in Coconut source)
            else:  #350 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #350 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #350 (line in Coconut source)

    raise _coconut_MatchError('match _is_json(content_type), eitherDecode(tp, res.responseBody):', _coconut_case_match_to_0)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asJSON)  #344 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def asValue(res: Response[bytes]) -> T.Any:  #360 (line in Coconut source)
    """
    asValue :: MonadThrow m => Response ByteString -> m (Response Value)
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(asJSON)(Value, res)  #364 (line in Coconut source)


# Authentication (for the auth lens):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asValue)  #360 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def basicAuth(user: bytes, password: bytes) -> Auth:  #370 (line in Coconut source)
    """
    basicAuth :: ByteString -> ByteString -> Auth
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(BasicAuth)(user, password)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(basicAuth)  #370 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def oauth1Auth(  #377 (line in Coconut source)
    consumer_token: bytes,  #378 (line in Coconut source)
    consumer_secret: bytes,  #379 (line in Coconut source)
    token: bytes,  #380 (line in Coconut source)
    secret: bytes  #381 (line in Coconut source)
    ) -> Auth:  #382 (line in Coconut source)
    """
    oauth1Auth :: ByteString -> ByteString -> ByteString -> ByteString -> Auth
    -- the application's token and secret, and then the user's (see
    --  Web.Authenticate.OAuth for how to get those)
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(OAuth1)(consumer_token, consumer_secret, token, secret)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oauth1Auth)  #377 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def oauth2Bearer(token: bytes) -> Auth:  #391 (line in Coconut source)
    """
    oauth2Bearer :: ByteString -> Auth
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(OAuth2Bearer)(token)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oauth2Bearer)  #391 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def oauth2Token(token: bytes) -> Auth:  #398 (line in Coconut source)
    """
    oauth2Token :: ByteString -> Auth
    -- the kind that GitHub uses
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of(OAuth2Token)(token)  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oauth2Token)  #398 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def awsAuth(version: AWSAuthVersion, key: bytes, secret: bytes) -> Auth:  #406 (line in Coconut source)
    """
    awsAuth :: AWSAuthVersion -> ByteString -> ByteString -> Auth
    -- signs requests to Amazon's services, with an access key and its secret;
    --  the version is AWSv4()
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(AWSAuth)(version, key, secret, nothing)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(awsAuth)  #406 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def awsSessionTokenAuth(  #415 (line in Coconut source)
    version: AWSAuthVersion,  #416 (line in Coconut source)
    key: bytes,  #417 (line in Coconut source)
    secret: bytes,  #418 (line in Coconut source)
    session_token: bytes  #419 (line in Coconut source)
    ) -> Auth:  #420 (line in Coconut source)
    """
    awsSessionTokenAuth :: AWSAuthVersion -> ByteString -> ByteString -> ByteString -> Auth
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(AWSAuth)(version, key, secret, Just(session_token))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(awsSessionTokenAuth)  #415 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def awsFullAuth(  #427 (line in Coconut source)
    version: AWSAuthVersion,  #428 (line in Coconut source)
    key: bytes,  #429 (line in Coconut source)
    secret: bytes,  #430 (line in Coconut source)
    session_token: Maybe[bytes],  #431 (line in Coconut source)
    service_and_region: Maybe[(_coconut.typing.Tuple[bytes, bytes])]  #432 (line in Coconut source)
    ) -> Auth:  #433 (line in Coconut source)
    """
    awsFullAuth :: AWSAuthVersion -> ByteString -> ByteString -> Maybe ByteString -> Maybe (ByteString, ByteString) -> Auth
    -- for hosts whose names don't say which service and region they're for
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of(AWSFullAuth)(version, key, secret, session_token, service_and_region)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(awsFullAuth)  #427 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def httpProxy(host: bytes, port: int) -> Proxy:  #441 (line in Coconut source)
    """
    httpProxy :: ByteString -> Int -> Proxy
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(Proxy)(host, port)  #445 (line in Coconut source)


# Parts of a form:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpProxy)  #441 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def partText(name: str, value: str) -> Part:  #451 (line in Coconut source)
    """
    partText :: Text -> Text -> Part
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of(partBS)(name, value.encode())  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partText)  #451 (line in Coconut source)


partString = partText  #458 (line in Coconut source)


__all__ = [  #461 (line in Coconut source)
    "defaults",  #462 (line in Coconut source)
    "Proxy",  #463 (line in Coconut source)
    "Response",  #464 (line in Coconut source)
    "HistoriedResponse",  #465 (line in Coconut source)
    "Cookie",  #466 (line in Coconut source)
    "Link",  #467 (line in Coconut source)
    "Status",  #468 (line in Coconut source)
    "atto",  #469 (line in Coconut source)
    "atto_",  #470 (line in Coconut source)
    "auth",  #471 (line in Coconut source)
    "checkResponse",  #472 (line in Coconut source)
    "cookie",  #473 (line in Coconut source)
    "cookieDomain",  #474 (line in Coconut source)
    "cookieExpiryTime",  #475 (line in Coconut source)
    "cookieName",  #476 (line in Coconut source)
    "cookiePath",  #477 (line in Coconut source)
    "cookieValue",  #478 (line in Coconut source)
    "cookies",  #479 (line in Coconut source)
    "header",  #480 (line in Coconut source)
    "headers",  #481 (line in Coconut source)
    "hrFinalRequest",  #482 (line in Coconut source)
    "hrFinalResponse",  #483 (line in Coconut source)
    "hrRedirects",  #484 (line in Coconut source)
    "linkParams",  #485 (line in Coconut source)
    "linkURL",  #486 (line in Coconut source)
    "manager",  #487 (line in Coconut source)
    "param",  #488 (line in Coconut source)
    "params",  #489 (line in Coconut source)
    "partContentType",  #490 (line in Coconut source)
    "partFileName",  #491 (line in Coconut source)
    "partGetBody",  #492 (line in Coconut source)
    "partName",  #493 (line in Coconut source)
    "proxy",  #494 (line in Coconut source)
    "redirects",  #495 (line in Coconut source)
    "responseBody",  #496 (line in Coconut source)
    "responseCookie",  #497 (line in Coconut source)
    "responseCookieJar",  #498 (line in Coconut source)
    "responseHeader",  #499 (line in Coconut source)
    "responseHeaders",  #500 (line in Coconut source)
    "responseLink",  #501 (line in Coconut source)
    "responseStatus",  #502 (line in Coconut source)
    "statusCode",  #503 (line in Coconut source)
    "statusMessage",  #504 (line in Coconut source)
    "AWSAuth",  #505 (line in Coconut source)
    "AWSAuthVersion",  #506 (line in Coconut source)
    "AWSFullAuth",  #507 (line in Coconut source)
    "AWSv4",  #508 (line in Coconut source)
    "Auth",  #509 (line in Coconut source)
    "BasicAuth",  #510 (line in Coconut source)
    "FormParam",  #511 (line in Coconut source)
    "JSONError",  #512 (line in Coconut source)
    "OAuth1",  #513 (line in Coconut source)
    "OAuth2Bearer",  #514 (line in Coconut source)
    "OAuth2Token",  #515 (line in Coconut source)
    "Options",  #516 (line in Coconut source)
    "Payload",  #517 (line in Coconut source)
    "Raw",  #518 (line in Coconut source)
    "Part",  #519 (line in Coconut source)
    "partBS",  #520 (line in Coconut source)
    "partFile",  #521 (line in Coconut source)
    "partFileSource",  #522 (line in Coconut source)
    "partLBS",  #523 (line in Coconut source)
    "getWith",  #524 (line in Coconut source)
    "get",  #525 (line in Coconut source)
    "postWith",  #526 (line in Coconut source)
    "post",  #527 (line in Coconut source)
    "putWith",  #528 (line in Coconut source)
    "put",  #529 (line in Coconut source)
    "patchWith",  #530 (line in Coconut source)
    "patch",  #531 (line in Coconut source)
    "headWith",  #532 (line in Coconut source)
    "head_",  #533 (line in Coconut source)
    "optionsWith",  #534 (line in Coconut source)
    "options",  #535 (line in Coconut source)
    "deleteWith",  #536 (line in Coconut source)
    "delete",  #537 (line in Coconut source)
    "customMethodWith",  #538 (line in Coconut source)
    "customMethod",  #539 (line in Coconut source)
    "customPayloadMethodWith",  #540 (line in Coconut source)
    "customPayloadMethod",  #541 (line in Coconut source)
    "customHistoriedMethodWith",  #542 (line in Coconut source)
    "customHistoriedMethod",  #543 (line in Coconut source)
    "customHistoriedPayloadMethodWith",  #544 (line in Coconut source)
    "customHistoriedPayloadMethod",  #545 (line in Coconut source)
    "foldGetWith",  #546 (line in Coconut source)
    "foldGet",  #547 (line in Coconut source)
    "withManager",  #548 (line in Coconut source)
    "asJSON",  #549 (line in Coconut source)
    "asValue",  #550 (line in Coconut source)
    "basicAuth",  #551 (line in Coconut source)
    "oauth1Auth",  #552 (line in Coconut source)
    "oauth2Bearer",  #553 (line in Coconut source)
    "oauth2Token",  #554 (line in Coconut source)
    "awsAuth",  #555 (line in Coconut source)
    "awsSessionTokenAuth",  #556 (line in Coconut source)
    "awsFullAuth",  #557 (line in Coconut source)
    "httpProxy",  #558 (line in Coconut source)
    "partText",  #559 (line in Coconut source)
    "partString"]  #560 (line in Coconut source)
