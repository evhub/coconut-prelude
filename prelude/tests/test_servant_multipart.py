#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdf762c30

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_servant_multipart.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Servant.Multipart and Servant.API.WebSocket."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import os  #3 (line in Coconut source)
import time  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import IO  #9 (line in Coconut source)
from prelude import Left  #9 (line in Coconut source)
from prelude import Right  #9 (line in Coconut source)
from prelude import Unit  #9 (line in Coconut source)
from prelude import pure  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.Control.Monad import forever  #12 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #13 (line in Coconut source)
from prelude.Data.Conduit import awaitForever  #13 (line in Coconut source)
from prelude.Data.Conduit import yield_  #13 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  #14 (line in Coconut source)
from prelude.Network.HTTP.Client import defaultManagerSettings  #15 (line in Coconut source)
from prelude.Network.HTTP.Client import newManager  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #16 (line in Coconut source)
from prelude.Network.Wai import Application  #17 (line in Coconut source)
from prelude.Network.Wai import defaultRequest  #17 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #18 (line in Coconut source)
from prelude.Network.Wai.Parse import defaultParseRequestBodyOptions  #19 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestFileSize  #19 (line in Coconut source)
from prelude.Network.Wai.Test import SRequest  #23 (line in Coconut source)
from prelude.Network.Wai.Test import runSession  #23 (line in Coconut source)
from prelude.Network.Wai.Test import setPath  #23 (line in Coconut source)
from prelude.Network.Wai.Test import srequest  #23 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #24 (line in Coconut source)
from prelude.Network.WebSockets import ConnectionException  #24 (line in Coconut source)
from prelude.Network.WebSockets import PendingConnection  #24 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #24 (line in Coconut source)
from prelude.Network.WebSockets import rejectRequest  #24 (line in Coconut source)
from prelude.Network.WebSockets import runClient  #24 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #24 (line in Coconut source)
from prelude.Servant import JSON  #33 (line in Coconut source)
from prelude.Servant import Get  #33 (line in Coconut source)
from prelude.Servant import Handler  #33 (line in Coconut source)
from prelude.Servant import PlainText  #33 (line in Coconut source)
from prelude.Servant import Post  #33 (line in Coconut source)
from prelude.Servant import ReqBody  #33 (line in Coconut source)
from prelude.Servant import defaultErrorFormatters  #33 (line in Coconut source)
from prelude.Servant import serve  #33 (line in Coconut source)
from prelude.Servant import serveWithContext  #33 (line in Coconut source)
from prelude.Servant.API.Modifiers import Lenient  #37 (line in Coconut source)
from prelude.Servant.API.WebSocket import WebSocket  #38 (line in Coconut source)
from prelude.Servant.API.WebSocket import WebSocketConduit  #38 (line in Coconut source)
from prelude.Servant.API.WebSocket import WebSocketPending  #38 (line in Coconut source)
from prelude.Servant.API.WebSocket import WebSocketSource  #38 (line in Coconut source)
from prelude.Servant.Client import BaseUrl  #41 (line in Coconut source)
from prelude.Servant.Client import Http  #41 (line in Coconut source)
from prelude.Servant.Client import client  #41 (line in Coconut source)
from prelude.Servant.Client import mkClientEnv  #41 (line in Coconut source)
from prelude.Servant.Client import runClientM  #41 (line in Coconut source)
from prelude.Servant.Docs import docs  #42 (line in Coconut source)
from prelude.Servant.Docs import markdown  #42 (line in Coconut source)
from prelude.Servant.Docs import singleSample  #42 (line in Coconut source)
from prelude.Servant.Internal import ServerError  #43 (line in Coconut source)
from prelude.Servant.Links import safeLink  #44 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Servant.Multipart")  # NOQA (all of it is tested)  #45 (line in Coconut source)
from prelude.Servant.Multipart import *  # NOQA (all of it is tested)  #45 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #45 (line in Coconut source)
from prelude.tests.helpers import raised  #46 (line in Coconut source)


class BlogPost(_coconut.NamedTuple("BlogPost", [("title", 'str'), ("body", 'FileData[bytes]')])):  #49 (line in Coconut source)
    """(Its fields are found by their names.)"""  #50 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('title', 'body')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        title: str  #49 (line in Coconut source)
        body: FileData[bytes]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, body,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'body'))  #49 (line in Coconut source)

