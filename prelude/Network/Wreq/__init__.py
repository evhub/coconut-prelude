#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x43aed46f

# Compiled with Coconut version 3.4.0-post_dev142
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
from prelude.Network.HTTP.Client.MultipartFormData import Part  #42 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partBS  #42 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partFile  #42 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partFileSource  #42 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partLBS  #42 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #49 (line in Coconut source)
from prelude.Network.Wreq.Internal import defaultManagerSettings  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import defaults  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import foldRequest  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareDelete  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareGet  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareHead  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareMethod  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareOptions  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import preparePatch  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import preparePayloadMethod  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import preparePost  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import preparePut  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import runIgnore  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import runRead  #50 (line in Coconut source)
from prelude.Network.Wreq.Internal import runReadHistory  #50 (line in Coconut source)
from prelude.Network.Wreq.Lens import Cookie  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import Link  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import Status  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import atto  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import atto_  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import auth  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import checkResponse  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookie  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookieDomain  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookieExpiryTime  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookieName  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookiePath  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookieValue  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import cookies  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import header  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import headers  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import hrFinalRequest  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import hrFinalResponse  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import hrRedirects  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import linkParams  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import linkURL  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import manager  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import param  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import params  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import partContentType  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import partFileName  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import partGetBody  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import partName  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import proxy  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import redirects  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseBody  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseCookie  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseCookieJar  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseHeader  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseHeaders  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseLink  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import responseStatus  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import statusCode  #67 (line in Coconut source)
from prelude.Network.Wreq.Lens import statusMessage  #67 (line in Coconut source)
from prelude.Network.Wreq.Types import AWSAuth  #108 (line in Coconut source)
from prelude.Network.Wreq.Types import AWSAuthVersion  #108 (line in Coconut source)
from prelude.Network.Wreq.Types import AWSFullAuth  #108 (line in Coconut source)
from prelude.Network.Wreq.Types import AWSv4  #108 (line in Coconut source)
from prelude.Network.Wreq.Types import Auth  #108 (line in Coconut source)
from prelude.Network.Wreq.Types import BasicAuth  #108 (line in Coconut source)
from prelude.Network.Wreq.Types import FormParam  #108 (line in Coconut source)
from prelude.Network.Wreq.Types import JSONError  #108 (line in Coconut source)
from prelude.Network.Wreq.Types import OAuth1  #108 (line in Coconut source)
from prelude.Network.Wreq.Types import OAuth2Bearer  #108 (line in Coconut source)
from prelude.Network.Wreq.Types import OAuth2Token  #108 (line in Coconut source)
from prelude.Network.Wreq.Types import Options  #108 (line in Coconut source)
from prelude.Network.Wreq.Types import Payload  #108 (line in Coconut source)
from prelude.Network.Wreq.Types import Raw  #108 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def getWith(opts: Options, url: str) -> IO[Response[bytes]]:  #126 (line in Coconut source)
    """
    getWith :: Options -> String -> IO (Response ByteString)
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareGet(opts, url), runRead)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getWith)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def get(url: str) -> IO[Response[bytes]]:  #133 (line in Coconut source)
    """
    get :: String -> IO (Response ByteString)
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(getWith)(defaults, url)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def postWith(opts: Options, url: str, payload: T.Any) -> IO[Response[bytes]]:  #140 (line in Coconut source)
    """
    postWith :: Postable a => Options -> String -> a -> IO (Response ByteString)
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePost(opts, url, payload), runRead)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postWith)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def post(url: str, payload: T.Any) -> IO[Response[bytes]]:  #147 (line in Coconut source)
    """
    post :: Postable a => String -> a -> IO (Response ByteString)
    -- the payload is a form, Parts, bytes, or JSON (see putPayload)
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(postWith)(defaults, url, payload)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(post)  #147 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def putWith(opts: Options, url: str, payload: T.Any) -> IO[Response[bytes]]:  #155 (line in Coconut source)
    """
    putWith :: Putable a => Options -> String -> a -> IO (Response ByteString)
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePut(opts, url, payload), runRead)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWith)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def put(url: str, payload: T.Any) -> IO[Response[bytes]]:  #162 (line in Coconut source)
    """
    put :: Putable a => String -> a -> IO (Response ByteString)
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(putWith)(defaults, url, payload)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def patchWith(opts: Options, url: str, payload: T.Any) -> IO[Response[bytes]]:  #169 (line in Coconut source)
    """
    patchWith :: Patchable a => Options -> String -> a -> IO (Response ByteString)
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePatch(opts, url, payload), runRead)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patchWith)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def patch(url: str, payload: T.Any) -> IO[Response[bytes]]:  #176 (line in Coconut source)
    """
    patch :: Patchable a => String -> a -> IO (Response ByteString)
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(patchWith)(defaults, url, payload)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patch)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def headWith(opts: Options, url: str) -> IO[Response[Unit]]:  #183 (line in Coconut source)
    """
    headWith :: Options -> String -> IO (Response ())
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareHead(opts, url), runIgnore)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headWith)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def head_(url: str) -> IO[Response[Unit]]:  #190 (line in Coconut source)
    """
    head_ :: String -> IO (Response ())
    -- without following redirects
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(headWith)(defaults._replace(redirects=0), url)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head_)  #190 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def optionsWith(opts: Options, url: str) -> IO[Response[Unit]]:  #198 (line in Coconut source)
    """
    optionsWith :: Options -> String -> IO (Response ())
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareOptions(opts, url), runIgnore)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionsWith)  #198 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def options(url: str) -> IO[Response[Unit]]:  #205 (line in Coconut source)
    """
    options :: String -> IO (Response ())
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(optionsWith)(defaults, url)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(options)  #205 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def deleteWith(opts: Options, url: str) -> IO[Response[bytes]]:  #212 (line in Coconut source)
    """
    deleteWith :: Options -> String -> IO (Response ByteString)
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareDelete(opts, url), runRead)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteWith)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def delete(url: str) -> IO[Response[bytes]]:  #219 (line in Coconut source)
    """
    delete :: String -> IO (Response ByteString)
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(deleteWith)(defaults, url)  #223 (line in Coconut source)


