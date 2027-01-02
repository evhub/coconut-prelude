#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7b8ce986

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Yesod/Test/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Test (the yesod-test package): tests of a site, which ask for its pages as
a browser does, with its cookies, but without a server.

    spec = yesodSpec(App(),
        ydescribe("registration",
            yit("says what's wrong", do_(
                get(RegisterR()),
                statusIs(200),
                request(
                    setMethod(b"POST"),
                    setUrl(RegisterR()),
                    byLabelExact("Name", ""),
                    addToken,
                ),
                statusIs(200),
                htmlAnyContain(".errors", "Value is required"),
            )),
        ),
    )

An example is a YesodExample, and what's in a request is a RequestBuilder. They
are both monads, so one that goes by what it finds is a do block:

    @do
    async def example() -> YesodExample[Unit]:
        await get(HomeR())
        response = await getResponse
        ...

yesodSpec makes an Hspec Spec. For a test of pytest, unIO(runYesodExample(
testApp(App()), example)) runs one. (pytest takes any function whose name starts
with test for a test, so a module that imports testApp or testSetCookie needs
the setting python_functions = "test_*".)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import re as _re  #37 (line in Coconut source)
import sys as _sys  #38 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    import typing as T  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    try:  #39 (line in Coconut source)
        T = _coconut.typing  #39 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #39 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #39 (line in Coconut source)

from prelude.base.classes import liftIO  #41 (line in Coconut source)
from prelude.base.do_notation import do  #42 (line in Coconut source)
from prelude.base.foldable import sequence_  #43 (line in Coconut source)
from prelude.base.io import IO  #44 (line in Coconut source)
from prelude.base.show import show  #45 (line in Coconut source)
from prelude.base.types import Either  #46 (line in Coconut source)
from prelude.base.types import Just  #46 (line in Coconut source)
from prelude.base.types import Left  #46 (line in Coconut source)
from prelude.base.types import Maybe  #46 (line in Coconut source)
from prelude.base.types import Nothing  #46 (line in Coconut source)
from prelude.base.types import Right  #46 (line in Coconut source)
from prelude.base.types import Unit  #46 (line in Coconut source)
from prelude.base.types import either  #46 (line in Coconut source)
from prelude.base.types import error  #46 (line in Coconut source)
from prelude.base.types import nothing  #46 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #58 (line in Coconut source)
from prelude.Data.ByteString.Base64 import encode  #59 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #60 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #61 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #61 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #62 (line in Coconut source)
import prelude.Network.HTTP.Types as _HTTP  #63 (line in Coconut source)
from prelude.Network.HTTP.Types import Header  #64 (line in Coconut source)
from prelude.Network.HTTP.Types import http11  #64 (line in Coconut source)
from prelude.Network.Wai import Application  #65 (line in Coconut source)
from prelude.Network.Wai import Middleware  #65 (line in Coconut source)
from prelude.Network.Wai import defaultRequest  #65 (line in Coconut source)
from prelude.Network.Wai.Test import SRequest  #66 (line in Coconut source)
from prelude.Network.Wai.Test import SResponse  #66 (line in Coconut source)
from prelude.Network.Wai.Test import runSession  #66 (line in Coconut source)
from prelude.Network.Wai.Test import setPath  #66 (line in Coconut source)
from prelude.Network.Wai.Test import srequest  #66 (line in Coconut source)
import prelude.Test.HUnit as _HUnit  #67 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import before  #68 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Spec  #69 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import describe  #69 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import it  #69 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #70 (line in Coconut source)
from prelude.Text.Blaze.Html.Renderer.Text import renderHtml  #71 (line in Coconut source)
from prelude.Text.HTML.DOM import parseLBS  #72 (line in Coconut source)
from prelude.Text.XML.Cursor import Cursor  #73 (line in Coconut source)
from prelude.Text.XML.Cursor import attribute  #73 (line in Coconut source)
from prelude.Text.XML.Cursor import attributeIs  #73 (line in Coconut source)
from prelude.Text.XML.Cursor import child  #73 (line in Coconut source)
from prelude.Text.XML.Cursor import content  #73 (line in Coconut source)
from prelude.Text.XML.Cursor import descendant  #73 (line in Coconut source)
from prelude.Text.XML.Cursor import element  #73 (line in Coconut source)
from prelude.Text.XML.Cursor import fromDocument  #73 (line in Coconut source)
from prelude.typevars import TypeForm  #83 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #84 (line in Coconut source)
from prelude.Web.Cookie import parseSetCookie  #84 (line in Coconut source)
from prelude.Web.Cookie import renderCookiesBS  #84 (line in Coconut source)
from prelude.Yesod.Core.Dispatch import toWaiAppPlain  #85 (line in Coconut source)
from prelude.Yesod.Core.Handler import defaultCsrfCookieName  #86 (line in Coconut source)
from prelude.Yesod.Core.Handler import defaultCsrfHeaderName  #86 (line in Coconut source)
from prelude.Yesod.Core.Handler import toTextUrl  #86 (line in Coconut source)
from prelude.Yesod.Core.Internal.Run import runFakeHandler  #91 (line in Coconut source)
from prelude.Yesod.Core.Json import contentTypeHeaderIsJson  #92 (line in Coconut source)
from prelude.Yesod.Core.Types import Logger  #93 (line in Coconut source)
from prelude.Yesod.Routes.Class import parseRoute  #94 (line in Coconut source)
from prelude.Yesod.Test.Internal import contentTypeHeaderIsUtf8  #95 (line in Coconut source)
from prelude.Yesod.Test.Internal import getBodyTextPreview  #95 (line in Coconut source)
from prelude.Yesod.Test.Internal.SIO import SIO  #96 (line in Coconut source)
from prelude.Yesod.Test.Internal.SIO import evalSIO  #96 (line in Coconut source)
from prelude.Yesod.Test.Internal.SIO import execSIO  #96 (line in Coconut source)
from prelude.Yesod.Test.Internal.SIO import getSIO  #96 (line in Coconut source)
from prelude.Yesod.Test.Internal.SIO import modifySIO  #96 (line in Coconut source)
from prelude.Yesod.Test.Internal.SIO import putSIO  #96 (line in Coconut source)
from prelude.Yesod.Test.TransversingCSS import HtmlLBS  #104 (line in Coconut source)
from prelude.Yesod.Test.TransversingCSS import Query  #104 (line in Coconut source)
from prelude.Yesod.Test.TransversingCSS import findAttributeBySelector  #104 (line in Coconut source)
from prelude.Yesod.Test.TransversingCSS import findBySelector  #104 (line in Coconut source)

#: type Cookies = M.Map ByteString Cookie.SetCookie
if TYPE_CHECKING:  #112 (line in Coconut source)
    Cookies = _coconut.TypeAliasType("Cookies", 'T.Mapping[bytes, SetCookie]')  # type: _coconut.typing.TypeAlias  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    Cookies = _coconut_type_alias('Cookies', 'T.Mapping[bytes, SetCookie]', _coconut.globals())  #112 (line in Coconut source)



class YesodExampleData(_coconut.NamedTuple("YesodExampleData", [("yedApp", 'Application'), ("yedSite", 'T.Any'), ("yedCookies", 'Cookies'), ("yedResponse", 'Maybe[SResponse]')])):  #115 (line in Coconut source)
    """
    data YesodExampleData site = YesodExampleData
        { yedApp :: Application
        , yedSite :: site
        , yedCookies :: Cookies
        , yedResponse :: Maybe SResponse
        }
    -- what an example is at: its cookies, and the last response
    """  #129 (line in Coconut source)


    #: type YesodExample site = SIO (YesodExampleData site)
    #: -- (here, without the site's type)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('yedApp', 'yedSite', 'yedCookies', 'yedResponse')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        yedApp: Application  #115 (line in Coconut source)
        yedSite: T.Any  #115 (line in Coconut source)
        yedCookies: Cookies  #115 (line in Coconut source)
        yedResponse: Maybe[SResponse]  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (yedApp, yedSite, yedCookies, yedResponse,) = _coconut.data_field_getters(4)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    def __new__(cls,  #115 (line in Coconut source)
        yedApp: Application,  #116 (line in Coconut source)
        yedSite: T.Any,  #117 (line in Coconut source)
        yedCookies: Cookies=_coconut_frozendict(),  #118 (line in Coconut source)
        yedResponse: Maybe[SResponse]=nothing):  #119 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (yedApp, yedSite, yedCookies, yedResponse))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #115 (line in Coconut source)
        _field_defaults = {"yedCookies": __new__.__defaults__[0], "yedResponse": __new__.__defaults__[1]}  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('yedApp', 'yedSite', 'yedCookies', 'yedResponse'))  #115 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #134 (line in Coconut source)
if TYPE_CHECKING:  #134 (line in Coconut source)
    YesodExample = _coconut.TypeAliasType("YesodExample", 'SIO[YesodExampleData, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    YesodExample = _coconut_type_alias('YesodExample', 'SIO[YesodExampleData, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #134 (line in Coconut source)



class _coconut_union_RequestPart(_coconut.union_base):  #137 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    if TYPE_CHECKING:  #137 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ReqKvPart], _coconut.typing.Type[ReqFilePart]], ...]]'  #137 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RequestPart]]'  #137 (line in Coconut source)
    else:  #137 (line in Coconut source)
        _coconut_union_variants = ('ReqKvPart', 'ReqFilePart')  #137 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RequestPart = _coconut.class_named(_coconut_py_str('RequestPart'))(_coconut_union_RequestPart)  #137 (line in Coconut source)
class ReqKvPart(_coconut_union_RequestPart, _coconut.NamedTuple("ReqKvPart", [("partName", 'str'), ("partValue", 'str')]), _coconut.union_variant):  #138 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('partName', 'partValue')  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        partName: str  #138 (line in Coconut source)
        partValue: str  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (partName, partValue,) = _coconut.data_field_getters(2)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('partName', 'partValue'))  #138 (line in Coconut source)
class ReqFilePart(_coconut_union_RequestPart, _coconut.NamedTuple("ReqFilePart", [("partName", 'str'), ("partPath", 'str'), ("partBytes", 'bytes'), ("partMime", 'str')]), _coconut.union_variant):  #139 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('partName', 'partPath', 'partBytes', 'partMime')  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        partName: str  #139 (line in Coconut source)
        partPath: str  #139 (line in Coconut source)
        partBytes: bytes  #139 (line in Coconut source)
        partMime: str  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (partName, partPath, partBytes, partMime,) = _coconut.data_field_getters(4)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('partName', 'partPath', 'partBytes', 'partMime'))  #139 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    RequestPart: _coconut.typing.TypeAlias = ReqKvPart | ReqFilePart  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    _coconut_union_RequestPart.__union_variants__ = (ReqKvPart, ReqFilePart)  #137 (line in Coconut source)
    _coconut_union_RequestPart.__union__ = _coconut_union_RequestPart  #137 (line in Coconut source)
    RequestPart = _coconut_union_RequestPart  #137 (line in Coconut source)

if TYPE_CHECKING:  #142 (line in Coconut source)
    _PostData = _coconut.TypeAliasType("_PostData", '_coconut.typing.Union[_coconut.typing.Sequence[RequestPart], bytes]')  # type: _coconut.typing.TypeAlias  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    _PostData = _coconut_type_alias('_PostData', '_coconut.typing.Union[_coconut.typing.Sequence[RequestPart], bytes]', _coconut.globals())  #142 (line in Coconut source)



class RequestBuilderData(_coconut.NamedTuple("RequestBuilderData", [("rbdSite", 'T.Any'), ("rbdResponse", 'Maybe[SResponse]'), ("rbdMethod", 'bytes'), ("rbdPath", '_coconut.typing.Sequence[str]'), ("rbdGets", '_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Maybe[bytes]])]'), ("rbdHeaders", '_coconut.typing.Sequence[Header]'), ("rbdPostData", '_PostData')])):  #145 (line in Coconut source)
    """
    data RequestBuilderData site = RequestBuilderData
        { rbdPostData :: RBDPostData
        , rbdResponse :: Maybe SResponse
        , rbdMethod :: H.Method
        , rbdSite :: site
        , rbdPath :: [T.Text]
        , rbdGets :: H.Query
        , rbdHeaders :: H.RequestHeaders
        }
    """  #164 (line in Coconut source)


    #: type RequestBuilder site = SIO (RequestBuilderData site)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('rbdSite', 'rbdResponse', 'rbdMethod', 'rbdPath', 'rbdGets', 'rbdHeaders', 'rbdPostData')  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        rbdSite: T.Any  #145 (line in Coconut source)
        rbdResponse: Maybe[SResponse]  #145 (line in Coconut source)
        rbdMethod: bytes  #145 (line in Coconut source)
        rbdPath: _coconut.typing.Sequence[str]  #145 (line in Coconut source)
        rbdGets: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Maybe[bytes]])]  #145 (line in Coconut source)
        rbdHeaders: _coconut.typing.Sequence[Header]  #145 (line in Coconut source)
        rbdPostData: _PostData  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rbdSite, rbdResponse, rbdMethod, rbdPath, rbdGets, rbdHeaders, rbdPostData,) = _coconut.data_field_getters(7)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    def __new__(cls,  #145 (line in Coconut source)
        rbdSite: T.Any,  #146 (line in Coconut source)
        rbdResponse: Maybe[SResponse]=nothing,  #147 (line in Coconut source)
        rbdMethod: bytes=b"GET",  #148 (line in Coconut source)
        rbdPath: _coconut.typing.Sequence[str]=(),  #149 (line in Coconut source)
        rbdGets: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Maybe[bytes]])]=(),  #150 (line in Coconut source)
        rbdHeaders: _coconut.typing.Sequence[Header]=(),  #151 (line in Coconut source)
        rbdPostData: _PostData=()):  #152 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rbdSite, rbdResponse, rbdMethod, rbdPath, rbdGets, rbdHeaders, rbdPostData))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5]}  #145 (line in Coconut source)
        _field_defaults = {"rbdResponse": __new__.__defaults__[0], "rbdMethod": __new__.__defaults__[1], "rbdPath": __new__.__defaults__[2], "rbdGets": __new__.__defaults__[3], "rbdHeaders": __new__.__defaults__[4], "rbdPostData": __new__.__defaults__[5]}  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rbdSite', 'rbdResponse', 'rbdMethod', 'rbdPath', 'rbdGets', 'rbdHeaders', 'rbdPostData'))  #145 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #168 (line in Coconut source)