api = (  #53 (line in Coconut source)
    "strict" / MultipartForm(Mem, BlogPost) / Post([PlainText,], str)  #54 (line in Coconut source)
    | "lenient" / MultipartForm_([Lenient,], Mem, BlogPost) / Post([PlainText,], str)  #55 (line in Coconut source)
    | "raw" / MultipartForm(Mem, MultipartData) / Post([PlainText,], str))  #56 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _strict(post: BlogPost) -> Handler[str]:  #60 (line in Coconut source)
    return _coconut_tail_call_of(pure)(post.title + "\n" + post.body.fdPayload.decode())  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strict)  #60 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _lenient(got: T.Any) -> Handler[str]:  #64 (line in Coconut source)
    return _coconut_tail_call_of(pure)(_said(got))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lenient)  #64 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    def _said(got: T.Any) -> str:  #68 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #68 (line in Coconut source)
            if _coconut.isinstance(got, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #68 (line in Coconut source)
                pass  #68 (line in Coconut source)
            elif _coconut.isinstance(got, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #68 (line in Coconut source)
                _coconut.match_unhandled(got)  #68 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(got))[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ParseError, 1)[0] or ParseError) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(LimitError, 1)[0] or LimitError):  #68 (line in Coconut source)
                    pass  #68 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(DecodeError, 1)[0] or DecodeError):  #68 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #68 (line in Coconut source)
                    _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(DecodeError)(_coconut_exhaustiveness_field_0))[0]  #68 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(InvalidUtf8, 3)[0] or InvalidUtf8):  #68 (line in Coconut source)
                        pass  #68 (line in Coconut source)
                    else:  #68 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #68 (line in Coconut source)
                else:  #68 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #68 (line in Coconut source)
            else:  #68 (line in Coconut source)
                _coconut.match_must_be_total(got)  #68 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ParseError, 'ParseError', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, LimitError, 'LimitError', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, DecodeError, 'DecodeError', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, InvalidUtf8, 'InvalidUtf8', 3)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        if _coconut.isinstance(got, Right):  #70 (line in Coconut source)
            post = _coconut.data_fields_tuple(_coconut.fields_of(Right)(got))[0]  #70 (line in Coconut source)
            return post.title  #70 (line in Coconut source)
        if _coconut.isinstance(got, Left) and _coconut.bool():  #71 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(got))[0]  #71 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, ParseError)  #71 (line in Coconut source)
            message = _coconut.data_fields_tuple(_coconut.fields_of(ParseError)(_coconut_case_item_0))[0]  #71 (line in Coconut source)
            return f"parse error: {message}"  #71 (line in Coconut source)
        if _coconut.isinstance(got, Left) and _coconut.bool():  #72 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(got))[0]  #72 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, LimitError)  #72 (line in Coconut source)
            limit = _coconut.data_fields_tuple(_coconut.fields_of(LimitError)(_coconut_case_item_1))[0]  #72 (line in Coconut source)
            return f"limit exceeded: {limit.limitMessage}"  #72 (line in Coconut source)
        if _coconut.isinstance(got, Left) and _coconut.bool():  #73 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(got))[0]  #73 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, DecodeError)  #73 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(DecodeError)(_coconut_case_item_2))[0]  #73 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, InvalidUtf8)  #73 (line in Coconut source)
            kind = _coconut.data_fields_tuple(_coconut.fields_of(InvalidUtf8)(_coconut_case_item_3))[0]  #73 (line in Coconut source)
            part = _coconut.data_fields_tuple(_coconut.fields_of(InvalidUtf8)(_coconut_case_item_3))[1]  #73 (line in Coconut source)
            iname = _coconut.data_fields_tuple(_coconut.fields_of(InvalidUtf8)(_coconut_case_item_3))[2]  #73 (line in Coconut source)
            return f"decoding error: {part} of {kind} {iname!r}"  #74 (line in Coconut source)


        raise _coconut.NotImplementedError  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    @_coconut_match_params('1 got', {"got": 'T.Any', "return": 'str'})  #68 (line in Coconut source)
    def _said(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        if not TYPE_CHECKING:  #68 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #68 (line in Coconut source)
        if not _coconut_match_check_0:  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #70 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_post = _coconut_match_temp_2[0]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #70 (line in Coconut source)
                        _coconut_match_check_0 = None  #70 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Right, 'Right', 1, ())  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                post = _coconut_match_set_name_post  #70 (line in Coconut source)

                return post.title  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if not TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) if _coconut_match_args_len == 1 else False  #71 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #71 (line in Coconut source)
                if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #71 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #71 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #71 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_0[0]  #71 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_4, ParseError if TYPE_CHECKING or _coconut_type(ParseError) is _coconut_type else _coconut_checkable(ParseError)):  #71 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, ParseError, 'ParseError', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                                if _coconut_match_temp_5 is not None:  #71 (line in Coconut source)
                                    _coconut_match_set_name_message = _coconut_match_temp_5[0]  #71 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                        _coconut_match_check_0 = True  #71 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #71 (line in Coconut source)
                                    _coconut_match_check_0 = None  #71 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_4, ParseError, 'ParseError', 1, ())  #71 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #71 (line in Coconut source)
                            _coconut_match_check_0 = None  #71 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Left, 'Left', 1, ())  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    message = _coconut_match_set_name_message  #71 (line in Coconut source)

                    return f"parse error: {message}"  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #72 (line in Coconut source)
                if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #72 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #72 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #72 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #72 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[0]  #72 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_8, LimitError if TYPE_CHECKING or _coconut_type(LimitError) is _coconut_type else _coconut_checkable(LimitError)):  #72 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, LimitError, 'LimitError', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                                if _coconut_match_temp_9 is not None:  #72 (line in Coconut source)
                                    _coconut_match_set_name_limit = _coconut_match_temp_9[0]  #72 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                        _coconut_match_check_0 = True  #72 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #72 (line in Coconut source)
                                    _coconut_match_check_0 = None  #72 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_8, LimitError, 'LimitError', 1, ())  #72 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #72 (line in Coconut source)
                            _coconut_match_check_0 = None  #72 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Left, 'Left', 1, ())  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    limit = _coconut_match_set_name_limit  #72 (line in Coconut source)

                    return f"limit exceeded: {limit.limitMessage}"  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #73 (line in Coconut source)
                if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #73 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #73 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #73 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #73 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11[0]  #73 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_12, DecodeError if TYPE_CHECKING or _coconut_type(DecodeError) is _coconut_type else _coconut_checkable(DecodeError)):  #73 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, DecodeError, 'DecodeError', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                                if _coconut_match_temp_13 is not None:  #73 (line in Coconut source)
                                    _coconut_match_temp_14 = _coconut_match_temp_13[0]  #73 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_14, InvalidUtf8 if TYPE_CHECKING or _coconut_type(InvalidUtf8) is _coconut_type else _coconut_checkable(InvalidUtf8)):  #73 (line in Coconut source)
                                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, InvalidUtf8, 'InvalidUtf8', 3)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                                        if _coconut_match_temp_15 is not None:  #73 (line in Coconut source)
                                            _coconut_match_set_name_kind = _coconut_match_temp_15[0]  #73 (line in Coconut source)
                                            _coconut_match_set_name_part = _coconut_match_temp_15[1]  #73 (line in Coconut source)
                                            _coconut_match_set_name_iname = _coconut_match_temp_15[2]  #73 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #73 (line in Coconut source)
                                                _coconut_match_check_0 = True  #73 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #73 (line in Coconut source)
                                            _coconut_match_check_0 = None  #73 (line in Coconut source)
                                            _coconut_match_left_out_0 = (_coconut_match_temp_14, InvalidUtf8, 'InvalidUtf8', 3, ())  #73 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #73 (line in Coconut source)
                                    _coconut_match_check_0 = None  #73 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_12, DecodeError, 'DecodeError', 1, ())  #73 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #73 (line in Coconut source)
                            _coconut_match_check_0 = None  #73 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_10, Left, 'Left', 1, ())  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #73 (line in Coconut source)
                    part = _coconut_match_set_name_part  #73 (line in Coconut source)
                    iname = _coconut_match_set_name_iname  #73 (line in Coconut source)

                    return f"decoding error: {part} of {kind} {iname!r}"  #74 (line in Coconut source)



        if not _coconut_match_check_0:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _said', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #68 (line in Coconut source)