# Other methods:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #219 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def customMethodWith(name: str, opts: Options, url: str) -> IO[Response[bytes]]:  #229 (line in Coconut source)
    """
    customMethodWith :: String -> Options -> String -> IO (Response ByteString)
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareMethod(name.encode(), opts, url), runRead)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customMethodWith)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def customMethod(name: str, url: str) -> IO[Response[bytes]]:  #236 (line in Coconut source)
    """
    customMethod :: String -> String -> IO (Response ByteString)
    -- such as customMethod("TRACE", url)
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(customMethodWith)(name, defaults, url)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customMethod)  #236 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def customPayloadMethodWith(  #244 (line in Coconut source)
    name: str,  #245 (line in Coconut source)
    opts: Options,  #246 (line in Coconut source)
    url: str,  #247 (line in Coconut source)
    payload: T.Any  #248 (line in Coconut source)
    ) -> IO[Response[bytes]]:  #249 (line in Coconut source)
    """
    customPayloadMethodWith :: Postable a => String -> Options -> String -> a -> IO (Response ByteString)
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePayloadMethod(name.encode(), opts, url, payload), runRead)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customPayloadMethodWith)  #244 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def customPayloadMethod(name: str, url: str, payload: T.Any) -> IO[Response[bytes]]:  #256 (line in Coconut source)
    """
    customPayloadMethod :: Postable a => String -> String -> a -> IO (Response ByteString)
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(customPayloadMethodWith)(name, defaults, url, payload)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customPayloadMethod)  #256 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def customHistoriedMethodWith(  #263 (line in Coconut source)
    name: str,  #264 (line in Coconut source)
    opts: Options,  #265 (line in Coconut source)
    url: str  #266 (line in Coconut source)
    ) -> IO[HistoriedResponse[bytes]]:  #267 (line in Coconut source)
    """
    customHistoriedMethodWith :: String -> Options -> String -> IO (HistoriedResponse ByteString)
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareMethod(name.encode(), opts, url), runReadHistory)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customHistoriedMethodWith)  #263 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def customHistoriedMethod(name: str, url: str) -> IO[HistoriedResponse[bytes]]:  #274 (line in Coconut source)
    """
    customHistoriedMethod :: String -> String -> IO (HistoriedResponse ByteString)
    -- with the redirects that led to the response
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(customHistoriedMethodWith)(name, defaults, url)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customHistoriedMethod)  #274 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def customHistoriedPayloadMethodWith(  #282 (line in Coconut source)
    name: str,  #283 (line in Coconut source)
    opts: Options,  #284 (line in Coconut source)
    url: str,  #285 (line in Coconut source)
    payload: T.Any  #286 (line in Coconut source)
    ) -> IO[HistoriedResponse[bytes]]:  #287 (line in Coconut source)
    """
    customHistoriedPayloadMethodWith :: Postable a => String -> Options -> String -> a -> IO (HistoriedResponse ByteString)
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePayloadMethod(name.encode(), opts, url, payload), runReadHistory)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customHistoriedPayloadMethodWith)  #282 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def customHistoriedPayloadMethod(  #294 (line in Coconut source)
    name: str,  #295 (line in Coconut source)
    url: str,  #296 (line in Coconut source)
    payload: T.Any  #297 (line in Coconut source)
    ) -> IO[HistoriedResponse[bytes]]:  #298 (line in Coconut source)
    """
    customHistoriedPayloadMethod :: Postable a => String -> String -> a -> IO (HistoriedResponse ByteString)
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(customHistoriedPayloadMethodWith)(name, defaults, url, payload)  #302 (line in Coconut source)


