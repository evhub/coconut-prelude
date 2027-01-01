#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3de913a9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Yesod/Core/Internal/Request.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Internal.Request: taking a request apart.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import secrets as _secrets  #5 (line in Coconut source)
import string as _string  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Monad import when  #11 (line in Coconut source)
from prelude.Data.IORef import newIORef  #12 (line in Coconut source)
from prelude.Data.IORef import readIORef  #12 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #12 (line in Coconut source)
from prelude.Data.List import lookup  #13 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #14 (line in Coconut source)
from prelude.Network.HTTP.Types import Status  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import hAccept  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import hAcceptLanguage  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import hContentType  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import hCookie  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import queryToQueryText  #22 (line in Coconut source)
from prelude.Network.Wai.Internal import Request  #23 (line in Coconut source)
from prelude.Network.Wai.Internal import Response  #23 (line in Coconut source)
from prelude.Network.Wai.Internal import getRequestBodyChunk  #23 (line in Coconut source)
from prelude.Network.Wai.Internal import responseLBS  #23 (line in Coconut source)
from prelude.Network.Wai.Internal import setRequestBodyChunks  #23 (line in Coconut source)
from prelude.Network.Wai.Parse import parseHttpAccept  #30 (line in Coconut source)
from prelude.Web.Cookie import parseCookiesText  #31 (line in Coconut source)
from prelude.Yesod.Core.Handler import langKey  #32 (line in Coconut source)
from prelude.Yesod.Core.Handler import tokenKey  #32 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentType  #33 (line in Coconut source)
from prelude.Yesod.Core.Types import HCWai  #33 (line in Coconut source)
from prelude.Yesod.Core.Types import SessionMap  #33 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodRequest  #33 (line in Coconut source)
from prelude.Yesod.Core.Types import throwContents  #33 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def randomString(n: int) -> IO[str]:  #42 (line in Coconut source)
    """
    randomString :: Monad m => Int -> m Int -> m Text
    -- of letters and digits, which nobody can guess
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: "".join([_secrets.choice(_LETTERS) for _ in range(n)]))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomString)  #42 (line in Coconut source)


_LETTERS = _string.ascii_letters + _string.digits  #50 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def tooLargeResponse(most: int, size: int) -> Response:  #53 (line in Coconut source)
    """
    tooLargeResponse :: Word64 -> Word64 -> Response
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(  #57 (line in Coconut source)
        Status(413, b"Too Large"),  #58 (line in Coconut source)
        [(hContentType, b"text/plain"),], (  #59 (line in Coconut source)
            "Request body too large to be processed. The maximum size is "  #61 (line in Coconut source)
            + f"{most} bytes; your request body was {size} bytes. If you're the"  #62 (line in Coconut source)
            + " developer of this site, you can configure the maximum length with"  #63 (line in Coconut source)
            + " `__maximumContentLength__` or `__maximumContentLengthIO__`."  #64 (line in Coconut source)
        ).encode())  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tooLargeResponse)  #53 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def limitRequestBody(most: int, req: Request) -> IO[Request]:  #69 (line in Coconut source)
    """
    limitRequestBody :: Word64 -> Request -> IO Request
    -- one whose body can only be read up to some size
    """  #73 (line in Coconut source)
    @do  #75 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "bytes": lambda: not TYPE_CHECKING and bytes})  #76 (line in Coconut source)
    async def _coconut_where_chunk_of_0(left) -> IO[bytes]:  #76 (line in Coconut source)
        chunk = await getRequestBodyChunk(req)  #77 (line in Coconut source)
        remaining = await readIORef(left)  #78 (line in Coconut source)
        await when(  #79 (line in Coconut source)
            remaining < len(chunk),  #80 (line in Coconut source)
            throwContents(HCWai(tooLargeResponse(most, len(chunk)))))  #81 (line in Coconut source)
        await writeIORef(left, remaining - len(chunk))  #83 (line in Coconut source)
        return IO.__pure__(chunk)  #84 (line in Coconut source)



    return _coconut_tail_call_of(newIORef(most).__fmap__)(lambda left: setRequestBodyChunks(_coconut_where_chunk_of_0(left), req))  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitRequestBody)  #69 (line in Coconut source)