@_coconut_tco  #77 (line in Coconut source)
def _raw(form: MultipartData[T.Any]) -> Handler[str]:  #77 (line in Coconut source)
    return _coconut_tail_call_of(pure)(" ".join(  #77 (line in Coconut source)
        [*map(((lambda _coconut_obj: _coconut_obj.iName) if TYPE_CHECKING else _coconut.operator.attrgetter("iName")), form.inputs), *map(((lambda _coconut_obj: _coconut_obj.fdInputName) if TYPE_CHECKING else _coconut.operator.attrgetter("fdInputName")), form.files)]))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw)  #77 (line in Coconut source)


server = (_strict, _lenient, _raw)  #82 (line in Coconut source)
limited = defaultMultipartOptions(Mem)._replace(  #83 (line in Coconut source)
    generalOptions=setMaxRequestFileSize(100, defaultParseRequestBodyOptions))  #84 (line in Coconut source)
formatters = defaultErrorFormatters._replace(bodyParserErrorFormatter=(  #86 (line in Coconut source)
    lambda _part, _req, message: ServerError(422, "Oh", b"custom: " + message.encode())))  #87 (line in Coconut source)
app = serve(api, server)  #89 (line in Coconut source)
limited_app = serveWithContext(api, [limited,], server)  #90 (line in Coconut source)
custom_app = serveWithContext(api, [limited, formatters], server)  #91 (line in Coconut source)