if TYPE_CHECKING:  #168 (line in Coconut source)
    RequestBuilder = _coconut.TypeAliasType("RequestBuilder", 'SIO[RequestBuilderData, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    RequestBuilder = _coconut_type_alias('RequestBuilder', 'SIO[RequestBuilderData, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #168 (line in Coconut source)



# Specs:


#: type TestApp site = (site, Middleware)
if TYPE_CHECKING:  #175 (line in Coconut source)
    TestApp = _coconut.TypeAliasType("TestApp", '(_coconut.typing.Tuple[T.Any, Middleware])')  # type: _coconut.typing.TypeAlias  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    TestApp = _coconut_type_alias('TestApp', '(_coconut.typing.Tuple[T.Any, Middleware])', _coconut.globals())  #175 (line in Coconut source)


#: type YSpec site = Hspec.SpecWith (TestApp site)
if TYPE_CHECKING:  #178 (line in Coconut source)
    YSpec = _coconut.TypeAliasType("YSpec", 'Spec')  # type: _coconut.typing.TypeAlias  #178 (line in Coconut source)
else:  #178 (line in Coconut source)
    YSpec = _coconut_type_alias('YSpec', 'Spec', _coconut.globals())  #178 (line in Coconut source)


#: type YesodSpec site = Writer [YesodSpecTree site] ()
#: -- (here, an Hspec Spec, whose examples need a TestApp)
if TYPE_CHECKING:  #182 (line in Coconut source)
    YesodSpec = _coconut.TypeAliasType("YesodSpec", 'Spec')  # type: _coconut.typing.TypeAlias  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    YesodSpec = _coconut_type_alias('YesodSpec', 'Spec', _coconut.globals())  #182 (line in Coconut source)



def testApp(site: T.Any, middleware: Middleware=ident) -> TestApp:  #185 (line in Coconut source)
    """
    testApp :: site -> Middleware -> TestApp site
    """  #188 (line in Coconut source)
    return (site, middleware)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testApp)  #185 (line in Coconut source)


def do_(*examples: SIO[T.Any, T.Any]) -> SIO[T.Any, Unit]:  #192 (line in Coconut source)
    """
    do_ -- (not in Haskell: a do block of things whose results don't matter)
    """  #195 (line in Coconut source)
    return T.cast(T.Any, SIO.resolve(sequence_(examples)))  #196 (line in Coconut source)


#: ydescribe :: String -> YesodSpec site -> YesodSpec site
if not TYPE_CHECKING: _coconut_lazy_annotate_def(do_)  #192 (line in Coconut source)


ydescribe = describe  #200 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def yit(label: str, *examples: YesodExample[T.Any]) -> YesodSpec:  #203 (line in Coconut source)
    """
    yit :: String -> YesodExample site () -> YesodSpec site
    -- an example, which can be several things to do, one after another
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(it)(label, do_(*examples))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yit)  #203 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def yesodSpec(site: T.Any, *specs: YesodSpec) -> Spec:  #211 (line in Coconut source)
    """
    yesodSpec :: YesodDispatch site => site -> YesodSpec site -> Hspec.Spec
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(yesodSpecWithSiteGenerator)(IO.__pure__(site), *specs)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yesodSpec)  #211 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def yesodSpecWithSiteGenerator(make: IO[T.Any], *specs: YesodSpec) -> Spec:  #218 (line in Coconut source)
    """
    yesodSpecWithSiteGenerator :: YesodDispatch site => IO site -> YesodSpec site -> Hspec.Spec
    -- with a new site for each example
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(before)(make.__fmap__(testApp), *specs)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yesodSpecWithSiteGenerator)  #218 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def yesodSpecApp(site: T.Any, make: IO[Application], *specs: YesodSpec) -> Spec:  #226 (line in Coconut source)
    """
    yesodSpecApp :: YesodDispatch site => site -> IO Application -> YesodSpec site -> Hspec.Spec
    -- with an application that isn't only the site, such as one with middleware
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(before)(make.__fmap__(lambda app: testApp(site, const(app))), *specs)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yesodSpecApp)  #226 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #235 (line in Coconut source)

@do  #234 (line in Coconut source)
@_coconut_lazy_annotated  #235 (line in Coconut source)
async def runYesodExample(app: TestApp, example: YesodExample[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #235 (line in Coconut source)
    """
    runYesodExample -- (not in Haskell: runs an example outside of Hspec)
    """  #238 (line in Coconut source)
    site, middleware = app  #239 (line in Coconut source)
    wai_app = await toWaiAppPlain(site)  #240 (line in Coconut source)
    return evalSIO(example, YesodExampleData(middleware(wai_app), site))  #241 (line in Coconut source)


#: getTestYesod :: YesodExample site site

getTestYesod: YesodExample[T.Any] = getSIO.__fmap__(((lambda _coconut_obj: _coconut_obj.yedSite) if TYPE_CHECKING else _coconut.operator.attrgetter("yedSite")))  #245 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)

#: getResponse :: YesodExample site (Maybe SResponse)
getResponse: YesodExample[Maybe[SResponse]] = getSIO.__fmap__(((lambda _coconut_obj: _coconut_obj.yedResponse) if TYPE_CHECKING else _coconut.operator.attrgetter("yedResponse")))  #248 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #248 (line in Coconut source)


@do  #251 (line in Coconut source)
@_coconut_lazy_annotated  #252 (line in Coconut source)
async def testModifySite(  #252 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], IO[(_coconut.typing.Tuple[T.Any, Middleware])]]  #253 (line in Coconut source)
    ) -> YesodExample[Unit]:  #254 (line in Coconut source)
    """
    testModifySite :: YesodDispatch site => (site -> IO (site, Middleware)) -> YesodExample site ()
    -- goes on with another site, which is made from this one
    """  #258 (line in Coconut source)
    site, middleware = await liftIO(func(await getTestYesod))  #259 (line in Coconut source)
    app = await liftIO(toWaiAppPlain(site))  #260 (line in Coconut source)
    return modifySIO(_coconut.operator.methodcaller("_replace", yedSite=site, yedApp=middleware(app)))  #261 (line in Coconut source)



@_coconut_tco  #264 (line in Coconut source)
def testSetCookie(cookie: SetCookie) -> YesodExample[Unit]:  #264 (line in Coconut source)
    """
    testSetCookie :: Cookie.SetCookie -> YesodExample site ()
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(testModifyCookies)(lambda cookies: _coconut_frozendict({**cookies, cookie.setCookieName: cookie}))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testSetCookie)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def testDeleteCookie(name: bytes) -> YesodExample[Unit]:  #271 (line in Coconut source)
    """
    testDeleteCookie :: ByteString -> YesodExample site ()
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(testModifyCookies)(lambda cookies: _coconut_frozendict({k: v for k, v in cookies.items() if k != name}))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testDeleteCookie)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def testModifyCookies(func: _coconut.typing.Callable[[Cookies], Cookies]) -> YesodExample[Unit]:  #278 (line in Coconut source)
    """
    testModifyCookies :: (Cookies -> Cookies) -> YesodExample site ()
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(modifySIO)(lambda data_: data_._replace(yedCookies=func(data_.yedCookies)))  #282 (line in Coconut source)


#: testClearCookies :: YesodExample site ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(testModifyCookies)  #278 (line in Coconut source)


testClearCookies: YesodExample[Unit] = testModifyCookies(const(_coconut_frozendict()))  #286 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #286 (line in Coconut source)


# What's wrong, and where to look:


@_coconut_tco  #292 (line in Coconut source)
def _io(action: IO[T.Any]) -> SIO[T.Any, T.Any]:  #292 (line in Coconut source)
    return _coconut_tail_call_of(SIO.over)(liftIO(action))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_io)  #292 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def _fail(reason: str) -> SIO[T.Any, T.Any]:  #295 (line in Coconut source)
    """failure"""  #296 (line in Coconut source)
    return _coconut_tail_call_of(_io)(_HUnit.assertFailure(reason))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #295 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def _assert(message: str, ok: T.Any) -> YesodExample[Unit]:  #300 (line in Coconut source)
    return _coconut_tail_call_of(_io)(_HUnit.assertBool(message, bool(ok)))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert)  #300 (line in Coconut source)


@do  #304 (line in Coconut source)
@_coconut_lazy_annotated  #305 (line in Coconut source)
async def _with_response(  #305 (line in Coconut source)
    why: str,  #306 (line in Coconut source)
    func: _coconut.typing.Callable[[SResponse], SIO[T.Any, T.Any]]  #307 (line in Coconut source)
    ) -> SIO[T.Any, T.Any]:  #308 (line in Coconut source)
    """withResponse', in an example or a request."""  #309 (line in Coconut source)
    state = await getSIO  #310 (line in Coconut source)
    response = (  #311 (line in Coconut source)
        state.yedResponse if (_coconut.isinstance)(state, YesodExampleData) else state.rbdResponse)  #312 (line in Coconut source)
    return (  #314 (line in Coconut source)
        func(response.x)  #315 (line in Coconut source)
        if (isinstance)(response, Just)  #316 (line in Coconut source)
        else _fail("There was no response, you should make a request." + why))  #317 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #321 (line in Coconut source)

@_coconut_tco  #325 (line in Coconut source)
def withResponse(func: _coconut.typing.Callable[[SResponse], YesodExample[_coconut_typevar_A_3]]) -> YesodExample[_coconut_typevar_A_3]:  #321 (line in Coconut source)
    """
    withResponse :: (SResponse -> YesodExample site a) -> YesodExample site a
    -- with the last response, which there has to be
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(_with_response)("", func)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResponse)  #321 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def parseHTML(html: HtmlLBS) -> Cursor:  #329 (line in Coconut source)
    """
    parseHTML :: HtmlLBS -> Cursor
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(fromDocument)(parseLBS(html))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHTML)  #329 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def _query(query: Query) -> SIO[T.Any, _coconut.typing.Sequence[str]]:  #336 (line in Coconut source)
    return _coconut_tail_call_of(_with_response)(  #336 (line in Coconut source)
        " A response was needed because: \n - Tried to read the HTML of a previous response.",  #337 (line in Coconut source)
        lambda response: either(  #338 (line in Coconut source)
            lambda err: _fail(f"{query} did not parse: {err}"),  #339 (line in Coconut source)
            SIO.__pure__,  #340 (line in Coconut source)
            findBySelector(response.simpleBody, query)))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #336 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def htmlQuery(query: Query) -> YesodExample[_coconut.typing.Sequence[HtmlLBS]]:  #346 (line in Coconut source)
    """
    htmlQuery :: Query -> YesodExample site [HtmlLBS]
    -- the HTML of everything that a CSS selector matches
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(_query(query).__fmap__)(lambda found: [s.encode() for s in found])  #351 (line in Coconut source)


# Assertions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlQuery)  #346 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #357 (line in Coconut source)

@_coconut_tco  #360 (line in Coconut source)
def assertEq(message: str, expected: _coconut_typevar_A_4, actual: _coconut_typevar_A_4) -> YesodExample[Unit]:  #357 (line in Coconut source)
    """
    assertEq :: (Eq a, Show a) => String -> a -> a -> YesodExample site ()
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(_io)(_HUnit.assertEqual(f"Assertion: {message}\n", expected, actual))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertEq)  #357 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #367 (line in Coconut source)
def assertNotEq(message: str, a: _coconut_typevar_A_5, b: _coconut_typevar_A_5) -> YesodExample[Unit]:  #364 (line in Coconut source)
    """
    assertNotEq :: (Eq a, Show a) => String -> a -> a -> YesodExample site ()
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(_assert)(f"Assertion: {message}\nBoth arguments:  {show(a)}\n", a != b)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertNotEq)  #364 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def assertEqualNoShow(message: str, a: _coconut_typevar_A_6, b: _coconut_typevar_A_6) -> YesodExample[Unit]:  #371 (line in Coconut source)
    """
    assertEqualNoShow :: Eq a => String -> a -> a -> YesodExample site ()
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(_assert)(message, a == b)  #375 (line in Coconut source)


#: assertEqual :: Eq a => String -> a -> a -> YesodExample site ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertEqualNoShow)  #371 (line in Coconut source)


assertEqual = assertEqualNoShow  #379 (line in Coconut source)


def _header(name: _coconut.typing.Union[CI[bytes], str], response: SResponse) -> _coconut.typing.Optional[bytes]:  #382 (line in Coconut source)
    return next((v for k, v in response.simpleHeaders if k == _header_name(name)), None)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #382 (line in Coconut source)


if TYPE_CHECKING:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    def _header_name(name: _coconut.typing.Union[CI[bytes], bytes, str]) -> CI[bytes]:  #386 (line in Coconut source)

        if _coconut.isinstance(name, str):  #388 (line in Coconut source)
            _coconut_case_name_0 = name  #388 (line in Coconut source)
            return mk(_coconut_case_name_0.encode())  #388 (line in Coconut source)
        if _coconut.isinstance(name, bytes):  #389 (line in Coconut source)
            _coconut_case_name_1 = name  #389 (line in Coconut source)
            return mk(_coconut_case_name_1)  #389 (line in Coconut source)
        return name  #390 (line in Coconut source)


else:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": '_coconut.typing.Union[CI[bytes], bytes, str]', "return": 'CI[bytes]'})  #386 (line in Coconut source)
    def _header_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #386 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #386 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #386 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #386 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #386 (line in Coconut source)
        if not _coconut_match_check_0:  #388 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #388 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #388 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #388 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, str):  #388 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_0  #388 (line in Coconut source)
                    if not _coconut_match_kwargs:  #388 (line in Coconut source)
                        _coconut_match_check_0 = True  #388 (line in Coconut source)
            if _coconut_match_check_0:  #388 (line in Coconut source)
                name = _coconut_match_set_name_name  #388 (line in Coconut source)

                return _coconut_tail_call_of(mk)(name.encode())  #388 (line in Coconut source)

        if not _coconut_match_check_0:  #389 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #389 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #389 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #389 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, bytes):  #389 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_1  #389 (line in Coconut source)
                    if not _coconut_match_kwargs:  #389 (line in Coconut source)
                        _coconut_match_check_0 = True  #389 (line in Coconut source)
            if _coconut_match_check_0:  #389 (line in Coconut source)
                name = _coconut_match_set_name_name  #389 (line in Coconut source)

                return _coconut_tail_call_of(mk)(name)  #389 (line in Coconut source)

        if not _coconut_match_check_0:  #390 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #390 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #390 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_2  #390 (line in Coconut source)
                if not _coconut_match_kwargs:  #390 (line in Coconut source)
                    _coconut_match_check_0 = True  #390 (line in Coconut source)
            if _coconut_match_check_0:  #390 (line in Coconut source)
                name = _coconut_match_set_name_name  #390 (line in Coconut source)

                return name  #390 (line in Coconut source)



        if _coconut_match_check_0 is False:  #386 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _header_name', _coconut_match_args, _coconut_match_kwargs)  #386 (line in Coconut source)




def _preview(response: SResponse) -> str:  #393 (line in Coconut source)
    """The page, if it's text."""  #394 (line in Coconut source)
    return (  #395 (line in Coconut source)
        ". For debugging, the body was: " + getBodyTextPreview(response.simpleBody)  #396 (line in Coconut source)
        if contentTypeHeaderIsUtf8((b"" if (__coconut_none_coalesce_0__ := _header("Content-Type", response)) is None else __coconut_none_coalesce_0__))  #397 (line in Coconut source)
        else "")  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_preview)  #393 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def statusIs(expected: int) -> YesodExample[Unit]:  #402 (line in Coconut source)
    """
    statusIs :: Int -> YesodExample site ()
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(lambda response: _assert(  #406 (line in Coconut source)
        f"Expected status was {expected} but received status was "  #407 (line in Coconut source)
        + f"{response.simpleStatus.statusCode}{_preview(response)}",  #408 (line in Coconut source)
        response.simpleStatus.statusCode == expected))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusIs)  #402 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def assertHeader(name: _coconut.typing.Union[CI[bytes], str], value: bytes) -> YesodExample[Unit]:  #413 (line in Coconut source)
    """
    assertHeader :: CI ByteString -> ByteString -> YesodExample site ()
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(lambda response: _assert(  #417 (line in Coconut source)
        f"Expected header {show(_header_name(name))} to be {show(value)}, but "  #418 (line in Coconut source)
        + (  #419 (line in Coconut source)
            "it was not present"  #420 (line in Coconut source)
            if _header(name, response) is None  #421 (line in Coconut source)
            else "received " + show(_header(name, response))),  #422 (line in Coconut source)
        _header(name, response) == value))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertHeader)  #413 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def assertNoHeader(name: _coconut.typing.Union[CI[bytes], str]) -> YesodExample[Unit]:  #428 (line in Coconut source)
    """
    assertNoHeader :: CI ByteString -> YesodExample site ()
    """  #431 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(lambda response: _assert(  #432 (line in Coconut source)
        f"Unexpected header {show(_header_name(name))} containing {show(_header(name, response))}",  #433 (line in Coconut source)
        _header(name, response) is None))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertNoHeader)  #428 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def _text(response: SResponse) -> str:  #438 (line in Coconut source)
    return _coconut_tail_call_of(response.simpleBody.decode)("utf-8", "replace")  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #438 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def bodyEquals(text: str) -> YesodExample[Unit]:  #441 (line in Coconut source)
    """
    bodyEquals :: String -> YesodExample site ()
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(lambda response: _assert(  #445 (line in Coconut source)
        f"Expected body to equal:\n\t{text}\nActual is:\n\t{_text(response)}",  #446 (line in Coconut source)
        response.simpleBody == text.encode()))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bodyEquals)  #441 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def bodyContains(text: str) -> YesodExample[Unit]:  #451 (line in Coconut source)
    """
    bodyContains :: String -> YesodExample site ()
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(lambda response: _assert(  #455 (line in Coconut source)
        f"Expected body to contain `{text}`{_preview(response)}", text in _text(response)))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bodyContains)  #451 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def bodyNotContains(text: str) -> YesodExample[Unit]:  #460 (line in Coconut source)
    """
    bodyNotContains :: String -> YesodExample site ()
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(lambda response: _assert(  #464 (line in Coconut source)
        f"Expected body to not contain `{text}`{_preview(response)}",  #465 (line in Coconut source)
        text not in _text(response)))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bodyNotContains)  #460 (line in Coconut source)


def _contains(text: str) -> _coconut.typing.Callable[[str], bool]:  #470 (line in Coconut source)
    return (_coconut_partial(_coconut_in, renderHtml(toHtml(text))))  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contains)  #470 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def _matched(query: Query, func: _coconut.typing.Callable[[_coconut.typing.Sequence[str]], YesodExample[T.Any]]) -> YesodExample[T.Any]:  #473 (line in Coconut source)
    """What to do with what a query matches, if that's anything."""  #474 (line in Coconut source)
    return _coconut_tail_call_of(_query(query).__bind__)(  #475 (line in Coconut source)
        lambda found: func(found) if found else _fail("Nothing matched css query: " + query))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matched)  #473 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def htmlAllContain(query: Query, text: str) -> YesodExample[Unit]:  #480 (line in Coconut source)
    """
    htmlAllContain :: Query -> String -> YesodExample site ()
    -- that everything a CSS selector matches has some text in it
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(_matched)(query, lambda found: _assert(  #485 (line in Coconut source)
        f"Not all {query} contain {text} matches: {show(found)}",  #486 (line in Coconut source)
        all(map(_contains(text), found))))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlAllContain)  #480 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def htmlAnyContain(query: Query, text: str) -> YesodExample[Unit]:  #491 (line in Coconut source)
    """
    htmlAnyContain :: Query -> String -> YesodExample site ()
    """  #494 (line in Coconut source)
    return _coconut_tail_call_of(_matched)(query, lambda found: _assert(  #495 (line in Coconut source)
        f"None of {query} contain {text} matches: {show(found)}",  #496 (line in Coconut source)
        any(map(_contains(text), found))))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlAnyContain)  #491 (line in Coconut source)


@do  #501 (line in Coconut source)
@_coconut_lazy_annotated  #502 (line in Coconut source)
async def htmlNoneContain(query: Query, text: str) -> YesodExample[Unit]:  #502 (line in Coconut source)
    """
    htmlNoneContain :: Query -> String -> YesodExample site ()
    """  #505 (line in Coconut source)
    found = list(filter(_contains(text), await _query(query)))  #506 (line in Coconut source)
    return _assert(  #507 (line in Coconut source)
        f"Found {len(found)} instances of {text} in {query} elements", not found)  #508 (line in Coconut source)



@_coconut_tco  #512 (line in Coconut source)
def htmlCount(query: Query, expected: int) -> YesodExample[Unit]:  #512 (line in Coconut source)
    """
    htmlCount :: Query -> Int -> YesodExample site ()
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(_query(query).__bind__)(lambda found: _assert(  #516 (line in Coconut source)
        f"Expected {expected} elements to match {query}, found {len(found)}",  #517 (line in Coconut source)
        len(found) == expected))  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlCount)  #512 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #522 (line in Coconut source)

@_coconut_tco  #526 (line in Coconut source)
def requireJSONResponse(tp: TypeForm[_coconut_typevar_A_7]) -> YesodExample[_coconut_typevar_A_7]:  #522 (line in Coconut source)
    """
    requireJSONResponse :: FromJSON a => YesodExample site a
    -- what's in the last response, as some type
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(lambda response: (  #527 (line in Coconut source)
        either(  #528 (line in Coconut source)
            lambda err: _fail(  #529 (line in Coconut source)
                f"Failed to parse JSON response; error: {err}"  #530 (line in Coconut source)
                + f" JSON: {getBodyTextPreview(response.simpleBody)}"),  #531 (line in Coconut source)
            SIO.__pure__,  #533 (line in Coconut source)
            eitherDecode(tp, response.simpleBody))  #534 (line in Coconut source)
        if contentTypeHeaderIsJson(((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := _header("Content-Type", response)) else b"" if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else b"" if (__coconut_none_coalesce_1__ := _header("Content-Type", response)) is None else __coconut_none_coalesce_1__))  #536 (line in Coconut source)
        else _fail(  #537 (line in Coconut source)
            "Expected `Content-Type: application/json` in the headers, got: "  #538 (line in Coconut source)
            + show(response.simpleHeaders))))  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requireJSONResponse)  #522 (line in Coconut source)


@_coconut_tco  #544 (line in Coconut source)
def _print(text: str) -> SIO[T.Any, Unit]:  #544 (line in Coconut source)
    return _coconut_tail_call_of(_io)(IO(lambda: _sys.stderr.write(text + "\n")).__fmap__(const(())))  #545 (line in Coconut source)


#: printBody :: YesodExample site ()
#: -- shows the last response, for finding out what's wrong with a test
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_print)  #544 (line in Coconut source)


printBody: YesodExample[Unit] = withResponse(lambda response: _print(_text(response)))  #550 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #550 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def printMatches(query: Query) -> YesodExample[Unit]:  #553 (line in Coconut source)
    """
    printMatches :: Query -> YesodExample site ()
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(_query(query).__bind__)(lambda found: _print(show(found)))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printMatches)  #553 (line in Coconut source)


@do  #560 (line in Coconut source)
@_coconut_lazy_annotated  #561 (line in Coconut source)
async def _browse(page: bytes) -> IO[Unit]:  #561 (line in Coconut source)
    from prelude.System.Directory import getTemporaryDirectory  #562 (line in Coconut source)
    from prelude.System.IO import hClose  #563 (line in Coconut source)
    from prelude.System.IO import openBinaryTempFile  #563 (line in Coconut source)
    from prelude.Data.ByteString import hPut  #564 (line in Coconut source)
    import webbrowser  #565 (line in Coconut source)
    import pathlib  #566 (line in Coconut source)
    path, handle = await openBinaryTempFile(  #567 (line in Coconut source)
        await getTemporaryDirectory, "yesod-test-response.html")  #568 (line in Coconut source)
    await hPut(handle, page)  #570 (line in Coconut source)
    await hClose(handle)  #571 (line in Coconut source)
    return IO(lambda: webbrowser.open(pathlib.Path(path).as_uri())).__fmap__(const(()))  #572 (line in Coconut source)


#: browseBody :: YesodExample site ()
#: -- opens the last response in a browser

browseBody: YesodExample[Unit] = withResponse(  #577 (line in Coconut source)
    lambda response: _io(_browse(response.simpleBody)))  #578 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #577 (line in Coconut source)


# What's in a request:


@_coconut_tco  #585 (line in Coconut source)
def _with_part(part: RequestPart) -> RequestBuilder[Unit]:  #585 (line in Coconut source)
    return _coconut_tail_call_of(modifySIO)(lambda rbd: rbd._replace(rbdPostData=_added(rbd.rbdPostData, part)))  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_part)  #585 (line in Coconut source)


if TYPE_CHECKING:  #589 (line in Coconut source)
    @_coconut_tco  #589 (line in Coconut source)
    def _added(post_data: _PostData, part: RequestPart) -> _PostData:  #589 (line in Coconut source)

        if _coconut.isinstance(post_data, bytes):  #591 (line in Coconut source)
            _coconut_case_post_data_0 = post_data  #591 (line in Coconut source)
            return error("Trying to add a parameter after setting binary content.")  #592 (line in Coconut source)
        return [*post_data, part]  #593 (line in Coconut source)


else:  #589 (line in Coconut source)
    @_coconut_tco  #589 (line in Coconut source)
    @_coconut_match_params('0 post_data, part', {"post_data": '_PostData', "part": 'RequestPart', "return": '_PostData'})  #589 (line in Coconut source)
    def _added(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #589 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #589 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #589 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #589 (line in Coconut source)
        if not _coconut_match_check_1:  #591 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("post_data" not in _coconut_match_kwargs):  #591 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], bytes):  #591 (line in Coconut source)
                    _coconut_match_set_name_post_data = _coconut_match_args[0]  #591 (line in Coconut source)
                    if not _coconut_match_kwargs:  #591 (line in Coconut source)
                        _coconut_match_check_1 = True  #591 (line in Coconut source)
            if _coconut_match_check_1:  #591 (line in Coconut source)
                post_data = _coconut_match_set_name_post_data  #591 (line in Coconut source)

                return _coconut_tail_call_of(error)("Trying to add a parameter after setting binary content.")  #592 (line in Coconut source)

        if not _coconut_match_check_1:  #593 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("post_data" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #593 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("post_data")  #593 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #593 (line in Coconut source)
                _coconut_match_set_name_post_data = _coconut_match_temp_3  #593 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_4  #593 (line in Coconut source)
                if not _coconut_match_kwargs:  #593 (line in Coconut source)
                    _coconut_match_check_1 = True  #593 (line in Coconut source)
            if _coconut_match_check_1:  #593 (line in Coconut source)
                post_data = _coconut_match_set_name_post_data  #593 (line in Coconut source)
                part = _coconut_match_set_name_part  #593 (line in Coconut source)

                return [*post_data, part]  #593 (line in Coconut source)



        if _coconut_match_check_1 is False:  #589 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _added', _coconut_match_args, _coconut_match_kwargs)  #589 (line in Coconut source)




@_coconut_tco  #596 (line in Coconut source)
def addPostParam(name: str, value: str) -> RequestBuilder[Unit]:  #596 (line in Coconut source)
    """
    addPostParam :: Text -> Text -> RequestBuilder site ()
    """  #599 (line in Coconut source)
    return _coconut_tail_call_of(_with_part)(ReqKvPart(name, value))  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPostParam)  #596 (line in Coconut source)