# Piece by piece:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customHistoriedPayloadMethod)  #294 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #316 (line in Coconut source)
def foldGetWith(  #308 (line in Coconut source)
    opts: Options,  #309 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_0, bytes], IO[_coconut_typevar_A_0]],  #310 (line in Coconut source)
    init: _coconut_typevar_A_0,  #311 (line in Coconut source)
    url: str  #312 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #313 (line in Coconut source)
    """
    foldGetWith :: Options -> (a -> ByteString -> IO a) -> a -> String -> IO a
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareGet(opts, url), _coconut_partial(foldRequest, func, init))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldGetWith)  #308 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #320 (line in Coconut source)

@_coconut_tco  #325 (line in Coconut source)
def foldGet(func: _coconut.typing.Callable[[_coconut_typevar_A_1, bytes], IO[_coconut_typevar_A_1]], init: _coconut_typevar_A_1, url: str) -> IO[_coconut_typevar_A_1]:  #320 (line in Coconut source)
    """
    foldGet :: (a -> ByteString -> IO a) -> a -> String -> IO a
    -- a fold over a response's body as it arrives, so that all of it is never
    --  in memory
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(foldGetWith)(defaults, func, init, url)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldGet)  #320 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #329 (line in Coconut source)

@_coconut_tco  #333 (line in Coconut source)
def withManager(use: _coconut.typing.Callable[[Options], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #329 (line in Coconut source)
    """
    withManager :: (Options -> IO a) -> IO a
    -- options that share connections
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(_withManager)(  #334 (line in Coconut source)
        defaultManagerSettings, lambda shared: use(defaults._replace(manager=Right(shared))))  #335 (line in Coconut source)


# JSON:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withManager)  #329 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def _is_json(content_type: bytes) -> bool:  #342 (line in Coconut source)
    _coconut_where_kind_0 = content_type.split(b";")[0].strip().lower()  #347 (line in Coconut source)


    if TYPE_CHECKING:  #342 (line in Coconut source)
        return (_coconut_where_kind_0 == b"application/json"  #343 (line in Coconut source)
            or _coconut_where_kind_0.startswith(b"application/")  #344 (line in Coconut source)
            and _coconut_where_kind_0.endswith(b"+json"))  #345 (line in Coconut source)
    else:  #343 (line in Coconut source)
        _coconut_tail_operand_0 = _coconut_where_kind_0 == b"application/json"  #343 (line in Coconut source)
        if _coconut_tail_operand_0:  #344 (line in Coconut source)
            return _coconut_tail_operand_0  #344 (line in Coconut source)
        _coconut_tail_operand_0 = _coconut_where_kind_0.startswith(b"application/")  #344 (line in Coconut source)
        if not _coconut_tail_operand_0:  #345 (line in Coconut source)
            return _coconut_tail_operand_0  #345 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_kind_0.endswith)(b"+json")  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_json)  #342 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def asJSON(tp: T.Any, res: Response[bytes]) -> T.Any:  #350 (line in Coconut source)
    """
    asJSON :: (MonadThrow m, FromJSON a) => Response ByteString -> m (Response a)
    -- the response with its body decoded as a type (which is given first), or
    --  a JSONError if it isn't one, or if the response isn't JSON at all
    """  #355 (line in Coconut source)
    _coconut_where_content_type_0 = dict(res.responseHeaders[::-1]).get(hContentType, b"unknown")  #363 (line in Coconut source)


    _coconut_case_match_to_0 = _is_json(_coconut_where_content_type_0), eitherDecode(tp, res.responseBody)  #356 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #357 (line in Coconut source)
    if not TYPE_CHECKING:  #357 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #357 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #357 (line in Coconut source)
        if TYPE_CHECKING:  #357 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #357 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #357 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is False):  #357 (line in Coconut source)
            _coconut_case_match_check_0 = True  #357 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #357 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #357 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #357 (line in Coconut source)
        return _coconut_tail_call_of(throwM)(  #357 (line in Coconut source)
            JSONError(f"content type of response is {show(_coconut_where_content_type_0)}"))  #358 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #360 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #360 (line in Coconut source)
                assert _coconut_case_match_to_0[0] is not False  #360 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #360 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #360 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #360 (line in Coconut source)
                err = _coconut.unmatched  #360 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #360 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_case_match_to_0[1]  #360 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #360 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #360 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_1[0]  #360 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #360 (line in Coconut source)
            if _coconut_case_match_check_0:  #360 (line in Coconut source)
                err = _coconut_match_set_name_err  #360 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #360 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Left(err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #360 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #360 (line in Coconut source)
            return _coconut_tail_call_of(throwM)(JSONError(err))  #360 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #361 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #361 (line in Coconut source)
                assert _coconut_case_match_to_0[0] is not False  #361 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[1], _coconut.unhandled_data_type(Left, 1)[0] or Left)  #361 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #361 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #361 (line in Coconut source)
                _coconut_match_set_name_value = _coconut.unmatched  #361 (line in Coconut source)
                value = _coconut.unmatched  #361 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #361 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0[1]  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #361 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #361 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_3[0]  #361 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #361 (line in Coconut source)
            if _coconut_case_match_check_0:  #361 (line in Coconut source)
                value = _coconut_match_set_name_value  #361 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #361 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Right(value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #361 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #361 (line in Coconut source)
            return _coconut_tail_call_of(pure)(fmap(const(value), res))  #361 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #356 (line in Coconut source)
        if TYPE_CHECKING:  #356 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #356 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #356 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #356 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut_case_match_to_0[1]  #356 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 is False:  #356 (line in Coconut source)
                    _coconut.match_already_handled()  #356 (line in Coconut source)
                else:  #356 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #356 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #356 (line in Coconut source)
                        _coconut.match_already_handled()  #356 (line in Coconut source)
                    else:  #356 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #356 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #356 (line in Coconut source)
            else:  #356 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #356 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #356 (line in Coconut source)

    raise _coconut_MatchError('match _is_json(content_type), eitherDecode(tp, res.responseBody):', _coconut_case_match_to_0)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asJSON)  #350 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def asValue(res: Response[bytes]) -> T.Any:  #366 (line in Coconut source)
    """
    asValue :: MonadThrow m => Response ByteString -> m (Response Value)
    """  #369 (line in Coconut source)
    return _coconut_tail_call_of(asJSON)(Value, res)  #370 (line in Coconut source)


# Authentication (for the auth lens):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asValue)  #366 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def basicAuth(user: bytes, password: bytes) -> Auth:  #376 (line in Coconut source)
    """
    basicAuth :: ByteString -> ByteString -> Auth
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(BasicAuth)(user, password)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(basicAuth)  #376 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def oauth1Auth(  #383 (line in Coconut source)
    consumer_token: bytes,  #384 (line in Coconut source)
    consumer_secret: bytes,  #385 (line in Coconut source)
    token: bytes,  #386 (line in Coconut source)
    secret: bytes  #387 (line in Coconut source)
    ) -> Auth:  #388 (line in Coconut source)
    """
    oauth1Auth :: ByteString -> ByteString -> ByteString -> ByteString -> Auth
    -- the application's token and secret, and then the user's (see
    --  Web.Authenticate.OAuth for how to get those)
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(OAuth1)(consumer_token, consumer_secret, token, secret)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oauth1Auth)  #383 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def oauth2Bearer(token: bytes) -> Auth:  #397 (line in Coconut source)
    """
    oauth2Bearer :: ByteString -> Auth
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(OAuth2Bearer)(token)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oauth2Bearer)  #397 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def oauth2Token(token: bytes) -> Auth:  #404 (line in Coconut source)
    """
    oauth2Token :: ByteString -> Auth
    -- the kind that GitHub uses
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(OAuth2Token)(token)  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oauth2Token)  #404 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def awsAuth(version: AWSAuthVersion, key: bytes, secret: bytes) -> Auth:  #412 (line in Coconut source)
    """
    awsAuth :: AWSAuthVersion -> ByteString -> ByteString -> Auth
    -- signs requests to Amazon's services, with an access key and its secret;
    --  the version is AWSv4()
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(AWSAuth)(version, key, secret, nothing)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(awsAuth)  #412 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def awsSessionTokenAuth(  #421 (line in Coconut source)
    version: AWSAuthVersion,  #422 (line in Coconut source)
    key: bytes,  #423 (line in Coconut source)
    secret: bytes,  #424 (line in Coconut source)
    session_token: bytes  #425 (line in Coconut source)
    ) -> Auth:  #426 (line in Coconut source)
    """
    awsSessionTokenAuth :: AWSAuthVersion -> ByteString -> ByteString -> ByteString -> Auth
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(AWSAuth)(version, key, secret, Just(session_token))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(awsSessionTokenAuth)  #421 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def awsFullAuth(  #433 (line in Coconut source)
    version: AWSAuthVersion,  #434 (line in Coconut source)
    key: bytes,  #435 (line in Coconut source)
    secret: bytes,  #436 (line in Coconut source)
    session_token: Maybe[bytes],  #437 (line in Coconut source)
    service_and_region: Maybe[(_coconut.typing.Tuple[bytes, bytes])]  #438 (line in Coconut source)
    ) -> Auth:  #439 (line in Coconut source)
    """
    awsFullAuth :: AWSAuthVersion -> ByteString -> ByteString -> Maybe ByteString -> Maybe (ByteString, ByteString) -> Auth
    -- for hosts whose names don't say which service and region they're for
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(AWSFullAuth)(version, key, secret, session_token, service_and_region)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(awsFullAuth)  #433 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def httpProxy(host: bytes, port: int) -> Proxy:  #447 (line in Coconut source)
    """
    httpProxy :: ByteString -> Int -> Proxy
    """  #450 (line in Coconut source)
    return _coconut_tail_call_of(Proxy)(host, port)  #451 (line in Coconut source)