def _ask(  #94 (line in Coconut source)
    application: Application,  #95 (line in Coconut source)
    path: str,  #96 (line in Coconut source)
    body: bytes,  #97 (line in Coconut source)
    ctype: bytes=b"multipart/form-data; boundary=XX") -> (  #98 (line in Coconut source)
    _coconut.typing.Tuple[int, str]):  #99 (line in Coconut source)
    req = setPath(  #100 (line in Coconut source)
        defaultRequest._replace(  #101 (line in Coconut source)
            requestMethod=b"POST", requestHeaders=[(hContentType, ctype),]),  #102 (line in Coconut source)
        path)  #104 (line in Coconut source)
    res = unIO(runSession(srequest(SRequest(req, body)), application))  #106 (line in Coconut source)
    return (res.simpleStatus.statusCode, res.simpleBody.decode())  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask)  #94 (line in Coconut source)


def _field(name: bytes, value: bytes=b"value") -> _coconut.typing.Sequence[bytes]:  #110 (line in Coconut source)
    return [b"--XX", b'Content-Disposition: form-data; name="' + name + b'"', b"", value]  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #110 (line in Coconut source)


def _file(name: bytes, contents: bytes) -> _coconut.typing.Sequence[bytes]:  #115 (line in Coconut source)
    return [b"--XX",  #116 (line in Coconut source)
        b'Content-Disposition: form-data; name="' + name + b'"; filename="file.txt"',  #117 (line in Coconut source)
        b"",  #118 (line in Coconut source)
        contents]  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file)  #115 (line in Coconut source)


def _form(*parts: _coconut.typing.Sequence[bytes]) -> bytes:  #123 (line in Coconut source)
    return b"\r\n".join(  #123 (line in Coconut source)
        [line for part in parts for line in part] + [b"--XX--",])  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form)  #123 (line in Coconut source)


CORRECT = _form(_field(b"title", b"Foo post"), _file(b"body", b"Foo body\n"))  #128 (line in Coconut source)
PARTIAL = _form(_field(b"title", b"Foo post"))  #129 (line in Coconut source)
ELEVEN = _form(*([_file(b"file", b"contents"),] * 11))  #130 (line in Coconut source)
PROBLEM = "Could not decode multipart mime body: "  #131 (line in Coconut source)
NOT_A_FORM = "the content type of the request body is not application/x-www-form-urlencoded or multipart/form-data"  #132 (line in Coconut source)


@pytest.mark.parametrize("application,path,body,status,said", [  #135 (line in Coconut source)
    (app, "/strict", CORRECT, 200, "Foo post\nFoo body\n"),  #136 (line in Coconut source)
    (app, "/strict", b"", 400, PROBLEM + "Field title not found"),  #137 (line in Coconut source)
    (app, "/strict", PARTIAL, 400, PROBLEM + "File body not found"),  #138 (line in Coconut source)
    (app, "/lenient", CORRECT, 200, "Foo post"),  #139 (line in Coconut source)
    (app, "/lenient", PARTIAL, 200, "parse error: File body not found"),  #140 (line in Coconut source)
    (app, "/raw", CORRECT, 200, "title body"), (  #141 (line in Coconut source)
        # limits:
        app, "/raw", _form(_field(b"a" * 33)), 400,  #144 (line in Coconut source)
        PROBLEM + "an input name exceeds 32 bytes"),  #145 (line in Coconut source)
    (app, "/raw", ELEVEN, 400, PROBLEM + "the form has more than 10 files"),  #147 (line in Coconut source)
    (app, "/lenient", ELEVEN, 200, "limit exceeded: the form has more than 10 files"), (  #148 (line in Coconut source)
        app, "/raw", _form(_field(b"a" * 9000)), 431,  #150 (line in Coconut source)
        PROBLEM + "a part header line exceeds the length limit"), (  #151 (line in Coconut source)
        app,  #154 (line in Coconut source)
        "/raw",  #155 (line in Coconut source)
        _form([b"--XX", *([b"X-Extra: 1",] * 40), *_field(b"title")[1:]]),  #156 (line in Coconut source)
        431,  #157 (line in Coconut source)
        PROBLEM + "a part has too many header lines"),  #158 (line in Coconut source)
    (limited_app, "/raw", _form(_file(b"file", b"x" * 20)), 200, "file"), (  #160 (line in Coconut source)
        limited_app, "/raw", _form(_file(b"file", b"x" * 200)), 413,  #162 (line in Coconut source)
        PROBLEM + "the form exceeds a size limit"),  #163 (line in Coconut source)
    (custom_app, "/raw", ELEVEN, 422, "custom: the form has more than 10 files"), (  #165 (line in Coconut source)
        custom_app, "/raw", _form(_file(b"file", b"x" * 200)), 413,  #167 (line in Coconut source)
        "custom: the form exceeds a size limit"), (  #168 (line in Coconut source)
        # what isn't text:
        app, "/strict", _form(_field(b"title", b"\xff")), 400,  #172 (line in Coconut source)
        PROBLEM + 'value of input "title" is not valid UTF-8'), (  #173 (line in Coconut source)
        app, "/lenient", _form(_file(b"b\xff", b"")), 200,  #176 (line in Coconut source)
        "decoding error: name of file input b'b\\xff'")])  #177 (line in Coconut source)