@_coconut_tco  #603 (line in Coconut source)
def _with_get(name: str, value: Maybe[bytes]) -> RequestBuilder[Unit]:  #603 (line in Coconut source)
    return _coconut_tail_call_of(modifySIO)(  #603 (line in Coconut source)
        lambda rbd: rbd._replace(rbdGets=[*rbd.rbdGets, (name.encode(), value)]))  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_get)  #603 (line in Coconut source)


@_coconut_tco  #608 (line in Coconut source)
def addGetParam(name: str, value: str) -> RequestBuilder[Unit]:  #608 (line in Coconut source)
    """
    addGetParam :: Text -> Text -> RequestBuilder site ()
    """  #611 (line in Coconut source)
    return _coconut_tail_call_of(_with_get)(name, Just(value.encode()))  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGetParam)  #608 (line in Coconut source)


@_coconut_tco  #615 (line in Coconut source)
def addBareGetParam(name: str) -> RequestBuilder[Unit]:  #615 (line in Coconut source)
    """
    addBareGetParam :: Text -> RequestBuilder site ()
    """  #618 (line in Coconut source)
    return _coconut_tail_call_of(_with_get)(name, nothing)  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBareGetParam)  #615 (line in Coconut source)


@do  #622 (line in Coconut source)
@_coconut_lazy_annotated  #623 (line in Coconut source)
async def addFile(name: str, path: str, mime: str) -> RequestBuilder[Unit]:  #623 (line in Coconut source)
    """
    addFile :: Text -> FilePath -> Text -> RequestBuilder site ()
    -- a file from this computer, and its type, such as "image/png"
    """  #627 (line in Coconut source)
    contents = await liftIO(IO(lambda: _read(path)))  #628 (line in Coconut source)
    return _with_part(ReqFilePart(name, path, contents, mime))  #629 (line in Coconut source)



def _read(path: str) -> bytes:  #632 (line in Coconut source)
    with open(path, "rb") as file:  #633 (line in Coconut source)
        return file.read()  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #632 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def setRequestBody(body: bytes) -> RequestBuilder[Unit]:  #637 (line in Coconut source)
    """
    setRequestBody :: ByteString -> RequestBuilder site ()
    """  #640 (line in Coconut source)
    return _coconut_tail_call_of(modifySIO)(_coconut.operator.methodcaller("_replace", rbdPostData=body))  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBody)  #637 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def addRequestHeader(header: (_coconut.typing.Tuple[_coconut.typing.Union[CI[bytes], str], bytes])) -> RequestBuilder[Unit]:  #644 (line in Coconut source)
    """
    addRequestHeader :: H.Header -> RequestBuilder site ()
    """  #647 (line in Coconut source)
    return _coconut_tail_call_of(modifySIO)(lambda rbd: rbd._replace(  #648 (line in Coconut source)
        rbdHeaders=[*rbd.rbdHeaders, (_header_name(header[0]), header[1])]))  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addRequestHeader)  #644 (line in Coconut source)


@_coconut_tco  #653 (line in Coconut source)
def addBasicAuthHeader(username: str, password: str) -> RequestBuilder[Unit]:  #653 (line in Coconut source)
    """
    addBasicAuthHeader :: CI ByteString -> CI ByteString -> RequestBuilder site ()
    """  #656 (line in Coconut source)
    return _coconut_tail_call_of(addRequestHeader)((  #657 (line in Coconut source)
        mk(b"Authorization"), b"Basic " + encode(f"{username}:{password}".encode())))  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBasicAuthHeader)  #653 (line in Coconut source)


@_coconut_tco  #662 (line in Coconut source)
def setMethod(method: bytes) -> RequestBuilder[Unit]:  #662 (line in Coconut source)
    """
    setMethod :: H.Method -> RequestBuilder site ()
    """  #665 (line in Coconut source)
    return _coconut_tail_call_of(modifySIO)(_coconut.operator.methodcaller("_replace", rbdMethod=method))  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMethod)  #662 (line in Coconut source)


_NO_LOGGER: T.Any = T.cast(T.Any, Logger)(  #669 (line in Coconut source)
    None, IO(lambda: error("Yesod.Test: No logger available")))  #670 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #669 (line in Coconut source)


@do  #674 (line in Coconut source)
@_coconut_lazy_annotated  #675 (line in Coconut source)
async def setUrl(url: T.Any) -> RequestBuilder[Unit]:  #675 (line in Coconut source)
    """
    setUrl :: (Yesod site, RedirectUrl site url) => url -> RequestBuilder site ()
    -- a route, a route and a query, or a URL
    """  #679 (line in Coconut source)
    rbd = await getSIO  #680 (line in Coconut source)
    found = await liftIO(runFakeHandler(_coconut_frozendict(),  #681 (line in Coconut source)
        const(_NO_LOGGER),  #683 (line in Coconut source)
        rbd.rbdSite,  #684 (line in Coconut source)
        toTextUrl(url)))  #685 (line in Coconut source)
    path, _, query = (  #687 (line in Coconut source)
        found.x.partition("?") if (isinstance)(found, Right) else error(show(found)))  #688 (line in Coconut source)
    pieces = [p for p in _HTTP.decodePathSegments(path.encode()) if p]  #690 (line in Coconut source)
    return putSIO(rbd._replace(  #691 (line in Coconut source)
        rbdPath=pieces[2:] if pieces[:1] in (["http:",], ["https:",]) else pieces,  #692 (line in Coconut source)
        rbdGets=[*rbd.rbdGets, *_HTTP.parseQuery(query.encode())]))  #693 (line in Coconut source)


# Filling in the last page's forms:



if TYPE_CHECKING:  #700 (line in Coconut source)
    _Match = _coconut.TypeAliasType("_Match", '_coconut.typing.Callable[[str, str], bool]')  # type: _coconut.typing.TypeAlias  #700 (line in Coconut source)
else:  #700 (line in Coconut source)
    _Match = _coconut_type_alias('_Match', '_coconut.typing.Callable[[str, str], bool]', _coconut.globals())  #700 (line in Coconut source)



@_coconut_tco  #703 (line in Coconut source)
def _in_page(func: _coconut.typing.Callable[[HtmlLBS], RequestBuilder[T.Any]]) -> RequestBuilder[T.Any]:  #703 (line in Coconut source)
    return _coconut_tail_call_of(_with_response)("", lambda response: func(response.simpleBody))  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_page)  #703 (line in Coconut source)


def _all_within(c: Cursor, name: str) -> _coconut.typing.Sequence[Cursor]:  #707 (line in Coconut source)
    return [found for inside in descendant(c) for found in element(name)(inside)]  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_within)  #707 (line in Coconut source)


def _text_in(c: Cursor) -> str:  #711 (line in Coconut source)
    return "".join([s for inside in descendant(c) for s in content(inside)])  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_in)  #711 (line in Coconut source)


@_coconut_tco  #715 (line in Coconut source)
def _from_label(  #715 (line in Coconut source)
    attr: str,  #716 (line in Coconut source)
    match_: _Match,  #717 (line in Coconut source)
    label: str,  #718 (line in Coconut source)
    html: HtmlLBS  #719 (line in Coconut source)
    ) -> Either[str, str]:  #720 (line in Coconut source)
    """
    An attribute of the input that a label is for: the one with the id that it
    says, or else the one inside it.
    """  #724 (line in Coconut source)
    page = parseHTML(html)  #725 (line in Coconut source)
    labels = [  #726 (line in Coconut source)
        c for c in _all_within(page, "label") if match_(label, _text_in(c).strip())]  #727 (line in Coconut source)
    ids = [x for c in labels for x in attribute("for")(c)]  #729 (line in Coconut source)
    inside = [  #730 (line in Coconut source)
        x  #731 (line in Coconut source)
        for c in labels  #732 (line in Coconut source)
        for field in child(c)  #733 (line in Coconut source)
        for found in element("input")(field)  #734 (line in Coconut source)
        for x in attribute(attr)(found)  #735 (line in Coconut source)
        if x]  #736 (line in Coconut source)
    _coconut_case_match_to_0 = ids  #738 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #739 (line in Coconut source)
    if not TYPE_CHECKING:  #739 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #739 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #739 (line in Coconut source)
        if TYPE_CHECKING:  #739 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #739 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #739 (line in Coconut source)
            _coconut_match_set_name_id_ = _coconut.unmatched  #739 (line in Coconut source)
            id_ = _coconut.unmatched  #739 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #739 (line in Coconut source)
            _coconut_match_set_name_id_ = _coconut_case_match_to_0[0]  #739 (line in Coconut source)
            _coconut_case_match_check_0 = True  #739 (line in Coconut source)
        if _coconut_case_match_check_0:  #739 (line in Coconut source)
            id_ = _coconut_match_set_name_id_  #739 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #739 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [id_]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #739 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #739 (line in Coconut source)
        values = [  #740 (line in Coconut source)
            x  #741 (line in Coconut source)
            for c in descendant(page)  #742 (line in Coconut source)
            for found in attributeIs("id", id_)(c)  #743 (line in Coconut source)
            for x in attribute(attr)(found)]  #744 (line in Coconut source)
        if not values:  #748 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"No input with id {id_}")  #747 (line in Coconut source)
        if values[0]:  #750 (line in Coconut source)
            return _coconut_tail_call_of(Right)(values[0])  #749 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"Label {label} resolved to id {id_} which was not found. ")  #751 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #753 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #753 (line in Coconut source)
            if TYPE_CHECKING:  #753 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #753 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #753 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #753 (line in Coconut source)
                _coconut_case_match_check_0 = True  #753 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #753 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #753 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #753 (line in Coconut source)
            if inside:  #754 (line in Coconut source)
                return _coconut_tail_call_of(Right)(inside[0])  #754 (line in Coconut source)
            return _coconut_tail_call_of(Left)("No label contained: " + label)  #754 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #755 (line in Coconut source)
        return _coconut_tail_call_of(Left)("More than one label contained " + label)  #756 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_label)  #715 (line in Coconut source)


@_coconut_tco  #759 (line in Coconut source)
def _found_by_label(attr: str, match_: _Match, label: str) -> RequestBuilder[str]:  #759 (line in Coconut source)
    return _coconut_tail_call_of(_in_page)(lambda html: either(_fail, SIO.__pure__, _from_label(attr, match_, label, html)))  #760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found_by_label)  #759 (line in Coconut source)


@do  #763 (line in Coconut source)
@_coconut_lazy_annotated  #764 (line in Coconut source)
async def _by_label(match_: _Match, label: str, value: str) -> RequestBuilder[Unit]:  #764 (line in Coconut source)
    """byLabelWithMatch"""  #765 (line in Coconut source)
    return addPostParam(await _found_by_label("name", match_, label), value)  #766 (line in Coconut source)



_IS: _Match = lambda label, text: label == text  #769 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #769 (line in Coconut source)
_IN: _Match = lambda label, text: label in text  #770 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #770 (line in Coconut source)
_PREFIX: _Match = lambda label, text: text.startswith(label)  #771 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #771 (line in Coconut source)
_SUFFIX: _Match = lambda label, text: text.endswith(label)  #772 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #772 (line in Coconut source)


@_coconut_tco  #775 (line in Coconut source)
def byLabelExact(label: str, value: str) -> RequestBuilder[Unit]:  #775 (line in Coconut source)
    """
    byLabelExact :: Text -> Text -> RequestBuilder site ()
    -- the value of the field with this label (whatever whitespace is around it),
    --  in the last page
    """  #780 (line in Coconut source)
    return _coconut_tail_call_of(_by_label)(_IS, label, value)  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byLabelExact)  #775 (line in Coconut source)


@_coconut_tco  #784 (line in Coconut source)
def byLabelContain(label: str, value: str) -> RequestBuilder[Unit]:  #784 (line in Coconut source)
    """
    byLabelContain :: Text -> Text -> RequestBuilder site ()
    -- the value of the only field whose label has this in it
    """  #788 (line in Coconut source)
    return _coconut_tail_call_of(_by_label)(_IN, label, value)  #789 (line in Coconut source)


#: byLabel :: Text -> Text -> RequestBuilder site ()
#: -- byLabelContain (byLabelExact is usually better)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(byLabelContain)  #784 (line in Coconut source)


byLabel = byLabelContain  #794 (line in Coconut source)


@_coconut_tco  #797 (line in Coconut source)
def byLabelPrefix(label: str, value: str) -> RequestBuilder[Unit]:  #797 (line in Coconut source)
    """
    byLabelPrefix :: Text -> Text -> RequestBuilder site ()
    """  #800 (line in Coconut source)
    return _coconut_tail_call_of(_by_label)(_PREFIX, label, value)  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byLabelPrefix)  #797 (line in Coconut source)


@_coconut_tco  #804 (line in Coconut source)
def byLabelSuffix(label: str, value: str) -> RequestBuilder[Unit]:  #804 (line in Coconut source)
    """
    byLabelSuffix :: Text -> Text -> RequestBuilder site ()
    """  #807 (line in Coconut source)
    return _coconut_tail_call_of(_by_label)(_SUFFIX, label, value)  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byLabelSuffix)  #804 (line in Coconut source)


@_coconut_tco  #811 (line in Coconut source)
def bySelectorLabelContain(  #811 (line in Coconut source)
    selector: Query,  #812 (line in Coconut source)
    label: str,  #813 (line in Coconut source)
    value: str  #814 (line in Coconut source)
    ) -> RequestBuilder[Unit]:  #815 (line in Coconut source)
    """
    bySelectorLabelContain :: Text -> Text -> Text -> RequestBuilder site ()
    -- byLabelContain, in only the part of the page that a CSS selector matches
    """  #819 (line in Coconut source)
    return _coconut_tail_call_of(_query(selector).__bind__)(lambda found: _in_part(selector, label, value, found))  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bySelectorLabelContain)  #811 (line in Coconut source)