# Parts of a form:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpProxy)  #447 (line in Coconut source)


@_coconut_tco  #457 (line in Coconut source)
def partText(name: str, value: str) -> Part:  #457 (line in Coconut source)
    """
    partText :: Text -> Text -> Part
    """  #460 (line in Coconut source)
    return _coconut_tail_call_of(partBS)(name, value.encode())  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partText)  #457 (line in Coconut source)


partString = partText  #464 (line in Coconut source)


__all__ = [  #467 (line in Coconut source)
    "defaults",  #468 (line in Coconut source)
    "Proxy",  #469 (line in Coconut source)
    "Response",  #470 (line in Coconut source)
    "HistoriedResponse",  #471 (line in Coconut source)
    "Cookie",  #472 (line in Coconut source)
    "Link",  #473 (line in Coconut source)
    "Status",  #474 (line in Coconut source)
    "atto",  #475 (line in Coconut source)
    "atto_",  #476 (line in Coconut source)
    "auth",  #477 (line in Coconut source)
    "checkResponse",  #478 (line in Coconut source)
    "cookie",  #479 (line in Coconut source)
    "cookieDomain",  #480 (line in Coconut source)
    "cookieExpiryTime",  #481 (line in Coconut source)
    "cookieName",  #482 (line in Coconut source)
    "cookiePath",  #483 (line in Coconut source)
    "cookieValue",  #484 (line in Coconut source)
    "cookies",  #485 (line in Coconut source)
    "header",  #486 (line in Coconut source)
    "headers",  #487 (line in Coconut source)
    "hrFinalRequest",  #488 (line in Coconut source)
    "hrFinalResponse",  #489 (line in Coconut source)
    "hrRedirects",  #490 (line in Coconut source)
    "linkParams",  #491 (line in Coconut source)
    "linkURL",  #492 (line in Coconut source)
    "manager",  #493 (line in Coconut source)
    "param",  #494 (line in Coconut source)
    "params",  #495 (line in Coconut source)
    "partContentType",  #496 (line in Coconut source)
    "partFileName",  #497 (line in Coconut source)
    "partGetBody",  #498 (line in Coconut source)
    "partName",  #499 (line in Coconut source)
    "proxy",  #500 (line in Coconut source)
    "redirects",  #501 (line in Coconut source)
    "responseBody",  #502 (line in Coconut source)
    "responseCookie",  #503 (line in Coconut source)
    "responseCookieJar",  #504 (line in Coconut source)
    "responseHeader",  #505 (line in Coconut source)
    "responseHeaders",  #506 (line in Coconut source)
    "responseLink",  #507 (line in Coconut source)
    "responseStatus",  #508 (line in Coconut source)
    "statusCode",  #509 (line in Coconut source)
    "statusMessage",  #510 (line in Coconut source)
    "AWSAuth",  #511 (line in Coconut source)
    "AWSAuthVersion",  #512 (line in Coconut source)
    "AWSFullAuth",  #513 (line in Coconut source)
    "AWSv4",  #514 (line in Coconut source)
    "Auth",  #515 (line in Coconut source)
    "BasicAuth",  #516 (line in Coconut source)
    "FormParam",  #517 (line in Coconut source)
    "JSONError",  #518 (line in Coconut source)
    "OAuth1",  #519 (line in Coconut source)
    "OAuth2Bearer",  #520 (line in Coconut source)
    "OAuth2Token",  #521 (line in Coconut source)
    "Options",  #522 (line in Coconut source)
    "Payload",  #523 (line in Coconut source)
    "Raw",  #524 (line in Coconut source)
    "Part",  #525 (line in Coconut source)
    "partBS",  #526 (line in Coconut source)
    "partFile",  #527 (line in Coconut source)
    "partFileSource",  #528 (line in Coconut source)
    "partLBS",  #529 (line in Coconut source)
    "getWith",  #530 (line in Coconut source)
    "get",  #531 (line in Coconut source)
    "postWith",  #532 (line in Coconut source)
    "post",  #533 (line in Coconut source)
    "putWith",  #534 (line in Coconut source)
    "put",  #535 (line in Coconut source)
    "patchWith",  #536 (line in Coconut source)
    "patch",  #537 (line in Coconut source)
    "headWith",  #538 (line in Coconut source)
    "head_",  #539 (line in Coconut source)
    "optionsWith",  #540 (line in Coconut source)
    "options",  #541 (line in Coconut source)
    "deleteWith",  #542 (line in Coconut source)
    "delete",  #543 (line in Coconut source)
    "customMethodWith",  #544 (line in Coconut source)
    "customMethod",  #545 (line in Coconut source)
    "customPayloadMethodWith",  #546 (line in Coconut source)
    "customPayloadMethod",  #547 (line in Coconut source)
    "customHistoriedMethodWith",  #548 (line in Coconut source)
    "customHistoriedMethod",  #549 (line in Coconut source)
    "customHistoriedPayloadMethodWith",  #550 (line in Coconut source)
    "customHistoriedPayloadMethod",  #551 (line in Coconut source)
    "foldGetWith",  #552 (line in Coconut source)
    "foldGet",  #553 (line in Coconut source)
    "withManager",  #554 (line in Coconut source)
    "asJSON",  #555 (line in Coconut source)
    "asValue",  #556 (line in Coconut source)
    "basicAuth",  #557 (line in Coconut source)
    "oauth1Auth",  #558 (line in Coconut source)
    "oauth2Bearer",  #559 (line in Coconut source)
    "oauth2Token",  #560 (line in Coconut source)
    "awsAuth",  #561 (line in Coconut source)
    "awsSessionTokenAuth",  #562 (line in Coconut source)
    "awsFullAuth",  #563 (line in Coconut source)
    "httpProxy",  #564 (line in Coconut source)
    "partText",  #565 (line in Coconut source)
    "partString"]  #566 (line in Coconut source)