@_coconut_lazy_annotated  #180 (line in Coconut source)
def test_forms(application, path, body, status, said) -> None:  #180 (line in Coconut source)
    assert _ask(application, path, body) == (status, said)  #181 (line in Coconut source)



@pytest.mark.parametrize("application,ctype,said", [  #184 (line in Coconut source)
    (app, b"application/json", PROBLEM + NOT_A_FORM),  #185 (line in Coconut source)
    (app, b"multipart/form-data", PROBLEM + NOT_A_FORM),  #186 (line in Coconut source)
    (custom_app, b"application/json", "custom: " + NOT_A_FORM)])  #187 (line in Coconut source)
@_coconut_lazy_annotated  #189 (line in Coconut source)
def test_content_types(application, ctype, said) -> None:  #189 (line in Coconut source)
    assert _ask(application, "/raw", CORRECT, ctype) == (415, said)  #190 (line in Coconut source)



def test_url_encoded() -> None:  #193 (line in Coconut source)
    assert _ask(  #194 (line in Coconut source)
        app, "/raw", b"a=1&b=2", b"application/x-www-form-urlencoded"  #195 (line in Coconut source)
        ) == (200, "a b")  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_url_encoded)  #193 (line in Coconut source)


def test_alternatives() -> None:  #199 (line in Coconut source)
    both = serve(  #200 (line in Coconut source)
        "upload" / MultipartForm(Mem, MultipartData) / Post([PlainText,], str)  #201 (line in Coconut source)
        | "upload" / ReqBody([PlainText,], str) / Post([PlainText,], str),  #202 (line in Coconut source)
        (_raw, lambda text: pure(f"plain text: {text}")))  #203 (line in Coconut source)
    assert _ask(both, "/upload", b"hello", b"text/plain;charset=utf-8") == (  #205 (line in Coconut source)
        200, "plain text: hello")  #206 (line in Coconut source)
    assert _ask(both, "/upload", CORRECT) == (200, "title body")  #208 (line in Coconut source)


# Types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_alternatives)  #199 (line in Coconut source)


class Album(_coconut.NamedTuple("Album", [("name", 'str'), ("year", 'int'), ("cover", '_coconut.typing.Optional[FileData[T.Any]]'), ("pictures", '_coconut.typing.Sequence[FileData[T.Any]]'), ("tags", '_coconut.typing.Sequence[str]'), ("note", '_coconut.typing.Optional[str]')])):  #214 (line in Coconut source)
    """A form with a bit of everything."""  #222 (line in Coconut source)

    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('name', 'year', 'cover', 'pictures', 'tags', 'note')  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        name: str  #214 (line in Coconut source)
        year: int  #214 (line in Coconut source)
        cover: _coconut.typing.Optional[FileData[T.Any]]  #214 (line in Coconut source)
        pictures: _coconut.typing.Sequence[FileData[T.Any]]  #214 (line in Coconut source)
        tags: _coconut.typing.Sequence[str]  #214 (line in Coconut source)
        note: _coconut.typing.Optional[str]  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, year, cover, pictures, tags, note,) = _coconut.data_field_getters(6)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)
    def __new__(cls,  #214 (line in Coconut source)
        name: str,  #215 (line in Coconut source)
        year: int,  #216 (line in Coconut source)
        cover: _coconut.typing.Optional[FileData[T.Any]],  #217 (line in Coconut source)
        pictures: _coconut.typing.Sequence[FileData[T.Any]],  #218 (line in Coconut source)
        tags: _coconut.typing.Sequence[str],  #219 (line in Coconut source)
        note: _coconut.typing.Optional[str]=None):  #220 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, year, cover, pictures, tags, note))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        _coconut_data_defaults = {5: __new__.__defaults__[0]}  #214 (line in Coconut source)
        _field_defaults = {"note": __new__.__defaults__[0]}  #214 (line in Coconut source)

    @classmethod  #224 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def __toSamples__(cls) -> T.Any:  #225 (line in Coconut source)
        return _coconut_tail_call_of(singleSample)(Album(  #225 (line in Coconut source)
            "Lake",  #226 (line in Coconut source)
            2026,  #227 (line in Coconut source)
            None,  #228 (line in Coconut source)
            [FileData("pictures", "1.png", "image/png", b"1"),],  #229 (line in Coconut source)
            ["a", "b"]))  #230 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'year', 'cover', 'pictures', 'tags', 'note'))  #225 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def _png(name: str, contents: T.Any) -> FileData[T.Any]:  #234 (line in Coconut source)
    return _coconut_tail_call_of(FileData)(name, name + ".png", "image/png", contents)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_png)  #234 (line in Coconut source)