def textQueryString(req: Request) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #87 (line in Coconut source)
    """
    textQueryString :: Request -> [(Text, Text)]
    """  #90 (line in Coconut source)
    return [  #91 (line in Coconut source)
        (name, fromMaybe("", value))  #92 (line in Coconut source)
        for name, value in queryToQueryText(req.queryString)]  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textQueryString)  #87 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def httpAccept(req: Request) -> _coconut.typing.Sequence[ContentType]:  #97 (line in Coconut source)
    """
    httpAccept :: Request -> [ContentType]
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(parseHttpAccept)(fromMaybe(b"", lookup(hAccept, req.requestHeaders)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpAccept)  #97 (line in Coconut source)


def addTwoLetters(langs: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #104 (line in Coconut source)
    """
    addTwoLetters :: ([Text] -> [Text], Set Text) -> [Text] -> [Text]
    -- languages, and after them those that they're a kind of: "en-US" adds "en"
    """  #108 (line in Coconut source)
    _coconut_where_shorter_0 = [lang[:2] for lang in langs if len(lang) > 2]  #110 (line in Coconut source)


    return [*langs, *(short for short in _coconut_where_shorter_0 if short not in langs)]  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addTwoLetters)  #104 (line in Coconut source)


@do  #113 (line in Coconut source)
@_coconut_lazy_annotated  #114 (line in Coconut source)
async def parseWaiRequest(  #114 (line in Coconut source)
    req: Request,  #115 (line in Coconut source)
    session: SessionMap,  #116 (line in Coconut source)
    use_token: bool,  #117 (line in Coconut source)
    most: Maybe[int]  #118 (line in Coconut source)
    ) -> IO[YesodRequest]:  #119 (line in Coconut source)
    """
    parseWaiRequest ::
        Request -> SessionMap -> Bool -> Maybe Word64 -> Either (IO YesodRequest) (IO Int -> IO YesodRequest)
    -- given the session, whether there's one that can be saved, and the most
    --  that the body can have
    """  #125 (line in Coconut source)
    gets = textQueryString(req)  #126 (line in Coconut source)
    cookies = maybe([], parseCookiesText, lookup(hCookie, req.requestHeaders))  #127 (line in Coconut source)
    accepted = maybe([], parseHttpAccept, lookup(hAcceptLanguage, req.requestHeaders))  #128 (line in Coconut source)
    chosen = [  #129 (line in Coconut source)
        lookup(langKey, gets),  #130 (line in Coconut source)
        lookup(langKey, cookies),  #131 (line in Coconut source)
        lookup(langKey, [(k, v.decode("utf-8", "replace")) for k, v in session.items()])]  #132 (line in Coconut source)
    limited = await maybe(IO.__pure__(req), _coconut_complex_partial(limitRequestBody, {1: req}, 2, ()), most)  #134 (line in Coconut source)
    token = await (  #135 (line in Coconut source)
        IO.__pure__(nothing)  #136 (line in Coconut source)
        if not use_token  #137 (line in Coconut source)
        else IO.__pure__(Just(session[tokenKey].decode("utf-8", "replace")))  #138 (line in Coconut source)
        if tokenKey in session  #139 (line in Coconut source)
        else randomString(40).__fmap__(Just))  #140 (line in Coconut source)
    def _coconut_match_comp_0(_coconut_match_comp_item_0):  #149 (line in Coconut source)
        _coconut_match_check_0 = False  #149 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            _coconut_match_set_name_lang = _coconut.unmatched  #149 (line in Coconut source)
            lang = _coconut.unmatched  #149 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_comp_item_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #149 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_comp_item_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #149 (line in Coconut source)
                _coconut_match_set_name_lang = _coconut_match_temp_0[0]  #149 (line in Coconut source)
                _coconut_match_check_0 = True  #149 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #149 (line in Coconut source)
                _coconut_match_check_0 = None  #149 (line in Coconut source)
                _coconut_match_left_out_0 = (_coconut_match_comp_item_0, Just, 'Just', 1, ())  #149 (line in Coconut source)
        if _coconut_match_check_0:  #149 (line in Coconut source)
            lang = _coconut_match_set_name_lang  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #149 (line in Coconut source)
            raise _coconut_MatchError('*(lang for Just(lang) in filter((.!=nothing), chosen)),', _coconut_match_comp_item_0, (), not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #149 (line in Coconut source)

        return (lang,)  #149 (line in Coconut source)


    return IO.__pure__(  #142 (line in Coconut source)
        YesodRequest(reqGetParams=gets, reqCookies=cookies, reqWaiRequest=limited,  #143 (line in Coconut source)
            reqLangs=addTwoLetters([  #147 (line in Coconut source)
                    *(lang for _coconut_match_comp_item_0 in filter((_coconut_complex_partial(_coconut.operator.ne, {1: nothing}, 2, ())), chosen) for (lang,) in (_coconut_match_comp_0(_coconut_match_comp_item_0),)),  #149 (line in Coconut source)
                    *(lang.decode("latin-1") for lang in accepted)]), reqToken=token, reqSession=(  #150 (line in Coconut source)
                frozendict({k: v for k, v in session.items() if k != tokenKey})  #155 (line in Coconut source)
                if use_token  #156 (line in Coconut source)
                else session),  #157 (line in Coconut source)
            reqAccept=httpAccept(req)))  #159 (line in Coconut source)



__all__ = [  #164 (line in Coconut source)
    "addTwoLetters",  #165 (line in Coconut source)
    "httpAccept",  #166 (line in Coconut source)
    "langKey",  #167 (line in Coconut source)
    "limitRequestBody",  #168 (line in Coconut source)
    "parseWaiRequest",  #169 (line in Coconut source)
    "randomString",  #170 (line in Coconut source)
    "textQueryString",  #171 (line in Coconut source)
    "tokenKey",  #172 (line in Coconut source)
    "tooLargeResponse"]  #173 (line in Coconut source)