if TYPE_CHECKING:  #823 (line in Coconut source)
    @_coconut_tco  #823 (line in Coconut source)
    def _in_part(selector: Query, label: str, value: str, found: _coconut.typing.Sequence[str]) -> RequestBuilder[Unit]:  #823 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #830 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 1:  #830 (line in Coconut source)
            html = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #830 (line in Coconut source)
            return either(  #830 (line in Coconut source)
                _fail,  #831 (line in Coconut source)
                lambda name: addPostParam(name, value),  #832 (line in Coconut source)
                _from_label("name", _IN, label, html.encode()))  #833 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #835 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 0:  #835 (line in Coconut source)
            return _fail("No fragments match selector " + selector)  #835 (line in Coconut source)
        return _fail("Multiple fragments match selector " + selector)  #836 (line in Coconut source)


else:  #823 (line in Coconut source)
    @_coconut_tco  #823 (line in Coconut source)
    @_coconut_match_params('4 selector, label, value, found', {"selector": 'Query', "label": 'str', "value": 'str', "found": '_coconut.typing.Sequence[str]', "return": 'RequestBuilder[Unit]'})  #823 (line in Coconut source)
    def _in_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #823 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #823 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #823 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #823 (line in Coconut source)
        if not _coconut_match_check_2:  #830 (line in Coconut source)
            if not TYPE_CHECKING:  #830 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[3]) if (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 4 else -1  #830 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #830 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("label" not in _coconut_match_kwargs) and ("value" not in _coconut_match_kwargs):  #830 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut_match_args[1]  #830 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_args[2]  #830 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[3]  #830 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 1):  #830 (line in Coconut source)
                        _coconut_match_set_name_html = _coconut_match_temp_5[0]  #830 (line in Coconut source)
                        if not _coconut_match_kwargs:  #830 (line in Coconut source)
                            _coconut_match_check_2 = True  #830 (line in Coconut source)
                if _coconut_match_check_2:  #830 (line in Coconut source)
                    label = _coconut_match_set_name_label  #830 (line in Coconut source)
                    value = _coconut_match_set_name_value  #830 (line in Coconut source)
                    html = _coconut_match_set_name_html  #830 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #830 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, label, value, [html])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #830 (line in Coconut source)

                    return _coconut_tail_call_of(either)(  #830 (line in Coconut source)
                        _fail,  #831 (line in Coconut source)
                        lambda name: addPostParam(name, value),  #832 (line in Coconut source)
                        _from_label("name", _IN, label, html.encode()))  #833 (line in Coconut source)

        if not _coconut_match_check_2:  #835 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #835 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("selector" not in _coconut_match_kwargs):  #835 (line in Coconut source)
                    _coconut_match_set_name_selector = _coconut_match_args[0]  #835 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3]  #835 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #835 (line in Coconut source)
                        if not _coconut_match_kwargs:  #835 (line in Coconut source)
                            _coconut_match_check_2 = True  #835 (line in Coconut source)
                if _coconut_match_check_2:  #835 (line in Coconut source)
                    selector = _coconut_match_set_name_selector  #835 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #835 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(selector, _, _, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #835 (line in Coconut source)

                    return _coconut_tail_call_of(_fail)("No fragments match selector " + selector)  #835 (line in Coconut source)

        if not _coconut_match_check_2:  #836 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("selector" not in _coconut_match_kwargs):  #836 (line in Coconut source)
                _coconut_match_set_name_selector = _coconut_match_args[0]  #836 (line in Coconut source)
                if not _coconut_match_kwargs:  #836 (line in Coconut source)
                    _coconut_match_check_2 = True  #836 (line in Coconut source)
            if _coconut_match_check_2:  #836 (line in Coconut source)
                selector = _coconut_match_set_name_selector  #836 (line in Coconut source)

                return _coconut_tail_call_of(_fail)("Multiple fragments match selector " + selector)  #836 (line in Coconut source)



        if _coconut_match_check_2 is False:  #823 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_part', _coconut_match_args, _coconut_match_kwargs)  #823 (line in Coconut source)




@do  #839 (line in Coconut source)
@_coconut_lazy_annotated  #840 (line in Coconut source)
async def _file_by_label(  #840 (line in Coconut source)
    match_: _Match,  #841 (line in Coconut source)
    label: str,  #842 (line in Coconut source)
    path: str,  #843 (line in Coconut source)
    mime: str  #844 (line in Coconut source)
    ) -> RequestBuilder[Unit]:  #845 (line in Coconut source)
    """fileByLabelWithMatch"""  #846 (line in Coconut source)
    return addFile(await _found_by_label("name", match_, label), path, mime)  #847 (line in Coconut source)



@_coconut_tco  #850 (line in Coconut source)
def fileByLabelExact(label: str, path: str, mime: str) -> RequestBuilder[Unit]:  #850 (line in Coconut source)
    """
    fileByLabelExact :: Text -> FilePath -> Text -> RequestBuilder site ()
    """  #853 (line in Coconut source)
    return _coconut_tail_call_of(_file_by_label)(_IS, label, path, mime)  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileByLabelExact)  #850 (line in Coconut source)


@_coconut_tco  #857 (line in Coconut source)
def fileByLabelContain(label: str, path: str, mime: str) -> RequestBuilder[Unit]:  #857 (line in Coconut source)
    """
    fileByLabelContain :: Text -> FilePath -> Text -> RequestBuilder site ()
    """  #860 (line in Coconut source)
    return _coconut_tail_call_of(_file_by_label)(_IN, label, path, mime)  #861 (line in Coconut source)


#: fileByLabel :: Text -> FilePath -> Text -> RequestBuilder site ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileByLabelContain)  #857 (line in Coconut source)


fileByLabel = fileByLabelContain  #865 (line in Coconut source)


@_coconut_tco  #868 (line in Coconut source)
def fileByLabelPrefix(label: str, path: str, mime: str) -> RequestBuilder[Unit]:  #868 (line in Coconut source)
    """
    fileByLabelPrefix :: Text -> FilePath -> Text -> RequestBuilder site ()
    """  #871 (line in Coconut source)
    return _coconut_tail_call_of(_file_by_label)(_PREFIX, label, path, mime)  #872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileByLabelPrefix)  #868 (line in Coconut source)


@_coconut_tco  #875 (line in Coconut source)
def fileByLabelSuffix(label: str, path: str, mime: str) -> RequestBuilder[Unit]:  #875 (line in Coconut source)
    """
    fileByLabelSuffix :: Text -> FilePath -> Text -> RequestBuilder site ()
    """  #878 (line in Coconut source)
    return _coconut_tail_call_of(_file_by_label)(_SUFFIX, label, path, mime)  #879 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileByLabelSuffix)  #875 (line in Coconut source)


@do  #882 (line in Coconut source)
@_coconut_lazy_annotated  #883 (line in Coconut source)
async def checkByLabel(label: str) -> RequestBuilder[Unit]:  #883 (line in Coconut source)
    """
    checkByLabel :: Text -> RequestBuilder site ()
    -- checks the checkbox with this label
    """  #887 (line in Coconut source)
    name = await _found_by_label("name", _IS, label)  #888 (line in Coconut source)
    value = await _found_by_label("value", _IS, label)  #889 (line in Coconut source)
    return addPostParam(name, value)  #890 (line in Coconut source)


#: chooseByLabel :: Text -> RequestBuilder site ()
#: -- chooses the radio button with this label

chooseByLabel = checkByLabel  #895 (line in Coconut source)


@do  #898 (line in Coconut source)
@_coconut_lazy_annotated  #899 (line in Coconut source)
async def selectByLabel(label: str, option: str) -> RequestBuilder[Unit]:  #899 (line in Coconut source)
    """
    selectByLabel :: Text -> Text -> RequestBuilder site ()
    -- chooses an option of the list with this label, by what it says
    """  #903 (line in Coconut source)
    name = await _found_by_label("name", _IS, label)  #904 (line in Coconut source)
    return _in_page(lambda html: _choose(label, option, name, [  #905 (line in Coconut source)
        value  #906 (line in Coconut source)
        for select in _all_within(parseHTML(html), "select")  #907 (line in Coconut source)
        for chosen in attributeIs("name", name)(select)  #908 (line in Coconut source)
        for c in _all_within(chosen, "option")  #909 (line in Coconut source)
        if _text_in(c) == option  #910 (line in Coconut source)
        for value in attribute("value")(c)]))  #911 (line in Coconut source)



if TYPE_CHECKING:  #915 (line in Coconut source)
    @_coconut_tco  #915 (line in Coconut source)
    def _choose(label: str, option: str, name: str, values: _coconut.typing.Sequence[str]) -> RequestBuilder[Unit]:  #915 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #922 (line in Coconut source)
        if _coconut.isinstance(values, _coconut.abc.Sequence) and not _coconut.isinstance(values, (_coconut.str, _coconut.bytes)) and _coconut.len(values) == 1:  #922 (line in Coconut source)
            value = values[0]  # pyright: ignore[reportGeneralTypeIssues]  #922 (line in Coconut source)
            return addPostParam(name, value)  #922 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #923 (line in Coconut source)
        if _coconut.isinstance(values, _coconut.abc.Sequence) and not _coconut.isinstance(values, (_coconut.str, _coconut.bytes)) and _coconut.len(values) == 0:  #923 (line in Coconut source)
            return _fail(  #923 (line in Coconut source)
                f"selectByLabel: option '{option}' not found in select '{label}'")  #924 (line in Coconut source)
        return _fail(  #926 (line in Coconut source)
            f"selectByLabel: too many options '{option}' found in select '{label}'")  #927 (line in Coconut source)


else:  #915 (line in Coconut source)
    @_coconut_tco  #915 (line in Coconut source)
    @_coconut_match_params('4 label, option, name, values', {"label": 'str', "option": 'str', "name": 'str', "values": '_coconut.typing.Sequence[str]', "return": 'RequestBuilder[Unit]'})  #915 (line in Coconut source)
    def _choose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #915 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #915 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #915 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #915 (line in Coconut source)
        if not _coconut_match_check_3:  #922 (line in Coconut source)
            if not TYPE_CHECKING:  #922 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[3]) if (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 4 else -1  #922 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 1:  #922 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("name" not in _coconut_match_kwargs):  #922 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[2]  #922 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[3]  #922 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 1):  #922 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_7[0]  #922 (line in Coconut source)
                        if not _coconut_match_kwargs:  #922 (line in Coconut source)
                            _coconut_match_check_3 = True  #922 (line in Coconut source)
                if _coconut_match_check_3:  #922 (line in Coconut source)
                    name = _coconut_match_set_name_name  #922 (line in Coconut source)
                    value = _coconut_match_set_name_value  #922 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #922 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, name, [value])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #922 (line in Coconut source)

                    return _coconut_tail_call_of(addPostParam)(name, value)  #922 (line in Coconut source)

        if not _coconut_match_check_3:  #923 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 0:  #923 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("label" not in _coconut_match_kwargs) and ("option" not in _coconut_match_kwargs):  #923 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut_match_args[0]  #923 (line in Coconut source)
                    _coconut_match_set_name_option = _coconut_match_args[1]  #923 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[3]  #923 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 0):  #923 (line in Coconut source)
                        if not _coconut_match_kwargs:  #923 (line in Coconut source)
                            _coconut_match_check_3 = True  #923 (line in Coconut source)
                if _coconut_match_check_3:  #923 (line in Coconut source)
                    label = _coconut_match_set_name_label  #923 (line in Coconut source)
                    option = _coconut_match_set_name_option  #923 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #923 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(label, option, _, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #923 (line in Coconut source)

                    return _coconut_tail_call_of(_fail)(  #923 (line in Coconut source)
                        f"selectByLabel: option '{option}' not found in select '{label}'")  #924 (line in Coconut source)

        if not _coconut_match_check_3:  #926 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("label" not in _coconut_match_kwargs) and ("option" not in _coconut_match_kwargs):  #926 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_args[0]  #926 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_args[1]  #926 (line in Coconut source)
                if not _coconut_match_kwargs:  #926 (line in Coconut source)
                    _coconut_match_check_3 = True  #926 (line in Coconut source)
            if _coconut_match_check_3:  #926 (line in Coconut source)
                label = _coconut_match_set_name_label  #926 (line in Coconut source)
                option = _coconut_match_set_name_option  #926 (line in Coconut source)

                return _coconut_tail_call_of(_fail)(  #926 (line in Coconut source)
                    f"selectByLabel: too many options '{option}' found in select '{label}'")  #927 (line in Coconut source)



        if _coconut_match_check_3 is False:  #915 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _choose', _coconut_match_args, _coconut_match_kwargs)  #915 (line in Coconut source)




@_coconut_tco  #931 (line in Coconut source)
def addToken_(scope: Query) -> RequestBuilder[Unit]:  #931 (line in Coconut source)
    """
    addToken_ :: Query -> RequestBuilder site ()
    -- the token of the last page's form (see runFormPost), which is somewhere
    --  in what a CSS selector matches
    """  #936 (line in Coconut source)
    return _coconut_tail_call_of(_in_page)(lambda html: either(  #937 (line in Coconut source)
        lambda err: _fail(f"{scope} did not parse: {err}"),  #938 (line in Coconut source)
        _with_token,  #939 (line in Coconut source)
        findAttributeBySelector(  #940 (line in Coconut source)
            html, scope + " input[name=_token][type=hidden][value]", "value")))  #941 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addToken_)  #931 (line in Coconut source)


if TYPE_CHECKING:  #946 (line in Coconut source)
    @_coconut_tco  #946 (line in Coconut source)
    def _with_token(found: _coconut.typing.Sequence[_coconut.typing.Sequence[str]]) -> RequestBuilder[Unit]:  #946 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #948 (line in Coconut source)
        _coconut_case_item_0 = found  #948 (line in Coconut source)
        if _coconut.bool():  #948 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #948 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 1  #948 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #948 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #948 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #948 (line in Coconut source)
            token = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #948 (line in Coconut source)
            return addPostParam("_token", token)  #948 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #949 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 0:  #949 (line in Coconut source)
            return _fail("No CSRF token found in the current page")  #949 (line in Coconut source)
        return _fail("More than one CSRF token found in the page")  #950 (line in Coconut source)