def test_types() -> None:  #238 (line in Coconut source)
    album = Album(  #239 (line in Coconut source)
        "Sea", 2025, _png("cover", b"c"),  #240 (line in Coconut source)
        [_png("pictures", b"1"), _png("pictures", b"2")], ["x", "y"], "hm")  #241 (line in Coconut source)
    form = toMultipart(album)  #243 (line in Coconut source)
    assert [(x.iName, x.iValue) for x in form.inputs] == [  #244 (line in Coconut source)
        ("name", "Sea"), ("year", "2025"), ("tags", "x"), ("tags", "y"), ("note", "hm")]  #245 (line in Coconut source)
    assert fromMultipart(Album, form) == Right(album)  #247 (line in Coconut source)
    bare = album._replace(cover=None, pictures=[], tags=[], note=None)  #248 (line in Coconut source)
    assert fromMultipart(Album, toMultipart(bare)) == Right(bare)  #249 (line in Coconut source)
    wrong = MultipartData([Input("name", "a"), Input("year", "b")], [])  #250 (line in Coconut source)
    assert (isinstance)(fromMultipart(Album, wrong), Left)  #251 (line in Coconut source)
    assert fromMultipart(Album, MultipartData([], [])) == Left("Field name not found")  #252 (line in Coconut source)
    assert (isinstance)(raised(lambda: fromMultipart(int, form)), TypeError)  #253 (line in Coconut source)
    assert (isinstance)(raised(lambda: toMultipart(3)), TypeError)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types)  #238 (line in Coconut source)


def test_lookups() -> None:  #257 (line in Coconut source)
    form = MultipartData(  #258 (line in Coconut source)
        [Input("n", "1"), Input("n", "2"), Input("s", "x")], [_png("f", b""),])  #259 (line in Coconut source)
    assert lookupInput("n", form) == Right("1")  #261 (line in Coconut source)
    assert lookupAllInputs("n", form) == ["1", "2"]  #262 (line in Coconut source)
    assert lookupInputAs(int, "n", form) == Right(1)  #263 (line in Coconut source)
    assert lookupInputAs(int, "m", form) == Left("Field m not found")  #264 (line in Coconut source)
    assert list(lookupAllInputsAs(int, "n", form).x) == [1, 2]  #265 (line in Coconut source)
    assert (isinstance)(lookupAllInputsAs(int, "s", form), Left)  #266 (line in Coconut source)
    assert lookupFile("f", form).__fmap__(((lambda _coconut_obj: _coconut_obj.fdFileName) if TYPE_CHECKING else _coconut.operator.attrgetter("fdFileName"))) == Right("f.png")  #267 (line in Coconut source)
    assert lookupAllFiles("g", form) == []  #268 (line in Coconut source)
    both = form.__mappend__(form)  #269 (line in Coconut source)
    assert (len(both.inputs), len(both.files)) == (6, 2)  #270 (line in Coconut source)


# Clients:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lookups)  #257 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _asking(application: Application, ask: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #276 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(withApplication(pure(application), lambda port: (  #277 (line in Coconut source)
        newManager(defaultManagerSettings)  #278 (line in Coconut source)
        .__fmap__(_coconut_complex_partial(mkClientEnv, {1: BaseUrl(Http(), "localhost", port, "")}, 2, ()))  #279 (line in Coconut source)
        .__bind__(ask))))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asking)  #276 (line in Coconut source)


_NAME = 'odd "name"\r\n\\.png'  #284 (line in Coconut source)


def test_client_in_memory() -> None:  #287 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[T.Any]  #288 (line in Coconut source)
    one = "a" / MultipartForm(Mem, Album) / Post([JSON,], _coconut.Annotated['_coconut.typing.Sequence[T.Any]', _coconut_type_expr_0])  #288 (line in Coconut source)
    shown = lambda album: pure([  #289 (line in Coconut source)
        album.name,  #290 (line in Coconut source)
        album.year,  #291 (line in Coconut source)
        [[x.fdFileName, x.fdFileCType, len(x.fdPayload)] for x in album.pictures]])  #292 (line in Coconut source)
    album = Album(  #294 (line in Coconut source)
        "Ü", 1, None, [FileData("", "b.bin", "x/y", b"\r\n--" * 50000),], [])  #295 (line in Coconut source)
    assert _asking(serve(one, shown), lambda env: runClientM(client(one)(album), env)) == Right(  #297 (line in Coconut source)
        ["Ü", 1, [["b.bin", "x/y", 200000],]])  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_client_in_memory)  #287 (line in Coconut source)


class Upload(_coconut.NamedTuple("Upload", [("file", 'FileData[str]')])):  #302 (line in Coconut source)
    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ('file',)  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        file: FileData[str]  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (file,) = _coconut.data_field_getters(1)  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('file',))  #302 (line in Coconut source)


def test_temporary_files(tmp_path) -> None:  #305 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #306 (line in Coconut source)
    two = "f" / MultipartForm(Tmp, Upload) / Post([JSON,], _coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_1])  #306 (line in Coconut source)
    path = tmp_path / "big"  #307 (line in Coconut source)
    path.write_bytes(b"0123456789" * 100000)  #308 (line in Coconut source)
    there = tmp_path / "uploads"  #309 (line in Coconut source)
    there.mkdir()  #310 (line in Coconut source)
    options = defaultMultipartOptions(Tmp)._replace(  #311 (line in Coconut source)
        backendOptions=TmpBackendOptions(pure(str(there)), "upload"))  #312 (line in Coconut source)

    @_coconut_tco  #315 (line in Coconut source)
    def handler(got: Upload) -> Handler[T.Any]:  #315 (line in Coconut source)
        with open(got.file.fdPayload, "rb") as f:  #316 (line in Coconut source)
            same = f.read() == path.read_bytes()  #317 (line in Coconut source)
        return _coconut_tail_call_of(pure)([got.file.fdPayload, got.file.fdFileName, str(same)])  #318 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handler, None, lambda: {"Upload": lambda: Upload, "Handler": lambda: Handler, "T": lambda: T})  #315 (line in Coconut source)


    found = _asking(  #320 (line in Coconut source)
        serveWithContext(two, [options,], handler),  #321 (line in Coconut source)
        lambda env: runClientM(client(two)(  #322 (line in Coconut source)
            Upload(FileData("", "big", "a/b", str(path))))  #323 (line in Coconut source)
        , env)  #324 (line in Coconut source)
        ).x  #325 (line in Coconut source)
    assert found[1:] == ["big", "True"]  #326 (line in Coconut source)
    assert os.path.dirname(found[0]) == str(there) and found[0].endswith("upload")  #327 (line in Coconut source)
    # (the file goes once the request is over, which can be after the client has its answer)
    assert any((time.sleep(0.01) or not any(there.iterdir()) for _ in range(1000)))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_temporary_files)  #305 (line in Coconut source)


def test_bodies() -> None:  #332 (line in Coconut source)
    form = MultipartData([Input('a"b', "1"),], [FileData("f", _NAME, "t/\r\nx", b"hi"),])  #333 (line in Coconut source)
    assert multipartToBody(Mem, b"XX", form) == (  #334 (line in Coconut source)
        b'--XX\r\nContent-Disposition: form-data; name="a\\"b"\r\n'  #335 (line in Coconut source)
        + b"Content-Type: text/plain; charset=utf-8\r\n\r\n1\r\n"  #336 (line in Coconut source)
        + b'--XX\r\nContent-Disposition: form-data; name="f"; '  #337 (line in Coconut source)
        + b'filename="odd \\"name\\"%0D%0A\\\\.png"\r\nContent-Type: t/x\r\n\r\nhi\r\n'  #338 (line in Coconut source)
        + b"--XX--\r\n")  #339 (line in Coconut source)
    assert len(unIO(genBoundary)) == 55 and unIO(genBoundary) != unIO(genBoundary)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bodies)  #332 (line in Coconut source)