#: addToken :: RequestBuilder site ()
else:  #946 (line in Coconut source)
    @_coconut_tco  #946 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": '_coconut.typing.Sequence[_coconut.typing.Sequence[str]]', "return": 'RequestBuilder[Unit]'})  #946 (line in Coconut source)
    def _with_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #946 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #946 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #946 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #946 (line in Coconut source)
        if not _coconut_match_check_4:  #948 (line in Coconut source)
            if _coconut_match_args_len == 1:  #948 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #948 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 1):  #948 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9[0]  #948 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_10) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0)):  #948 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut.list(_coconut_match_temp_10) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_10) is not _coconut.list else _coconut_match_temp_10  #948 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_11) >= 1:  #948 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_11[0]  #948 (line in Coconut source)
                            if not _coconut_match_kwargs:  #948 (line in Coconut source)
                                _coconut_match_check_4 = True  #948 (line in Coconut source)
            if _coconut_match_check_4:  #948 (line in Coconut source)
                token = _coconut_match_set_name_token  #948 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types))):  #948 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([[token, *_]])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #948 (line in Coconut source)

                return _coconut_tail_call_of(addPostParam)("_token", token)  #948 (line in Coconut source)

        if not _coconut_match_check_4:  #949 (line in Coconut source)
            if _coconut_match_args_len == 1:  #949 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #949 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 0):  #949 (line in Coconut source)
                    if not _coconut_match_kwargs:  #949 (line in Coconut source)
                        _coconut_match_check_4 = True  #949 (line in Coconut source)
            if _coconut_match_check_4:  #949 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #949 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #949 (line in Coconut source)

                return _coconut_tail_call_of(_fail)("No CSRF token found in the current page")  #949 (line in Coconut source)

        if not _coconut_match_check_4:  #950 (line in Coconut source)
            if _coconut_match_args_len == 1:  #950 (line in Coconut source)
                if not _coconut_match_kwargs:  #950 (line in Coconut source)
                    _coconut_match_check_4 = True  #950 (line in Coconut source)
            if _coconut_match_check_4:  #950 (line in Coconut source)

                return _coconut_tail_call_of(_fail)("More than one CSRF token found in the page")  #950 (line in Coconut source)




        if _coconut_match_check_4 is False:  #946 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_token', _coconut_match_args, _coconut_match_kwargs)  #946 (line in Coconut source)




addToken: RequestBuilder[Unit] = addToken_("")  #954 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #954 (line in Coconut source)


#: getRequestCookies :: RequestBuilder site Cookies
#: -- what the last response set
getRequestCookies: RequestBuilder[Cookies] = _with_response(  #959 (line in Coconut source)
    " The cookies can't be looked up.",  #960 (line in Coconut source)
    lambda response: SIO.__pure__(_cookies_of(response)))  #961 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #959 (line in Coconut source)


def _cookies_of(response: SResponse) -> Cookies:  #965 (line in Coconut source)
    return _coconut_frozendict({cookie.setCookieName: cookie  #966 (line in Coconut source)
        for name, value in response.simpleHeaders  #967 (line in Coconut source)
        if name == mk(b"Set-Cookie")  #968 (line in Coconut source)
        for cookie in [parseSetCookie(value),]})  #969 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cookies_of)  #965 (line in Coconut source)


@_coconut_tco  #973 (line in Coconut source)
def addTokenFromCookieNamedToHeaderNamed(  #973 (line in Coconut source)
    cookie_name: bytes,  #974 (line in Coconut source)
    header_name: _coconut.typing.Union[CI[bytes], str]  #975 (line in Coconut source)
    ) -> RequestBuilder[Unit]:  #976 (line in Coconut source)
    """
    addTokenFromCookieNamedToHeaderNamed :: ByteString -> CI ByteString -> RequestBuilder site ()
    """  #979 (line in Coconut source)
    return _coconut_tail_call_of(getRequestCookies.__bind__)(lambda cookies: (  #980 (line in Coconut source)
        addRequestHeader(  #981 (line in Coconut source)
            (_header_name(header_name), cookies[cookie_name].setCookieValue))  #982 (line in Coconut source)
        if cookie_name in cookies  #984 (line in Coconut source)
        else _fail(  #985 (line in Coconut source)
            "addTokenFromCookieNamedToHeaderNamed failed to lookup CSRF cookie with"  #986 (line in Coconut source)
            + f" name: {show(cookie_name)}. Cookies were: {show(list(cookies))}")))  #987 (line in Coconut source)


#: addTokenFromCookie :: RequestBuilder site ()
#: -- the token from the cookie of defaultCsrfMiddleware
if not TYPE_CHECKING: _coconut_lazy_annotate_def(addTokenFromCookieNamedToHeaderNamed)  #973 (line in Coconut source)


addTokenFromCookie: RequestBuilder[Unit] = addTokenFromCookieNamedToHeaderNamed(  #994 (line in Coconut source)
    defaultCsrfCookieName, defaultCsrfHeaderName)  #995 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #994 (line in Coconut source)


# Requests:


@do  #1002 (line in Coconut source)
@_coconut_lazy_annotated  #1003 (line in Coconut source)
async def request(*builders: RequestBuilder[T.Any]) -> YesodExample[Unit]:  #1003 (line in Coconut source)
    """
    request :: RequestBuilder site () -> YesodExample site ()
    -- sends what a RequestBuilder makes, or several, one after another
    """  #1007 (line in Coconut source)
    state = await getSIO  #1008 (line in Coconut source)
    rbd = await liftIO(execSIO(do_(*builders), RequestBuilderData(  #1009 (line in Coconut source)
        rbdSite=state.yedSite,  #1010 (line in Coconut source)
        rbdResponse=state.yedResponse)))  #1011 (line in Coconut source)
    now = await liftIO(getCurrentTime)  #1013 (line in Coconut source)
    cookies = _coconut_frozendict({name: cookie  #1014 (line in Coconut source)
        for name, cookie in state.yedCookies.items()  #1016 (line in Coconut source)
        if not any((t <= now for t in cookie.setCookieExpires.__toList__()))})  #1017 (line in Coconut source)
    response = await liftIO(runSession(srequest(_made(rbd, cookies)), state.yedApp))  #1019 (line in Coconut source)
    return putSIO(state._replace(  #1020 (line in Coconut source)
        yedCookies=_coconut_frozendict({**cookies, **_cookies_of(response)}), yedResponse=Just(response)))  #1021 (line in Coconut source)



@_coconut_tco  #1025 (line in Coconut source)
def _made(rbd: RequestBuilderData, cookies: Cookies) -> SRequest:  #1025 (line in Coconut source)
    _coconut_where_path_0 = (  #1041 (line in Coconut source)
        toLazyByteString(_HTTP.encodePathSegments(rbd.rbdPath))  #1042 (line in Coconut source)
        if rbd.rbdPath  #1043 (line in Coconut source)
        else b"/")  #1044 (line in Coconut source)
    _coconut_where_sent_0 = [  #1046 (line in Coconut source)
        (cookie.setCookieName, cookie.setCookieValue)  #1047 (line in Coconut source)
        for cookie in cookies.values()  #1048 (line in Coconut source)
        if all(map(_coconut_where_path_0.startswith, cookie.setCookiePath.__toList__()))]  #1049 (line in Coconut source)
    _coconut_where_kind_0, _coconut_where_body_0 = _encoded(rbd.rbdPostData)  #1051 (line in Coconut source)


    return _coconut_tail_call_of(SRequest)(  #1026 (line in Coconut source)
        setPath(  #1027 (line in Coconut source)
            defaultRequest._replace(  #1028 (line in Coconut source)
                requestMethod=rbd.rbdMethod,  #1029 (line in Coconut source)
                httpVersion=http11,  #1030 (line in Coconut source)
                requestHeaders=[  #1031 (line in Coconut source)
                    *([(mk(b"Cookie"), renderCookiesBS(_coconut_where_sent_0)),] if _coconut_where_sent_0 else []),  #1032 (line in Coconut source)
                    *([(mk(b"Content-Type"), _coconut_where_kind_0),] if _coconut_where_kind_0 else []),  #1033 (line in Coconut source)
                    *rbd.rbdHeaders]),  #1034 (line in Coconut source)
            _coconut_where_path_0 + _HTTP.renderQuery(True, rbd.rbdGets)), _coconut_where_body_0)  #1037 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #1025 (line in Coconut source)


_BOUNDARY = b"*******noneedtomakethisrandom"  #1054 (line in Coconut source)


if TYPE_CHECKING:  #1057 (line in Coconut source)
    def _encoded(post_data: _PostData) -> (_coconut.typing.Tuple[bytes, bytes]):  #1057 (line in Coconut source)
        """What to send, and its type, if it has one of its own."""  #1057 (line in Coconut source)

        if _coconut.isinstance(post_data, bytes):  #1060 (line in Coconut source)
            _coconut_case_post_data_1 = post_data  #1060 (line in Coconut source)
            return (b"", _coconut_case_post_data_1)  #1060 (line in Coconut source)
        if any(((_coconut.isinstance)(part, ReqFilePart) for part in post_data)):  #1061 (line in Coconut source)
            _coconut_case_parts_0 = post_data  #1062 (line in Coconut source)
            return (b"multipart/form-data; boundary=" + _BOUNDARY,  #1062 (line in Coconut source)
                b"".join(  #1063 (line in Coconut source)
                    (b"--" + _BOUNDARY + b"\r\nContent-Disposition: form-data; " + _part(part)  #1064 (line in Coconut source)
                    + b"\r\n"  #1065 (line in Coconut source)
                    for part in T.cast(T.Any, _coconut_case_parts_0))  #1066 (line in Coconut source)
                ) + b"--" + _BOUNDARY + b"--\r\n")  #1067 (line in Coconut source)
        _coconut_case_parts_1 = post_data  #1069 (line in Coconut source)
        return (  #1069 (line in Coconut source)
            b"application/x-www-form-urlencoded" if _coconut_case_parts_1 else b"",  #1070 (line in Coconut source)
            _HTTP.renderSimpleQuery(False, [  #1071 (line in Coconut source)
                (part.partName.encode(), part.partValue.encode())  #1072 (line in Coconut source)
                for part in T.cast(T.Any, _coconut_case_parts_1)]))  #1073 (line in Coconut source)


else:  #1057 (line in Coconut source)
    @_coconut_match_params('0 post_data', {"post_data": '_PostData', "return": '(_coconut.typing.Tuple[bytes, bytes])'})  #1057 (line in Coconut source)
    def _encoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1057 (line in Coconut source)
        """What to send, and its type, if it has one of its own."""  #1057 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #1057 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1057 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1057 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1057 (line in Coconut source)
        if not _coconut_match_check_5:  #1060 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1060 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("post_data" in _coconut_match_kwargs)):  #1060 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("post_data")  #1060 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_13, bytes):  #1060 (line in Coconut source)
                    _coconut_match_set_name_post_data = _coconut_match_temp_13  #1060 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1060 (line in Coconut source)
                        _coconut_match_check_5 = True  #1060 (line in Coconut source)
            if _coconut_match_check_5:  #1060 (line in Coconut source)
                post_data = _coconut_match_set_name_post_data  #1060 (line in Coconut source)

                return (b"", post_data)  #1060 (line in Coconut source)

        if not _coconut_match_check_5:  #1061 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1061 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("parts" in _coconut_match_kwargs)):  #1061 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("parts")  #1061 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_14  #1061 (line in Coconut source)
                if not _coconut_match_kwargs:  #1061 (line in Coconut source)
                    _coconut_match_check_5 = True  #1061 (line in Coconut source)
            if _coconut_match_check_5:  #1061 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #1061 (line in Coconut source)
                if any(((_coconut.isinstance)(part, ReqFilePart) for part in parts)):  #1061 (line in Coconut source)

                    return (b"multipart/form-data; boundary=" + _BOUNDARY,  #1062 (line in Coconut source)
                        b"".join(  #1063 (line in Coconut source)
                            (b"--" + _BOUNDARY + b"\r\nContent-Disposition: form-data; " + _part(part)  #1064 (line in Coconut source)
                            + b"\r\n"  #1065 (line in Coconut source)
                            for part in T.cast(T.Any, parts))  #1066 (line in Coconut source)
                        ) + b"--" + _BOUNDARY + b"--\r\n")  #1067 (line in Coconut source)
                else:  #1061 (line in Coconut source)
                    _coconut_match_check_5 = False  #1061 (line in Coconut source)

        if not _coconut_match_check_5:  #1069 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1069 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("parts" in _coconut_match_kwargs)):  #1069 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("parts")  #1069 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_15  #1069 (line in Coconut source)
                if not _coconut_match_kwargs:  #1069 (line in Coconut source)
                    _coconut_match_check_5 = True  #1069 (line in Coconut source)
            if _coconut_match_check_5:  #1069 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #1069 (line in Coconut source)

                return (b"application/x-www-form-urlencoded" if parts else b"",  #1070 (line in Coconut source)
                    _HTTP.renderSimpleQuery(False, [  #1071 (line in Coconut source)
                        (part.partName.encode(), part.partValue.encode())  #1072 (line in Coconut source)
                        for part in T.cast(T.Any, parts)]))  #1073 (line in Coconut source)



        if _coconut_match_check_5 is False:  #1057 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _encoded', _coconut_match_args, _coconut_match_kwargs)  #1057 (line in Coconut source)