def test_docs() -> None:  #344 (line in Coconut source)
    route = "a" / MultipartForm(Mem, Album) / Post([JSON,], bool)  #345 (line in Coconut source)
    text = markdown(docs(route))  #346 (line in Coconut source)
    assert "Multipart Request Samples" in text, TYPE_CHECKING or _coconut_assert_msg('"Multipart Request Samples" in text', 'text', text)  #347 (line in Coconut source)
    assert "        - *year*: `2026`\n" in text, TYPE_CHECKING or _coconut_assert_msg('"        - *year*: `2026`\\n" in text', 'text', text)  #348 (line in Coconut source)
    assert "        - *pictures*, content-type: `image/png`\n" in text, TYPE_CHECKING or _coconut_assert_msg('"        - *pictures*, content-type: `image/png`\\n" in text', 'text', text)  #349 (line in Coconut source)
    assert safeLink(route, route).linkSegments == ("a",)  #350 (line in Coconut source)


# WebSockets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_docs)  #344 (line in Coconut source)


sockets = (  #356 (line in Coconut source)
    "echo" / WebSocket()  #357 (line in Coconut source)
    | "pending" / WebSocketPending()  #358 (line in Coconut source)
    | "double" / WebSocketConduit(int, int)  #359 (line in Coconut source)
    | "count" / WebSocketSource(int)  #360 (line in Coconut source)
    | "echo" / Get([PlainText,], str))  #361 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def _echo(conn: Connection) -> Handler[Unit]:  #365 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(receiveData(str, conn).__bind__(lambda x: sendTextData(conn, x[::-1])))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_echo)  #365 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def _no(pending: PendingConnection) -> Handler[Unit]:  #369 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(rejectRequest(pending, b"no"))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no)  #369 (line in Coconut source)


doubling: ConduitT[int, int, T.Any] = awaitForever(lambda x: yield_(2 * x))  #373 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #373 (line in Coconut source)
socket_app = serve(  #374 (line in Coconut source)
    sockets, (_echo, _no, doubling, yieldMany([1, 2, 3]), lambda: pure("page")))  #375 (line in Coconut source)


@do  #379 (line in Coconut source)
@_coconut_lazy_annotated  #380 (line in Coconut source)
async def _doubles(conn: Connection) -> IO[T.Any]:  #380 (line in Coconut source)
    await sendTextData(conn, "1")  #381 (line in Coconut source)
    first = await receiveData(str, conn)  #382 (line in Coconut source)
    await sendTextData(conn, "nonsense")  #383 (line in Coconut source)
    await sendTextData(conn, "21")  #384 (line in Coconut source)
    return pure([first, await receiveData(str, conn)])  #385 (line in Coconut source)



@do  #388 (line in Coconut source)
@_coconut_lazy_annotated  #389 (line in Coconut source)
async def _numbers(conn: Connection) -> IO[T.Any]:  #389 (line in Coconut source)
    return pure([await receiveData(str, conn) for _ in range(3)])  #390 (line in Coconut source)



def test_websockets() -> None:  #393 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    def talk(path: str, talking: _coconut.typing.Callable[[Connection], IO[T.Any]]) -> T.Any:  #394 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(withApplication(  #395 (line in Coconut source)
            pure(socket_app), lambda port: runClient("localhost", port, path, talking)))  #396 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #394 (line in Coconut source)


    assert talk("/echo", lambda conn: (  #399 (line in Coconut source)
        sendTextData(conn, "abc").__bind__(lambda _: receiveData(str, conn))  #400 (line in Coconut source)
        )) == "cba"  #401 (line in Coconut source)
    assert talk("/double", _doubles) == ["2", "42"]  #402 (line in Coconut source)
    assert talk("/count", _numbers) == ["1", "2", "3"]  #403 (line in Coconut source)
    # (and then it closes)
    assert (  #405 (line in Coconut source)
        (isinstance)(  #407 (line in Coconut source)
        raised(lambda: talk("/count", lambda conn: forever(receiveData(str, conn)))),  #406 (line in Coconut source)
        ConnectionException))  #407 (line in Coconut source)
    assert raised(lambda: talk("/pending", _coconut_partial(receiveData, str))) is not None  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_websockets)  #393 (line in Coconut source)


def test_no_websocket() -> None:  #412 (line in Coconut source)
    def ask(path: str) -> (_coconut.typing.Tuple[int, bytes]):  #413 (line in Coconut source)
        res = unIO(runSession(  #414 (line in Coconut source)
            srequest(SRequest(setPath(defaultRequest, path), b"")), socket_app))  #415 (line in Coconut source)
        return (res.simpleStatus.statusCode, res.simpleBody)  #417 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "int": lambda: int, "bytes": lambda: bytes})  #413 (line in Coconut source)


    assert ask("/echo") == (200, b"page")  #419 (line in Coconut source)
    assert ask("/count") == (426, b"")  #420 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_websocket)  #412 (line in Coconut source)