if TYPE_CHECKING:  #1078 (line in Coconut source)
    def _part(part: RequestPart) -> bytes:  #1078 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #1078 (line in Coconut source)
            if _coconut.isinstance(part, ReqKvPart) or _coconut.isinstance(part, ReqFilePart):  #1078 (line in Coconut source)
                pass  #1078 (line in Coconut source)
            else:  #1078 (line in Coconut source)
                _coconut.match_must_be_total(part)  #1078 (line in Coconut source)
        if _coconut.isinstance(part, ReqKvPart):  #1080 (line in Coconut source)
            _coconut_case_name_2 = part.partName  #1080 (line in Coconut source)
            value = part.partValue  #1080 (line in Coconut source)
            return f'name="{_coconut_case_name_2}"\r\n\r\n{value}'.encode()  #1080 (line in Coconut source)
        if _coconut.isinstance(part, ReqFilePart):  #1081 (line in Coconut source)
            _coconut_case_name_3 = part.partName  #1081 (line in Coconut source)
            path = part.partPath  #1081 (line in Coconut source)
            contents = part.partBytes  #1081 (line in Coconut source)
            mime = part.partMime  #1081 (line in Coconut source)
            return (f'name="{_coconut_case_name_3}"; filename="{path}"\r\nContent-Type: {mime}\r\n\r\n'.encode()  #1082 (line in Coconut source)
                + contents)  #1083 (line in Coconut source)


        raise _coconut.NotImplementedError  #1078 (line in Coconut source)
else:  #1078 (line in Coconut source)
    @_coconut_match_params('1 part', {"part": 'RequestPart', "return": 'bytes'})  #1078 (line in Coconut source)
    def _part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1078 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #1078 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1078 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1078 (line in Coconut source)
        if not _coconut_match_check_6:  #1080 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1080 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #1080 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, ReqKvPart):  #1080 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is ReqKvPart and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, ReqKvPart, 'ReqKvPart', 2)  #1080 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #1080 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_17[0]  #1080 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_17[1]  #1080 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1080 (line in Coconut source)
                            _coconut_match_check_6 = True  #1080 (line in Coconut source)
            if _coconut_match_check_6:  #1080 (line in Coconut source)
                name = _coconut_match_set_name_name  #1080 (line in Coconut source)
                value = _coconut_match_set_name_value  #1080 (line in Coconut source)

                return f'name="{name}"\r\n\r\n{value}'.encode()  #1080 (line in Coconut source)

        if not _coconut_match_check_6:  #1081 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1081 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #1081 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, ReqFilePart):  #1081 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is ReqFilePart and _coconut.len(_coconut_match_temp_18) == 4 else _coconut_match_data_fields(_coconut_match_temp_18, ReqFilePart, 'ReqFilePart', 4)  #1081 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #1081 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_19[0]  #1081 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_19[1]  #1081 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_19[2]  #1081 (line in Coconut source)
                        _coconut_match_set_name_mime = _coconut_match_temp_19[3]  #1081 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1081 (line in Coconut source)
                            _coconut_match_check_6 = True  #1081 (line in Coconut source)
            if _coconut_match_check_6:  #1081 (line in Coconut source)
                name = _coconut_match_set_name_name  #1081 (line in Coconut source)
                path = _coconut_match_set_name_path  #1081 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #1081 (line in Coconut source)
                mime = _coconut_match_set_name_mime  #1081 (line in Coconut source)

                return (f'name="{name}"; filename="{path}"\r\nContent-Type: {mime}\r\n\r\n'.encode()  #1082 (line in Coconut source)
                    + contents)  #1083 (line in Coconut source)



        if _coconut_match_check_6 is False:  #1078 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _part', _coconut_match_args, _coconut_match_kwargs)  #1078 (line in Coconut source)




@_coconut_tco  #1087 (line in Coconut source)
def performMethod(method: bytes, url: T.Any) -> YesodExample[Unit]:  #1087 (line in Coconut source)
    """
    performMethod :: (Yesod site, RedirectUrl site url) => ByteString -> url -> YesodExample site ()
    """  #1090 (line in Coconut source)
    return _coconut_tail_call_of(request)(setMethod(method), setUrl(url))  #1091 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performMethod)  #1087 (line in Coconut source)


@_coconut_tco  #1094 (line in Coconut source)
def get(url: T.Any) -> YesodExample[Unit]:  #1094 (line in Coconut source)
    """
    get :: (Yesod site, RedirectUrl site url) => url -> YesodExample site ()
    """  #1097 (line in Coconut source)
    return _coconut_tail_call_of(performMethod)(b"GET", url)  #1098 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #1094 (line in Coconut source)


@_coconut_tco  #1101 (line in Coconut source)
def post(url: T.Any) -> YesodExample[Unit]:  #1101 (line in Coconut source)
    """
    post :: (Yesod site, RedirectUrl site url) => url -> YesodExample site ()
    """  #1104 (line in Coconut source)
    return _coconut_tail_call_of(performMethod)(b"POST", url)  #1105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(post)  #1101 (line in Coconut source)


@_coconut_tco  #1108 (line in Coconut source)
def postBody(url: T.Any, body: bytes) -> YesodExample[Unit]:  #1108 (line in Coconut source)
    """
    postBody :: (Yesod site, RedirectUrl site url) => url -> ByteString -> YesodExample site ()
    """  #1111 (line in Coconut source)
    return _coconut_tail_call_of(request)(setMethod(b"POST"), setUrl(url), setRequestBody(body))  #1112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postBody)  #1108 (line in Coconut source)


@_coconut_tco  #1115 (line in Coconut source)
def clickOn(query: Query) -> YesodExample[Unit]:  #1115 (line in Coconut source)
    """
    clickOn :: Yesod site => Query -> YesodExample site ()
    -- goes to where the only link that a CSS selector matches leads
    """  #1119 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(lambda response: either(  #1120 (line in Coconut source)
        lambda err: _fail(f"{query} did not parse: {err}"),  #1121 (line in Coconut source)
        _click,  #1122 (line in Coconut source)
        findAttributeBySelector(response.simpleBody, query, "href")))  #1123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clickOn)  #1115 (line in Coconut source)


if TYPE_CHECKING:  #1127 (line in Coconut source)
    @_coconut_tco  #1127 (line in Coconut source)
    def _click(found: _coconut.typing.Sequence[_coconut.typing.Sequence[str]]) -> YesodExample[Unit]:  #1127 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #1129 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 1 and _coconut.bool():  #1129 (line in Coconut source)
            _coconut_case_item_2 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #1129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #1129 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #1129 (line in Coconut source)
            url = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #1129 (line in Coconut source)
            return get(url)  #1129 (line in Coconut source)
        return _fail("Expected exactly one match for clickOn: got " + show(found))  #1130 (line in Coconut source)


else:  #1127 (line in Coconut source)
    @_coconut_tco  #1127 (line in Coconut source)
    @_coconut_match_params('0 found', {"found": '_coconut.typing.Sequence[_coconut.typing.Sequence[str]]', "return": 'YesodExample[Unit]'})  #1127 (line in Coconut source)
    def _click(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1127 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #1127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1127 (line in Coconut source)
        if not _coconut_match_check_7:  #1129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1129 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #1129 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 1):  #1129 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20[0]  #1129 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 1):  #1129 (line in Coconut source)
                        _coconut_match_set_name_url = _coconut_match_temp_21[0]  #1129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1129 (line in Coconut source)
                            _coconut_match_check_7 = True  #1129 (line in Coconut source)
            if _coconut_match_check_7:  #1129 (line in Coconut source)
                url = _coconut_match_set_name_url  #1129 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #1129 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([[url]])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1129 (line in Coconut source)

                return _coconut_tail_call_of(get)(url)  #1129 (line in Coconut source)

        if not _coconut_match_check_7:  #1130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #1130 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #1130 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_22  #1130 (line in Coconut source)
                if not _coconut_match_kwargs:  #1130 (line in Coconut source)
                    _coconut_match_check_7 = True  #1130 (line in Coconut source)
            if _coconut_match_check_7:  #1130 (line in Coconut source)
                found = _coconut_match_set_name_found  #1130 (line in Coconut source)

                return _coconut_tail_call_of(_fail)("Expected exactly one match for clickOn: got " + show(found))  #1130 (line in Coconut source)



        if _coconut_match_check_7 is False:  #1127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _click', _coconut_match_args, _coconut_match_kwargs)  #1127 (line in Coconut source)




_REDIRECTS = {301, 302, 303, 307, 308}  #1133 (line in Coconut source)


@do  #1136 (line in Coconut source)
@_coconut_lazy_annotated  #1137 (line in Coconut source)
async def _follow() -> YesodExample[Either[str, str]]:  #1137 (line in Coconut source)
    response = await getResponse  #1138 (line in Coconut source)
    url = _redirect_of(response)  #1139 (line in Coconut source)
    await (get(url.x) if (isinstance)(url, Right) else SIO.__pure__(()))  #1140 (line in Coconut source)
    return SIO.__pure__(url)  #1141 (line in Coconut source)


#: followRedirect :: Yesod site => YesodExample site (Either Text Text)
#: -- goes to where the last response says to, and gives that, or else what's
#: --  wrong

followRedirect = _follow()  #1147 (line in Coconut source)


if TYPE_CHECKING:  #1150 (line in Coconut source)
    @_coconut_tco  #1150 (line in Coconut source)
    def _redirect_of(response: Maybe[SResponse]) -> Either[str, str]:  #1150 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #1150 (line in Coconut source)
            if _coconut.isinstance(response, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(response, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #1150 (line in Coconut source)
                pass  #1150 (line in Coconut source)
            else:  #1150 (line in Coconut source)
                _coconut.match_must_be_total(response)  #1150 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1152 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1155 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1157 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1152 (line in Coconut source)
        if _coconut.is_instance(response, _coconut_case_instance_0):  #1152 (line in Coconut source)
            return Left(  #1152 (line in Coconut source)
                "followRedirect called, but there was no previous response, so no redirect to follow")  #1153 (line in Coconut source)
        if _coconut.isinstance(response, Just):  #1155 (line in Coconut source)
            _coconut_case_response_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(response))[0]  #1155 (line in Coconut source)
            if _coconut_case_response_0.simpleStatus.statusCode not in _REDIRECTS:  #1155 (line in Coconut source)
                return Left("followRedirect called, but previous request was not a redirect")  #1156 (line in Coconut source)
        if _coconut.isinstance(response, Just):  #1157 (line in Coconut source)
            _coconut_case_response_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(response))[0]  #1157 (line in Coconut source)
            return (Left("followRedirect called, but no location header set")  #1158 (line in Coconut source)
                if _header("Location", _coconut_case_response_1) is None  #1159 (line in Coconut source)
                else Right(((b"" if (__coconut_none_coalesce_2__ := _header("Location", _coconut_case_response_1)) is None else __coconut_none_coalesce_2__)).decode()))  #1160 (line in Coconut source)


        raise _coconut.NotImplementedError  #1150 (line in Coconut source)
else:  #1150 (line in Coconut source)
    @_coconut_tco  #1150 (line in Coconut source)
    @_coconut_match_params('1 response', {"response": 'Maybe[SResponse]', "return": 'Either[str, str]'})  #1150 (line in Coconut source)
    def _redirect_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1150 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #1150 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1150 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1150 (line in Coconut source)
        if not TYPE_CHECKING:  #1150 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_sentinel  #1150 (line in Coconut source)
        if not _coconut_match_check_8:  #1152 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1152 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #1152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1152 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1152 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #1152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1152 (line in Coconut source)
                            _coconut_match_check_8 = True  #1152 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #1152 (line in Coconut source)
                        _coconut_match_check_8 = None  #1152 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_24, Nothing, 'Nothing', 0, ())  #1152 (line in Coconut source)
            if _coconut_match_check_8:  #1152 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #1152 (line in Coconut source)
                    "followRedirect called, but there was no previous response, so no redirect to follow")  #1153 (line in Coconut source)

        if not _coconut_match_check_8:  #1155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1155 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #1155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1155 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_26, Just, 'Just', 1)  # type: _coconut_matched_fields  #1155 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #1155 (line in Coconut source)
                        _coconut_match_set_name_response = _coconut_match_temp_23[0]  #1155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1155 (line in Coconut source)
                            _coconut_match_check_8 = True  #1155 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #1155 (line in Coconut source)
                        _coconut_match_check_8 = None  #1155 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_26, Just, 'Just', 1, ())  #1155 (line in Coconut source)
            if _coconut_match_check_8:  #1155 (line in Coconut source)
                response = _coconut_match_set_name_response  #1155 (line in Coconut source)
                if response.simpleStatus.statusCode not in _REDIRECTS:  #1155 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("followRedirect called, but previous request was not a redirect")  #1156 (line in Coconut source)
                else:  #1155 (line in Coconut source)
                    _coconut_match_check_8 = False  #1155 (line in Coconut source)

        if not _coconut_match_check_8:  #1157 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1157 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #1157 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_23 is _coconut_match_temp_27 or _coconut.isinstance(_coconut_match_temp_27, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #1157 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_23 is not _coconut_match_temp_27 else _coconut_match_temp_27  # type: _coconut_matched_fields  #1157 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #1157 (line in Coconut source)
                        _coconut_match_set_name_response = _coconut_match_temp_28[0]  #1157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1157 (line in Coconut source)
                            _coconut_match_check_8 = True  #1157 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #1157 (line in Coconut source)
                        _coconut_match_check_8 = None  #1157 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_27, Just, 'Just', 1, ())  #1157 (line in Coconut source)
            if _coconut_match_check_8:  #1157 (line in Coconut source)
                response = _coconut_match_set_name_response  #1157 (line in Coconut source)

                if _header("Location", response) is None:  #1159 (line in Coconut source)
                    return _coconut_tail_call_of(Left)("followRedirect called, but no location header set")  #1158 (line in Coconut source)
                return _coconut_tail_call_of(Right)(((b"" if (__coconut_none_coalesce_2__ := _header("Location", response)  #1160 (line in Coconut source)
                    ) is None  #1159 (line in Coconut source)
                    else __coconut_none_coalesce_2__)).decode())  #1160 (line in Coconut source)



        if not _coconut_match_check_8:  #1150 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _redirect_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_0)  #1150 (line in Coconut source)




@do  #1164 (line in Coconut source)
@_coconut_lazy_annotated  #1165 (line in Coconut source)
async def _get_location() -> YesodExample[Either[str, T.Any]]:  #1165 (line in Coconut source)
    site = await getTestYesod  #1166 (line in Coconut source)
    response = await getResponse  #1167 (line in Coconut source)
    return SIO.__pure__(_location_of(site, response))  #1168 (line in Coconut source)


#: getLocation :: ParseRoute site => YesodExample site (Either Text (Route site))
#: -- the route that the last response redirects to

getLocation = _get_location()  #1173 (line in Coconut source)


if TYPE_CHECKING:  #1176 (line in Coconut source)
    @_coconut_tco  #1176 (line in Coconut source)
    def _location_of(site: T.Any, response: Maybe[SResponse]) -> Either[str, T.Any]:  #1176 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #1176 (line in Coconut source)
            if _coconut.isinstance(response, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(response, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #1176 (line in Coconut source)
                pass  #1176 (line in Coconut source)
            else:  #1176 (line in Coconut source)
                _coconut.match_must_be_total(response)  #1176 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1178 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1181 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1184 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1178 (line in Coconut source)
        if _coconut.is_instance(response, _coconut_case_instance_1):  #1178 (line in Coconut source)
            return Left(  #1178 (line in Coconut source)
                "getLocation called, but there was no previous response, so no Location header")  #1179 (line in Coconut source)
        if _coconut.isinstance(response, Just):  #1181 (line in Coconut source)
            _coconut_case_response_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(response))[0]  #1181 (line in Coconut source)
            if _header("Location", _coconut_case_response_2) is None:  #1181 (line in Coconut source)
                return Left(  #1181 (line in Coconut source)
                    "getLocation called, but the previous response has no Location header")  #1182 (line in Coconut source)
        if _coconut.isinstance(response, Just):  #1184 (line in Coconut source)
            _coconut_case_response_3 = _coconut_sentinel  #1184 (line in Coconut source)
            path, _, query = (  #1185 (line in Coconut source)
                _re.sub(br"^https?://[^/]*", b"", (b"" if (__coconut_none_coalesce_3__ := _header("Location", _coconut_case_response_3)) is None else __coconut_none_coalesce_3__))  #1186 (line in Coconut source)
                ).partition(b"?")  #1187 (line in Coconut source)
            return _as_either(parseRoute(site.__routeType__, (  #1188 (line in Coconut source)
                _HTTP.decodePathSegments(path), [  #1189 (line in Coconut source)
                    (k, v.x if (isinstance)(v, Just) else "")  #1191 (line in Coconut source)
                    for k, v in _HTTP.parseQueryText(query)])))  #1192 (line in Coconut source)


        raise _coconut.NotImplementedError  #1176 (line in Coconut source)
else:  #1176 (line in Coconut source)
    @_coconut_tco  #1176 (line in Coconut source)
    @_coconut_match_params('2 site, response', {"site": 'T.Any', "response": 'Maybe[SResponse]', "return": 'Either[str, T.Any]'})  #1176 (line in Coconut source)
    def _location_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1176 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #1176 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1176 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1176 (line in Coconut source)
        if not TYPE_CHECKING:  #1176 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_sentinel  #1176 (line in Coconut source)
        if not _coconut_match_check_9:  #1178 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1178 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #1178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1178 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1178 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #1178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1178 (line in Coconut source)
                            _coconut_match_check_9 = True  #1178 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #1178 (line in Coconut source)
                        _coconut_match_check_9 = None  #1178 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_30, Nothing, 'Nothing', 0, ())  #1178 (line in Coconut source)
            if _coconut_match_check_9:  #1178 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #1178 (line in Coconut source)
                    "getLocation called, but there was no previous response, so no Location header")  #1179 (line in Coconut source)

        if not _coconut_match_check_9:  #1181 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1181 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #1181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1181 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_32, Just, 'Just', 1)  # type: _coconut_matched_fields  #1181 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #1181 (line in Coconut source)
                        _coconut_match_set_name_response = _coconut_match_temp_29[0]  #1181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1181 (line in Coconut source)
                            _coconut_match_check_9 = True  #1181 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #1181 (line in Coconut source)
                        _coconut_match_check_9 = None  #1181 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_32, Just, 'Just', 1, ())  #1181 (line in Coconut source)
            if _coconut_match_check_9:  #1181 (line in Coconut source)
                response = _coconut_match_set_name_response  #1181 (line in Coconut source)
                if _header("Location", response) is None:  #1181 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #1181 (line in Coconut source)
                        "getLocation called, but the previous response has no Location header")  #1182 (line in Coconut source)
                else:  #1181 (line in Coconut source)
                    _coconut_match_check_9 = False  #1181 (line in Coconut source)

        if not _coconut_match_check_9:  #1184 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("site" not in _coconut_match_kwargs):  #1184 (line in Coconut source)
                _coconut_match_set_name_site = _coconut_match_args[0]  #1184 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #1184 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_29 is _coconut_match_temp_33 or _coconut.isinstance(_coconut_match_temp_33, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #1184 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_29 is not _coconut_match_temp_33 else _coconut_match_temp_33  # type: _coconut_matched_fields  #1184 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #1184 (line in Coconut source)
                        _coconut_match_set_name_response = _coconut_match_temp_34[0]  #1184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1184 (line in Coconut source)
                            _coconut_match_check_9 = True  #1184 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #1184 (line in Coconut source)
                        _coconut_match_check_9 = None  #1184 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_33, Just, 'Just', 1, ())  #1184 (line in Coconut source)
            if _coconut_match_check_9:  #1184 (line in Coconut source)
                site = _coconut_match_set_name_site  #1184 (line in Coconut source)
                response = _coconut_match_set_name_response  #1184 (line in Coconut source)

                path, _, query = (  #1185 (line in Coconut source)
                    _re.sub(br"^https?://[^/]*", b"", (b"" if (__coconut_none_coalesce_3__ := _header("Location", response)) is None else __coconut_none_coalesce_3__))  #1186 (line in Coconut source)
                    ).partition(b"?")  #1187 (line in Coconut source)
                return _coconut_tail_call_of(_as_either)(parseRoute(site.__routeType__, (  #1188 (line in Coconut source)
                    _HTTP.decodePathSegments(path), [  #1189 (line in Coconut source)
                        (k, v.x if (isinstance)(v, Just) else "")  #1191 (line in Coconut source)
                        for k, v in _HTTP.parseQueryText(query)])))  #1192 (line in Coconut source)



        if not _coconut_match_check_9:  #1176 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _location_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_1)  #1176 (line in Coconut source)




if TYPE_CHECKING:  #1197 (line in Coconut source)
    @_coconut_tco  #1197 (line in Coconut source)
    def _as_either(route: Maybe[T.Any]) -> Either[str, T.Any]:  #1197 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #1197 (line in Coconut source)
            if _coconut.isinstance(route, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(route, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1197 (line in Coconut source)
                pass  #1197 (line in Coconut source)
            else:  #1197 (line in Coconut source)
                _coconut.match_must_be_total(route)  #1197 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1199 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1200 (line in Coconut source)
        if _coconut.isinstance(route, Just):  #1199 (line in Coconut source)
            _coconut_case_route_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(route))[0]  #1199 (line in Coconut source)
            return Right(_coconut_case_route_0)  #1199 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1200 (line in Coconut source)
        if _coconut.is_instance(route, _coconut_case_instance_2):  #1200 (line in Coconut source)
            return Left("getLocation called, but couldn't parse it into a route")  #1200 (line in Coconut source)


        raise _coconut.NotImplementedError  #1197 (line in Coconut source)
else:  #1197 (line in Coconut source)
    @_coconut_tco  #1197 (line in Coconut source)
    @_coconut_match_params('1 route', {"route": 'Maybe[T.Any]', "return": 'Either[str, T.Any]'})  #1197 (line in Coconut source)
    def _as_either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1197 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #1197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1197 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1197 (line in Coconut source)
        if not _coconut_match_check_10:  #1199 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1199 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #1199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1199 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Just, 'Just', 1)  # type: _coconut_matched_fields  #1199 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #1199 (line in Coconut source)
                        _coconut_match_set_name_route = _coconut_match_temp_36[0]  #1199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1199 (line in Coconut source)
                            _coconut_match_check_10 = True  #1199 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #1199 (line in Coconut source)
                        _coconut_match_check_10 = None  #1199 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_35, Just, 'Just', 1, ())  #1199 (line in Coconut source)
            if _coconut_match_check_10:  #1199 (line in Coconut source)
                route = _coconut_match_set_name_route  #1199 (line in Coconut source)

                return _coconut_tail_call_of(Right)(route)  #1199 (line in Coconut source)

        if not _coconut_match_check_10:  #1200 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1200 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #1200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1200 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1200 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #1200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1200 (line in Coconut source)
                            _coconut_match_check_10 = True  #1200 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #1200 (line in Coconut source)
                        _coconut_match_check_10 = None  #1200 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_37, Nothing, 'Nothing', 0, ())  #1200 (line in Coconut source)
            if _coconut_match_check_10:  #1200 (line in Coconut source)

                return _coconut_tail_call_of(Left)("getLocation called, but couldn't parse it into a route")  #1200 (line in Coconut source)



        if not _coconut_match_check_10:  #1197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_either', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_2)  #1197 (line in Coconut source)




__all__ = [  #1203 (line in Coconut source)
    "addBareGetParam",  #1204 (line in Coconut source)
    "addBasicAuthHeader",  #1205 (line in Coconut source)
    "addFile",  #1206 (line in Coconut source)
    "addGetParam",  #1207 (line in Coconut source)
    "addPostParam",  #1208 (line in Coconut source)
    "addRequestHeader",  #1209 (line in Coconut source)
    "addToken",  #1210 (line in Coconut source)
    "addToken_",  #1211 (line in Coconut source)
    "addTokenFromCookie",  #1212 (line in Coconut source)
    "addTokenFromCookieNamedToHeaderNamed",  #1213 (line in Coconut source)
    "assertEq",  #1214 (line in Coconut source)
    "assertEqual",  #1215 (line in Coconut source)
    "assertEqualNoShow",  #1216 (line in Coconut source)
    "assertHeader",  #1217 (line in Coconut source)
    "assertNoHeader",  #1218 (line in Coconut source)
    "assertNotEq",  #1219 (line in Coconut source)
    "bodyContains",  #1220 (line in Coconut source)
    "bodyEquals",  #1221 (line in Coconut source)
    "bodyNotContains",  #1222 (line in Coconut source)
    "browseBody",  #1223 (line in Coconut source)
    "byLabel",  #1224 (line in Coconut source)
    "byLabelContain",  #1225 (line in Coconut source)
    "byLabelExact",  #1226 (line in Coconut source)
    "byLabelPrefix",  #1227 (line in Coconut source)
    "byLabelSuffix",  #1228 (line in Coconut source)
    "bySelectorLabelContain",  #1229 (line in Coconut source)
    "checkByLabel",  #1230 (line in Coconut source)
    "chooseByLabel",  #1231 (line in Coconut source)
    "clickOn",  #1232 (line in Coconut source)
    "Cookies",  #1233 (line in Coconut source)
    "do_",  #1234 (line in Coconut source)
    "fileByLabel",  #1235 (line in Coconut source)
    "fileByLabelContain",  #1236 (line in Coconut source)
    "fileByLabelExact",  #1237 (line in Coconut source)
    "fileByLabelPrefix",  #1238 (line in Coconut source)
    "fileByLabelSuffix",  #1239 (line in Coconut source)
    "followRedirect",  #1240 (line in Coconut source)
    "get",  #1241 (line in Coconut source)
    "getLocation",  #1242 (line in Coconut source)
    "getRequestCookies",  #1243 (line in Coconut source)
    "getResponse",  #1244 (line in Coconut source)
    "getTestYesod",  #1245 (line in Coconut source)
    "htmlAllContain",  #1246 (line in Coconut source)
    "htmlAnyContain",  #1247 (line in Coconut source)
    "htmlCount",  #1248 (line in Coconut source)
    "htmlNoneContain",  #1249 (line in Coconut source)
    "htmlQuery",  #1250 (line in Coconut source)
    "parseHTML",  #1251 (line in Coconut source)
    "performMethod",  #1252 (line in Coconut source)
    "post",  #1253 (line in Coconut source)
    "postBody",  #1254 (line in Coconut source)
    "printBody",  #1255 (line in Coconut source)
    "printMatches",  #1256 (line in Coconut source)
    "ReqFilePart",  #1257 (line in Coconut source)
    "ReqKvPart",  #1258 (line in Coconut source)
    "request",  #1259 (line in Coconut source)
    "RequestBuilder",  #1260 (line in Coconut source)
    "RequestBuilderData",  #1261 (line in Coconut source)
    "RequestPart",  #1262 (line in Coconut source)
    "requireJSONResponse",  #1263 (line in Coconut source)
    "runYesodExample",  #1264 (line in Coconut source)
    "selectByLabel",  #1265 (line in Coconut source)
    "setMethod",  #1266 (line in Coconut source)
    "setRequestBody",  #1267 (line in Coconut source)
    "setUrl",  #1268 (line in Coconut source)
    "SIO",  #1269 (line in Coconut source)
    "statusIs",  #1270 (line in Coconut source)
    "TestApp",  #1271 (line in Coconut source)
    "testApp",  #1272 (line in Coconut source)
    "testClearCookies",  #1273 (line in Coconut source)
    "testDeleteCookie",  #1274 (line in Coconut source)
    "testModifyCookies",  #1275 (line in Coconut source)
    "testModifySite",  #1276 (line in Coconut source)
    "testSetCookie",  #1277 (line in Coconut source)
    "withResponse",  #1278 (line in Coconut source)
    "ydescribe",  #1279 (line in Coconut source)
    "YesodExample",  #1280 (line in Coconut source)
    "YesodExampleData",  #1281 (line in Coconut source)
    "YesodSpec",  #1282 (line in Coconut source)
    "yesodSpec",  #1283 (line in Coconut source)
    "yesodSpecApp",  #1284 (line in Coconut source)
    "yesodSpecWithSiteGenerator",  #1285 (line in Coconut source)
    "yit",  #1286 (line in Coconut source)
    "YSpec"]  #1287 (line in Coconut source)
