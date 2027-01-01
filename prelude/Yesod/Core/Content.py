#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x60ac412a

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Yesod/Core/Content.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Content: what handlers can give as their results, which are turned
into the bodies of responses, along with their types.

    toTypedContent("hello")    # text/plain
    toTypedContent(h1("hi"))   # text/html
    toTypedContent(object([("a", 1)]))    # application/json

Types of your own define __toContent__, which gives a Content, or
__toTypedContent__, a TypedContent; and for provideRep, a static
__getContentType__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.instances import noInstance  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Nothing  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Data.Aeson import Value  #18 (line in Coconut source)
from prelude.Data.Aeson import encode  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #19 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #19 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #19 (line in Coconut source)
from prelude.Data.Conduit import Chunk  #20 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #20 (line in Coconut source)
from prelude.Data.Conduit import Flush  #20 (line in Coconut source)
from prelude.Data.Conduit import Flush_  #20 (line in Coconut source)
from prelude.Data.Conduit import SealedConduitT  #20 (line in Coconut source)
from prelude.Data.Conduit import mapOutput  #20 (line in Coconut source)
from prelude.Data.Conduit import unsealConduitT  #20 (line in Coconut source)
from prelude.Network.Wai.Parse import parseContentType  #29 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #30 (line in Coconut source)
from prelude.Text.Blaze.Html.Renderer.Utf8 import renderHtml  #31 (line in Coconut source)
from prelude.Text.Blaze.Internal import MarkupM  #32 (line in Coconut source)
from prelude.Text.Julius import Javascript  #33 (line in Coconut source)
from prelude.Text.Julius import renderJavascript  #33 (line in Coconut source)
from prelude.Text.Lucius import Css  #34 (line in Coconut source)
from prelude.Text.Lucius import renderCss  #34 (line in Coconut source)
from prelude.util import unalias  #35 (line in Coconut source)
from prelude.Yesod.Core.Types import Content  #36 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentBuilder  #36 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentDontEvaluate  #36 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentSource  #36 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentType  #36 (line in Coconut source)
from prelude.Yesod.Core.Types import TypedContent  #36 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentFile  #36 (line in Coconut source)


#: emptyContent :: Content
emptyContent: Content = ContentBuilder(byteString(b""), Just(0))  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)


# Types of content:


typeHtml: ContentType = b"text/html; charset=utf-8"  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
typePlain: ContentType = b"text/plain; charset=utf-8"  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
typeJson: ContentType = b"application/json; charset=utf-8"  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
typeXml: ContentType = b"text/xml"  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
typeAtom: ContentType = b"application/atom+xml"  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
typeRss: ContentType = b"application/rss+xml"  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
typeJpeg: ContentType = b"image/jpeg"  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
typePng: ContentType = b"image/png"  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
typeGif: ContentType = b"image/gif"  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
typeSvg: ContentType = b"image/svg+xml"  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
typeJavascript: ContentType = b"text/javascript; charset=utf-8"  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
typeCss: ContentType = b"text/css; charset=utf-8"  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
typeFlv: ContentType = b"video/x-flv"  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
typeOgv: ContentType = b"video/ogg"  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
typeOctet: ContentType = b"application/octet-stream"  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)


def simpleContentType(content_type: ContentType) -> ContentType:  #71 (line in Coconut source)
    """
    simpleContentType :: ContentType -> ContentType
    -- without what's after a semicolon
    """  #75 (line in Coconut source)
    return content_type.partition(b";")[0]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleContentType)  #71 (line in Coconut source)


def contentTypeTypes(content_type: ContentType) -> (_coconut.typing.Tuple[bytes, bytes]):  #79 (line in Coconut source)
    """
    contentTypeTypes :: ContentType -> (ByteString, ByteString)
    -- what's before and after the slash
    """  #83 (line in Coconut source)
    _coconut_where_main_0, _coconut_where___0, _coconut_where_sub_0 = simpleContentType(content_type).partition(b"/")  #85 (line in Coconut source)


    # Types whose values are content of one type:


    return (_coconut_where_main_0, _coconut_where_sub_0)  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(contentTypeTypes)  #79 (line in Coconut source)


class RepJson(_coconut.NamedTuple("RepJson", [("content", 'Content')])):  #91 (line in Coconut source)
    """newtype RepJson = RepJson Content"""  #92 (line in Coconut source)


    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('content',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        content: Content  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #91 (line in Coconut source)

class RepPlain(_coconut.NamedTuple("RepPlain", [("content", 'Content')])):  #95 (line in Coconut source)
    """newtype RepPlain = RepPlain Content"""  #96 (line in Coconut source)


    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('content',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        content: Content  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #95 (line in Coconut source)

class RepXml(_coconut.NamedTuple("RepXml", [("content", 'Content')])):  #99 (line in Coconut source)
    """newtype RepXml = RepXml Content"""  #100 (line in Coconut source)


    #: type RepHtml = Html
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('content',)  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        content: Content  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #99 (line in Coconut source)

if TYPE_CHECKING:  #104 (line in Coconut source)
    RepHtml = _coconut.TypeAliasType("RepHtml", 'Html')  # type: _coconut.typing.TypeAlias  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    RepHtml = _coconut_type_alias('RepHtml', 'Html', _coconut.globals())  #104 (line in Coconut source)



def repJson(x: T.Any) -> RepJson:  #107 (line in Coconut source)
    """
    repJson :: ToContent a => a -> RepJson
    """  #110 (line in Coconut source)
    return RepJson(toContent(x))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repJson)  #107 (line in Coconut source)


def repPlain(x: T.Any) -> RepPlain:  #114 (line in Coconut source)
    """
    repPlain :: ToContent a => a -> RepPlain
    """  #117 (line in Coconut source)
    return RepPlain(toContent(x))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repPlain)  #114 (line in Coconut source)


def repXml(x: T.Any) -> RepXml:  #121 (line in Coconut source)
    """
    repXml :: ToContent a => a -> RepXml
    """  #124 (line in Coconut source)
    return RepXml(toContent(x))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repXml)  #121 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #128 (line in Coconut source)
if TYPE_CHECKING:  #128 (line in Coconut source)
    class _coconut_data_fields_JSONResponse(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __match_args__ = ('value',)  #128 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #128 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    class _coconut_data_fields_JSONResponse(_coconut.NamedTuple("JSONResponse", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __slots__ = ()  #128 (line in Coconut source)
class JSONResponse(_coconut_data_fields_JSONResponse[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
    """
    data JSONResponse a where JSONResponse :: ToJSON a => a -> JSONResponse a
    -- anything that can be turned into JSON, as JSON
    """  #132 (line in Coconut source)


    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('value',)  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        value: _coconut_typevar_A_0  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #128 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #135 (line in Coconut source)
if TYPE_CHECKING:  #135 (line in Coconut source)
    class _coconut_data_fields_DontFullyEvaluate(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #135 (line in Coconut source)
        __match_args__ = ('unDontFullyEvaluate',)  #135 (line in Coconut source)
        def __new__(cls, unDontFullyEvaluate: '_coconut_typevar_A_1'):  #135 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #135 (line in Coconut source)
        @_coconut.property  #135 (line in Coconut source)
        def unDontFullyEvaluate(self) -> '_coconut_typevar_A_1':  #135 (line in Coconut source)
            raise _coconut.NotImplementedError()  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    class _coconut_data_fields_DontFullyEvaluate(_coconut.NamedTuple("DontFullyEvaluate", [("unDontFullyEvaluate", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #135 (line in Coconut source)
        __slots__ = ()  #135 (line in Coconut source)
class DontFullyEvaluate(_coconut_data_fields_DontFullyEvaluate[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #135 (line in Coconut source)
    """
    newtype DontFullyEvaluate a = DontFullyEvaluate { unDontFullyEvaluate :: a }
    -- content whose errors may end a response after it has started. (Content
    --  in memory is always made before then here, so this does nothing.)
    """  #140 (line in Coconut source)


    # The type classes:


    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('unDontFullyEvaluate',)  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        unDontFullyEvaluate: _coconut_typevar_A_1  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unDontFullyEvaluate,) = _coconut.data_field_getters(1)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unDontFullyEvaluate',))  #135 (line in Coconut source)

if TYPE_CHECKING:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def toContent(x: T.Any) -> Content:  #146 (line in Coconut source)
        """
    toContent :: ToContent a => a -> Content
    -- overridden by the __toContent__ method
    """  #146 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TypedContent, 'TypedContent', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_x_0 = x  #152 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toContent__"):  #152 (line in Coconut source)
            return method(_coconut_case_x_0, "__toContent__")()  #152 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Content, _coconut.typing.cast(Content, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #153 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #153 (line in Coconut source)
            c = _coconut_sentinel  #153 (line in Coconut source)
            return c  #153 (line in Coconut source)
        if (_coconut.isinstance(x, TypedContent) or _coconut.isinstance(x, RepJson) or _coconut.isinstance(x, RepPlain) or _coconut.isinstance(x, RepXml)):  #155 (line in Coconut source)
            _coconut_case_content_0 = _coconut_sentinel  #154 (line in Coconut source)
            return _coconut_case_content_0  #159 (line in Coconut source)
        if _coconut.isinstance(x, str):  #160 (line in Coconut source)
            s = x  #160 (line in Coconut source)
            return toContent(s.encode())  #160 (line in Coconut source)
        if _coconut.isinstance(x, bytes):  #161 (line in Coconut source)
            bs = x  #161 (line in Coconut source)
            return ContentBuilder(byteString(bs), Just(len(bs)))  #161 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Builder, _coconut.typing.cast(Builder, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #162 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #162 (line in Coconut source)
            builder = x  #162 (line in Coconut source)
            return ContentBuilder(builder, nothing)  #162 (line in Coconut source)
        _coconut_case_item_0 = x  #163 (line in Coconut source)
        if _coconut.bool():  #163 (line in Coconut source)
            return emptyContent  #163 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(MarkupM, _coconut.typing.cast(MarkupM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #164 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #164 (line in Coconut source)
            html = x  #164 (line in Coconut source)
            return toContent(renderHtml(html))  #164 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Value, _coconut.typing.cast(Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #165 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #165 (line in Coconut source)
            value = x  #165 (line in Coconut source)
            return toContent(encode(value))  #165 (line in Coconut source)
        if _coconut.isinstance(x, JSONResponse):  #166 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #166 (line in Coconut source)
            return toContent(encode(_coconut_case_x_1))  #166 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Css, _coconut.typing.cast(Css, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #167 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #167 (line in Coconut source)
            css = x  #167 (line in Coconut source)
            return toContent(renderCss(css))  #167 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Javascript, _coconut.typing.cast(Javascript, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #168 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #168 (line in Coconut source)
            code = x  #168 (line in Coconut source)
            return toContent(renderJavascript(code))  #168 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(ConduitT, _coconut.typing.cast(ConduitT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #169 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #169 (line in Coconut source)
            _coconut_case_source_0 = x  #169 (line in Coconut source)
            return ContentSource(  #169 (line in Coconut source)
                mapOutput(toFlushBuilder, _coconut_case_source_0))  #170 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(SealedConduitT, _coconut.typing.cast(SealedConduitT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #172 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  #172 (line in Coconut source)
            _coconut_case_source_1 = x  #172 (line in Coconut source)
            return toContent(unsealConduitT(_coconut_case_source_1))  #172 (line in Coconut source)
        if _coconut.isinstance(x, DontFullyEvaluate):  #173 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #173 (line in Coconut source)
            return ContentDontEvaluate(toContent(_coconut_case_x_2))  #173 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #174 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 2 and _coconut.bool():  #174 (line in Coconut source)
            ct = _coconut_case_content_1 = _coconut_sentinel  #174 (line in Coconut source)
            _coconut_case_item_1 = x[0]  # pyright: ignore[reportGeneralTypeIssues]  #174 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, bytes)  #174 (line in Coconut source)
            return toContent(_coconut_case_content_1)  #174 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #175 (line in Coconut source)
        return noInstance("ToContent", _coconut_case_x_3)  #175 (line in Coconut source)


else:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Content'})  #146 (line in Coconut source)
    def toContent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
        """
    toContent :: ToContent a => a -> Content
    -- overridden by the __toContent__ method
    """  #146 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #146 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #146 (line in Coconut source)
        while True:  #146 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #146 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #146 (line in Coconut source)
            if not _coconut_match_check_0:  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #152 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_0 = True  #152 (line in Coconut source)
                if _coconut_match_check_0:  #152 (line in Coconut source)
                    x = _coconut_match_set_name_x  #152 (line in Coconut source)
                    if (defines)(x, "__toContent__"):  #152 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toContent__"))()  #152 (line in Coconut source)
                    else:  #152 (line in Coconut source)
                        _coconut_match_check_0 = False  #152 (line in Coconut source)

            if not _coconut_match_check_0:  #153 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #153 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, Content):  #153 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_1  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_0 = True  #153 (line in Coconut source)
                if _coconut_match_check_0:  #153 (line in Coconut source)
                    c = _coconut_match_set_name_c  #153 (line in Coconut source)

                    return c  #153 (line in Coconut source)

            if not _coconut_match_check_0:  #154 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
                if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_0 = True  #154 (line in Coconut source)
                if _coconut_match_check_0:  #154 (line in Coconut source)
                    _coconut_match_check_0 = False  #154 (line in Coconut source)
                    if not _coconut_match_check_0:  #154 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, TypedContent if TYPE_CHECKING or _coconut_type(  #154 (line in Coconut source)
                            TypedContent) is _coconut_type else _coconut_checkable(TypedContent)):  #155 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, TypedContent, 'TypedContent', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #154 (line in Coconut source)
                                _coconut_match_set_name_content = _coconut_match_temp_3[1]  #154 (line in Coconut source)
                                _coconut_match_check_0 = True  #154 (line in Coconut source)
                        if _coconut_match_check_0:  #154 (line in Coconut source)
                            content = _coconut_match_set_name_content  #154 (line in Coconut source)

                    if not _coconut_match_check_0:  #154 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2  #154 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, RepJson):  #154 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is RepJson and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, RepJson, 'RepJson', 1)  #154 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #154 (line in Coconut source)
                                _coconut_match_set_name_content = _coconut_match_temp_5[0]  #154 (line in Coconut source)
                                _coconut_match_check_0 = True  #154 (line in Coconut source)
                        if _coconut_match_check_0:  #154 (line in Coconut source)
                            content = _coconut_match_set_name_content  #154 (line in Coconut source)

                    if not _coconut_match_check_0:  #154 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_2  #154 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, RepPlain):  #154 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is RepPlain and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, RepPlain, 'RepPlain', 1)  #154 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #154 (line in Coconut source)
                                _coconut_match_set_name_content = _coconut_match_temp_7[0]  #154 (line in Coconut source)
                                _coconut_match_check_0 = True  #154 (line in Coconut source)
                        if _coconut_match_check_0:  #154 (line in Coconut source)
                            content = _coconut_match_set_name_content  #154 (line in Coconut source)

                    if not _coconut_match_check_0:  #154 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_2  #154 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, RepXml):  #154 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is RepXml and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, RepXml, 'RepXml', 1)  #154 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #154 (line in Coconut source)
                                _coconut_match_set_name_content = _coconut_match_temp_9[0]  #154 (line in Coconut source)
                                _coconut_match_check_0 = True  #154 (line in Coconut source)
                        if _coconut_match_check_0:  #154 (line in Coconut source)
                            content = _coconut_match_set_name_content  #154 (line in Coconut source)

                if _coconut_match_check_0:  #154 (line in Coconut source)

                    return content  #159 (line in Coconut source)

            if not _coconut_match_check_0:  #160 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #160 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_10, str):  #160 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_10  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_0 = True  #160 (line in Coconut source)
                if _coconut_match_check_0:  #160 (line in Coconut source)
                    s = _coconut_match_set_name_s  #160 (line in Coconut source)

                    try:  #160 (line in Coconut source)
                        _coconut_tre_check_0 = toContent is _coconut_recursive_func_0  #160 (line in Coconut source)
                    except _coconut.NameError:  #160 (line in Coconut source)
                        _coconut_tre_check_0 = False  #160 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #160 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(s.encode())  #160 (line in Coconut source)
                        continue  #160 (line in Coconut source)
                    else:  #160 (line in Coconut source)
                        return _coconut_tail_call_of(toContent)(s.encode())  #160 (line in Coconut source)


            if not _coconut_match_check_0:  #161 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("bs" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("bs")  #161 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_11, bytes):  #161 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_11  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_0 = True  #161 (line in Coconut source)
                if _coconut_match_check_0:  #161 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #161 (line in Coconut source)

                    return _coconut_tail_call_of(ContentBuilder)(byteString(bs), Just(len(bs)))  #161 (line in Coconut source)

            if not _coconut_match_check_0:  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("builder" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("builder")  #162 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, Builder):  #162 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_12  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_0 = True  #162 (line in Coconut source)
                if _coconut_match_check_0:  #162 (line in Coconut source)
                    builder = _coconut_match_set_name_builder  #162 (line in Coconut source)

                    return _coconut_tail_call_of(ContentBuilder)(builder, nothing)  #162 (line in Coconut source)

            if not _coconut_match_check_0:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #163 (line in Coconut source)
                if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                    if _coconut_match_args[0] == ():  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_0 = True  #163 (line in Coconut source)
                if _coconut_match_check_0:  #163 (line in Coconut source)

                    return emptyContent  #163 (line in Coconut source)

            if not _coconut_match_check_0:  #164 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("html" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("html")  #164 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, MarkupM):  #164 (line in Coconut source)
                        _coconut_match_set_name_html = _coconut_match_temp_13  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
                if _coconut_match_check_0:  #164 (line in Coconut source)
                    html = _coconut_match_set_name_html  #164 (line in Coconut source)

                    try:  #164 (line in Coconut source)
                        _coconut_tre_check_0 = toContent is _coconut_recursive_func_0  #164 (line in Coconut source)
                    except _coconut.NameError:  #164 (line in Coconut source)
                        _coconut_tre_check_0 = False  #164 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #164 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(renderHtml(html))  #164 (line in Coconut source)
                        continue  #164 (line in Coconut source)
                    else:  #164 (line in Coconut source)
                        return _coconut_tail_call_of(toContent)(renderHtml(html))  #164 (line in Coconut source)


            if not _coconut_match_check_0:  #165 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #165 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, Value):  #165 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_14  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_0 = True  #165 (line in Coconut source)
                if _coconut_match_check_0:  #165 (line in Coconut source)
                    value = _coconut_match_set_name_value  #165 (line in Coconut source)

                    try:  #165 (line in Coconut source)
                        _coconut_tre_check_0 = toContent is _coconut_recursive_func_0  #165 (line in Coconut source)
                    except _coconut.NameError:  #165 (line in Coconut source)
                        _coconut_tre_check_0 = False  #165 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #165 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(encode(value))  #165 (line in Coconut source)
                        continue  #165 (line in Coconut source)
                    else:  #165 (line in Coconut source)
                        return _coconut_tail_call_of(toContent)(encode(value))  #165 (line in Coconut source)


            if not _coconut_match_check_0:  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
                if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #166 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, JSONResponse):  #166 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is JSONResponse and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, JSONResponse, 'JSONResponse', 1)  #166 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #166 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #166 (line in Coconut source)
                            if not _coconut_match_kwargs:  #166 (line in Coconut source)
                                _coconut_match_check_0 = True  #166 (line in Coconut source)
                if _coconut_match_check_0:  #166 (line in Coconut source)
                    x = _coconut_match_set_name_x  #166 (line in Coconut source)

                    try:  #166 (line in Coconut source)
                        _coconut_tre_check_0 = toContent is _coconut_recursive_func_0  #166 (line in Coconut source)
                    except _coconut.NameError:  #166 (line in Coconut source)
                        _coconut_tre_check_0 = False  #166 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #166 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(encode(x))  #166 (line in Coconut source)
                        continue  #166 (line in Coconut source)
                    else:  #166 (line in Coconut source)
                        return _coconut_tail_call_of(toContent)(encode(x))  #166 (line in Coconut source)


            if not _coconut_match_check_0:  #167 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("css" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("css")  #167 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, Css):  #167 (line in Coconut source)
                        _coconut_match_set_name_css = _coconut_match_temp_17  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_0 = True  #167 (line in Coconut source)
                if _coconut_match_check_0:  #167 (line in Coconut source)
                    css = _coconut_match_set_name_css  #167 (line in Coconut source)

                    try:  #167 (line in Coconut source)
                        _coconut_tre_check_0 = toContent is _coconut_recursive_func_0  #167 (line in Coconut source)
                    except _coconut.NameError:  #167 (line in Coconut source)
                        _coconut_tre_check_0 = False  #167 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #167 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(renderCss(css))  #167 (line in Coconut source)
                        continue  #167 (line in Coconut source)
                    else:  #167 (line in Coconut source)
                        return _coconut_tail_call_of(toContent)(renderCss(css))  #167 (line in Coconut source)


            if not _coconut_match_check_0:  #168 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #168 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_18, Javascript):  #168 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_18  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_0 = True  #168 (line in Coconut source)
                if _coconut_match_check_0:  #168 (line in Coconut source)
                    code = _coconut_match_set_name_code  #168 (line in Coconut source)

                    try:  #168 (line in Coconut source)
                        _coconut_tre_check_0 = toContent is _coconut_recursive_func_0  #168 (line in Coconut source)
                    except _coconut.NameError:  #168 (line in Coconut source)
                        _coconut_tre_check_0 = False  #168 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #168 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(renderJavascript(code))  #168 (line in Coconut source)
                        continue  #168 (line in Coconut source)
                    else:  #168 (line in Coconut source)
                        return _coconut_tail_call_of(toContent)(renderJavascript(code))  #168 (line in Coconut source)


            if not _coconut_match_check_0:  #169 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #169 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_19, ConduitT):  #169 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_19  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_0 = True  #169 (line in Coconut source)
                if _coconut_match_check_0:  #169 (line in Coconut source)
                    source = _coconut_match_set_name_source  #169 (line in Coconut source)

                    return _coconut_tail_call_of(ContentSource)(  #169 (line in Coconut source)
                        mapOutput(toFlushBuilder, source))  #170 (line in Coconut source)

            if not _coconut_match_check_0:  #172 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #172 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_20, SealedConduitT):  #172 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_20  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_0 = True  #172 (line in Coconut source)
                if _coconut_match_check_0:  #172 (line in Coconut source)
                    source = _coconut_match_set_name_source  #172 (line in Coconut source)

                    try:  #172 (line in Coconut source)
                        _coconut_tre_check_0 = toContent is _coconut_recursive_func_0  #172 (line in Coconut source)
                    except _coconut.NameError:  #172 (line in Coconut source)
                        _coconut_tre_check_0 = False  #172 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #172 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unsealConduitT(source))  #172 (line in Coconut source)
                        continue  #172 (line in Coconut source)
                    else:  #172 (line in Coconut source)
                        return _coconut_tail_call_of(toContent)(unsealConduitT(source))  #172 (line in Coconut source)


            if not _coconut_match_check_0:  #173 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
                if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #173 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, DontFullyEvaluate):  #173 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is DontFullyEvaluate and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, DontFullyEvaluate, 'DontFullyEvaluate', 1)  #173 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #173 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_22[0]  #173 (line in Coconut source)
                            if not _coconut_match_kwargs:  #173 (line in Coconut source)
                                _coconut_match_check_0 = True  #173 (line in Coconut source)
                if _coconut_match_check_0:  #173 (line in Coconut source)
                    x = _coconut_match_set_name_x  #173 (line in Coconut source)

                    return _coconut_tail_call_of(ContentDontEvaluate)(toContent(x))  #173 (line in Coconut source)

            if not _coconut_match_check_0:  #174 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #174 (line in Coconut source)
                if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #174 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 2) and ((_coconut.isinstance)(_coconut_match_temp_23[0], bytes)):  #174 (line in Coconut source)
                        _coconut_match_set_name_ct = _coconut_match_temp_23[0]  #174 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_23[1]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
                if _coconut_match_check_0:  #174 (line in Coconut source)
                    ct = _coconut_match_set_name_ct  #174 (line in Coconut source)
                    content = _coconut_match_set_name_content  #174 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #174 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((ct `isinstance` bytes, content))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)

                    try:  #174 (line in Coconut source)
                        _coconut_tre_check_0 = toContent is _coconut_recursive_func_0  #174 (line in Coconut source)
                    except _coconut.NameError:  #174 (line in Coconut source)
                        _coconut_tre_check_0 = False  #174 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #174 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(content)  #174 (line in Coconut source)
                        continue  #174 (line in Coconut source)
                    else:  #174 (line in Coconut source)
                        return _coconut_tail_call_of(toContent)(content)  #174 (line in Coconut source)


            if not _coconut_match_check_0:  #175 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #175 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #175 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_0 = True  #175 (line in Coconut source)
                if _coconut_match_check_0:  #175 (line in Coconut source)
                    x = _coconut_match_set_name_x  #175 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("ToContent", x)  #175 (line in Coconut source)



            if _coconut_match_check_0 is False:  #146 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toContent', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
            return None  #146 (line in Coconut source)

    _coconut_recursive_func_0 = toContent  #146 (line in Coconut source)



if TYPE_CHECKING:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    def toFlushBuilder(x: T.Any) -> Flush[Builder]:  #178 (line in Coconut source)
        """
    toFlushBuilder :: ToFlushBuilder a => a -> Flush Builder
    """  #178 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Flush_, 'Flush_', 0)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Flush_, _coconut.typing.cast(Flush_, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #183 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_8):  #183 (line in Coconut source)
            return Flush_()  #183 (line in Coconut source)
        if _coconut.isinstance(x, Chunk):  #184 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(Chunk)(x))[0]  #184 (line in Coconut source)
            return toFlushBuilder(_coconut_case_x_4)  #184 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Builder, _coconut.typing.cast(Builder, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #185 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_9):  #185 (line in Coconut source)
            builder = x  #185 (line in Coconut source)
            return Chunk(builder)  #185 (line in Coconut source)
        if _coconut.isinstance(x, bytes):  #186 (line in Coconut source)
            bs = x  #186 (line in Coconut source)
            return Chunk(byteString(bs))  #186 (line in Coconut source)
        if _coconut.isinstance(x, str):  #187 (line in Coconut source)
            s = x  #187 (line in Coconut source)
            return Chunk(byteString(s.encode()))  #187 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(MarkupM, _coconut.typing.cast(MarkupM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #188 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_10):  #188 (line in Coconut source)
            html = x  #188 (line in Coconut source)
            return Chunk(byteString(renderHtml(html)))  #188 (line in Coconut source)
        return noInstance("ToFlushBuilder", x)  #189 (line in Coconut source)


else:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Flush[Builder]'})  #178 (line in Coconut source)
    def toFlushBuilder(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
        """
    toFlushBuilder :: ToFlushBuilder a => a -> Flush Builder
    """  #178 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #178 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #178 (line in Coconut source)
        while True:  #178 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #178 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #178 (line in Coconut source)
            if not _coconut_match_check_1:  #183 (line in Coconut source)
                if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #183 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, Flush_ if TYPE_CHECKING or _coconut_type(Flush_) is _coconut_type else _coconut_checkable(Flush_)):  #183 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Flush_, 'Flush_', 0)  # type: _coconut_matched_fields  #183 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #183 (line in Coconut source)
                            if not _coconut_match_kwargs:  #183 (line in Coconut source)
                                _coconut_match_check_1 = True  #183 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #183 (line in Coconut source)
                            _coconut_match_check_1 = None  #183 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_25, Flush_, 'Flush_', 0, ())  #183 (line in Coconut source)
                if _coconut_match_check_1:  #183 (line in Coconut source)

                    return _coconut_tail_call_of(Flush_)()  #183 (line in Coconut source)

            if not _coconut_match_check_1:  #184 (line in Coconut source)
                if _coconut_match_args_len == 1:  #184 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #184 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, Chunk if TYPE_CHECKING or _coconut_type(Chunk) is _coconut_type else _coconut_checkable(Chunk)):  #184 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #184 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_28[0]  #184 (line in Coconut source)
                            if not _coconut_match_kwargs:  #184 (line in Coconut source)
                                _coconut_match_check_1 = True  #184 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #184 (line in Coconut source)
                            _coconut_match_check_1 = None  #184 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_27, Chunk, 'Chunk', 1, ())  #184 (line in Coconut source)
                if _coconut_match_check_1:  #184 (line in Coconut source)
                    x = _coconut_match_set_name_x  #184 (line in Coconut source)

                    try:  #184 (line in Coconut source)
                        _coconut_tre_check_0 = toFlushBuilder is _coconut_recursive_func_1  #184 (line in Coconut source)
                    except _coconut.NameError:  #184 (line in Coconut source)
                        _coconut_tre_check_0 = False  #184 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #184 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x)  #184 (line in Coconut source)
                        continue  #184 (line in Coconut source)
                    else:  #184 (line in Coconut source)
                        return _coconut_tail_call_of(toFlushBuilder)(x)  #184 (line in Coconut source)


            if not _coconut_match_check_1:  #185 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("builder" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("builder")  #185 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_29, Builder):  #185 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_29  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_1 = True  #185 (line in Coconut source)
                if _coconut_match_check_1:  #185 (line in Coconut source)
                    builder = _coconut_match_set_name_builder  #185 (line in Coconut source)

                    return _coconut_tail_call_of(Chunk)(builder)  #185 (line in Coconut source)

            if not _coconut_match_check_1:  #186 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("bs" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("bs")  #186 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_30, bytes):  #186 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_30  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_1 = True  #186 (line in Coconut source)
                if _coconut_match_check_1:  #186 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #186 (line in Coconut source)

                    return _coconut_tail_call_of(Chunk)(byteString(bs))  #186 (line in Coconut source)

            if not _coconut_match_check_1:  #187 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #187 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_31, str):  #187 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_31  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_1 = True  #187 (line in Coconut source)
                if _coconut_match_check_1:  #187 (line in Coconut source)
                    s = _coconut_match_set_name_s  #187 (line in Coconut source)

                    return _coconut_tail_call_of(Chunk)(byteString(s.encode()))  #187 (line in Coconut source)

            if not _coconut_match_check_1:  #188 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("html" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("html")  #188 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_32, MarkupM):  #188 (line in Coconut source)
                        _coconut_match_set_name_html = _coconut_match_temp_32  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_1 = True  #188 (line in Coconut source)
                if _coconut_match_check_1:  #188 (line in Coconut source)
                    html = _coconut_match_set_name_html  #188 (line in Coconut source)

                    return _coconut_tail_call_of(Chunk)(byteString(renderHtml(html)))  #188 (line in Coconut source)

            if not _coconut_match_check_1:  #189 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #189 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #189 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_33  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_1 = True  #189 (line in Coconut source)
                if _coconut_match_check_1:  #189 (line in Coconut source)
                    x = _coconut_match_set_name_x  #189 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("ToFlushBuilder", x)  #189 (line in Coconut source)



            if not _coconut_match_check_1:  #178 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toFlushBuilder', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #178 (line in Coconut source)
            return None  #178 (line in Coconut source)

    _coconut_recursive_func_1 = toFlushBuilder  #178 (line in Coconut source)



if TYPE_CHECKING:  #192 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    def toTypedContent(x: T.Any) -> TypedContent:  #192 (line in Coconut source)
        """
    toTypedContent :: ToTypedContent a => a -> TypedContent
    -- overridden by the __toTypedContent__ method
    """  #192 (line in Coconut source)

        _coconut_case_x_5 = x  #198 (line in Coconut source)
        if (defines)(_coconut_case_x_5, "__toTypedContent__"):  #198 (line in Coconut source)
            return method(_coconut_case_x_5, "__toTypedContent__")()  #198 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(TypedContent, _coconut.typing.cast(TypedContent, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #199 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_11):  #199 (line in Coconut source)
            _coconut_case_content_2 = _coconut_sentinel  #199 (line in Coconut source)
            return _coconut_case_content_2  #199 (line in Coconut source)
        _coconut_case_item_2 = x  #200 (line in Coconut source)
        if _coconut.bool():  #200 (line in Coconut source)
            return TypedContent(typePlain, emptyContent)  #200 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #201 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 2 and _coconut.bool():  #201 (line in Coconut source)
            _coconut_case_content_type_0 = _coconut_case_content_3 = _coconut_sentinel  #201 (line in Coconut source)
            _coconut_case_item_3 = x[0]  # pyright: ignore[reportGeneralTypeIssues]  #201 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, bytes)  #201 (line in Coconut source)
            return TypedContent(_coconut_case_content_type_0, toContent(_coconut_case_content_3))  #202 (line in Coconut source)
        if _coconut.isinstance(x, DontFullyEvaluate):  #203 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #203 (line in Coconut source)
            return (lambda typed: TypedContent(  #204 (line in Coconut source)
                typed.contentType, ContentDontEvaluate(typed.content)))(  #205 (line in Coconut source)
                toTypedContent(_coconut_case_x_6))  #204 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #207 (line in Coconut source)
        _coconut_case_match_to_0 = _type_of(type(_coconut_case_x_7))  #208 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #209 (line in Coconut source)
        if TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #209 (line in Coconut source)
            _coconut_match_set_name_content_type = _coconut_sentinel  #209 (line in Coconut source)
            _coconut_case_content_type_1 = _coconut_sentinel  #209 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #209 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #209 (line in Coconut source)
                _coconut_match_set_name_content_type = _coconut_match_temp_34[0]  #209 (line in Coconut source)
                _coconut_case_match_check_0 = True  #209 (line in Coconut source)
        if _coconut_case_match_check_0:  #209 (line in Coconut source)
            _coconut_case_content_type_1 = _coconut_match_set_name_content_type  #209 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #209 (line in Coconut source)
            return TypedContent(_coconut_case_content_type_1, toContent(_coconut_case_x_7))  #209 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #210 (line in Coconut source)
            if TYPE_CHECKING:  #210 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #210 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #210 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                if _coconut_match_temp_35 is not None:  #210 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #210 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #210 (line in Coconut source)
                return noInstance("ToTypedContent", _coconut_case_x_7)  #210 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #208 (line in Coconut source)
                    _coconut.match_already_handled()  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #208 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #208 (line in Coconut source)

        raise _coconut_MatchError('match _type_of(type(x)):', _coconut_case_match_to_0)  #208 (line in Coconut source)

else:  #192 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'TypedContent'})  #192 (line in Coconut source)
    def toTypedContent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #192 (line in Coconut source)
        """
    toTypedContent :: ToTypedContent a => a -> TypedContent
    -- overridden by the __toTypedContent__ method
    """  #192 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #192 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #192 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #192 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #192 (line in Coconut source)
        if not _coconut_match_check_2:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #198 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_2 = True  #198 (line in Coconut source)
            if _coconut_match_check_2:  #198 (line in Coconut source)
                x = _coconut_match_set_name_x  #198 (line in Coconut source)
                if (defines)(x, "__toTypedContent__"):  #198 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toTypedContent__"))()  #198 (line in Coconut source)
                else:  #198 (line in Coconut source)
                    _coconut_match_check_2 = False  #198 (line in Coconut source)

        if not _coconut_match_check_2:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("content" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("content")  #199 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_37, TypedContent):  #199 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_37  #199 (line in Coconut source)
                    if not _coconut_match_kwargs:  #199 (line in Coconut source)
                        _coconut_match_check_2 = True  #199 (line in Coconut source)
            if _coconut_match_check_2:  #199 (line in Coconut source)
                content = _coconut_match_set_name_content  #199 (line in Coconut source)

                return content  #199 (line in Coconut source)

        if not _coconut_match_check_2:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                if _coconut_match_args[0] == ():  #200 (line in Coconut source)
                    if not _coconut_match_kwargs:  #200 (line in Coconut source)
                        _coconut_match_check_2 = True  #200 (line in Coconut source)
            if _coconut_match_check_2:  #200 (line in Coconut source)

                return _coconut_tail_call_of(TypedContent)(typePlain, emptyContent)  #200 (line in Coconut source)

        if not _coconut_match_check_2:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #201 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 2) and ((_coconut.isinstance)(_coconut_match_temp_38[0], bytes)):  #201 (line in Coconut source)
                    _coconut_match_set_name_content_type = _coconut_match_temp_38[0]  #201 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_38[1]  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                        _coconut_match_check_2 = True  #201 (line in Coconut source)
            if _coconut_match_check_2:  #201 (line in Coconut source)
                content_type = _coconut_match_set_name_content_type  #201 (line in Coconut source)
                content = _coconut_match_set_name_content  #201 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #201 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((content_type `isinstance` bytes, content))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #201 (line in Coconut source)

                return _coconut_tail_call_of(TypedContent)(content_type, toContent(content))  #202 (line in Coconut source)

        if not _coconut_match_check_2:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, DontFullyEvaluate):  #203 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is DontFullyEvaluate and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, DontFullyEvaluate, 'DontFullyEvaluate', 1)  #203 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #203 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_40[0]  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_2 = True  #203 (line in Coconut source)
            if _coconut_match_check_2:  #203 (line in Coconut source)
                x = _coconut_match_set_name_x  #203 (line in Coconut source)

                return (lambda typed: TypedContent(  #204 (line in Coconut source)
                    typed.contentType, ContentDontEvaluate(typed.content)))(  #205 (line in Coconut source)
                    toTypedContent(x))  #204 (line in Coconut source)

        if not _coconut_match_check_2:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #207 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_41  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_2 = True  #207 (line in Coconut source)
            if _coconut_match_check_2:  #207 (line in Coconut source)
                x = _coconut_match_set_name_x  #207 (line in Coconut source)

                _coconut_case_match_to_0 = _type_of(type(x))  #208 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #209 (line in Coconut source)
                if TYPE_CHECKING:  #209 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #209 (line in Coconut source)
                    _coconut_match_set_name_content_type = _coconut_sentinel  #209 (line in Coconut source)
                    content_type = _coconut_sentinel  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #209 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_content_type = _coconut_match_temp_34[0]  #209 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #209 (line in Coconut source)
                if _coconut_case_match_check_0:  #209 (line in Coconut source)
                    content_type = _coconut_match_set_name_content_type  #209 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #209 (line in Coconut source)
                    return _coconut_tail_call_of(TypedContent)(content_type, toContent(x))  #209 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #210 (line in Coconut source)
                    if TYPE_CHECKING:  #210 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #210 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #210 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #210 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #210 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #210 (line in Coconut source)
                        return _coconut_tail_call_of(noInstance)("ToTypedContent", x)  #210 (line in Coconut source)


                if _coconut_case_match_check_0 is False:  #208 (line in Coconut source)
                    if TYPE_CHECKING:  #208 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #208 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #208 (line in Coconut source)
                            _coconut.match_already_handled()  #208 (line in Coconut source)
                        else:  #208 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_0)  #208 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_0)  #208 (line in Coconut source)

                raise _coconut_MatchError('match _type_of(type(x)):', _coconut_case_match_to_0)  #208 (line in Coconut source)


        if _coconut_match_check_2 is False:  #192 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toTypedContent', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)




_TYPES: _coconut.typing.Sequence[((_coconut.typing.Tuple[T.Any, ContentType]))] = [  #213 (line in Coconut source)
    (str, typePlain),  #214 (line in Coconut source)
    (RepPlain, typePlain),  #215 (line in Coconut source)
    (MarkupM, typeHtml),  #216 (line in Coconut source)
    (Value, typeJson),  #217 (line in Coconut source)
    (RepJson, typeJson),  #218 (line in Coconut source)
    (JSONResponse, typeJson),  #219 (line in Coconut source)
    (RepXml, typeXml),  #220 (line in Coconut source)
    (Css, typeCss),  #221 (line in Coconut source)
    (Javascript, typeJavascript)]  #222 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)


def _type_of(cls: type) -> Maybe[ContentType]:  #226 (line in Coconut source)
    return next((Just(found) for tp, found in _TYPES if (issubclass)(cls, tp)), nothing)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #226 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def getContentType(tp: T.Any) -> ContentType:  #230 (line in Coconut source)
    """
    getContentType :: (HasContentType a, Monad m) => m a -> ContentType
    -- given the type: getContentType(Html) is typeHtml. Overridden by the
    --  static __getContentType__ method.
    """  #235 (line in Coconut source)
    _coconut_where_plain_0 = unalias(tp)  #243 (line in Coconut source)
    _coconut_where_cls_0 = (_coconut_where_plain_0 if (__coconut_none_coalesce_0__ := T.get_origin(_coconut_where_plain_0)) is None else __coconut_none_coalesce_0__)  #244 (line in Coconut source)


    # For messages about a response:


    if (defines)(_coconut_where_cls_0, "__getContentType__"):  #238 (line in Coconut source)
        return _coconut_tail_call_of(method(_coconut_where_cls_0, "__getContentType__"))()  #237 (line in Coconut source)
    if (_coconut.isinstance)(_coconut_where_cls_0, type) and (isinstance)((found := _type_of(_coconut_where_cls_0)), Just):  #240 (line in Coconut source)
        return found.x  #239 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasContentType", _coconut_where_cls_0)  #241 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getContentType)  #230 (line in Coconut source)


_ENCODINGS: T.Mapping[bytes, str] = frozendict({  #250 (line in Coconut source)
    b"utf-8": "utf-8",  #251 (line in Coconut source)
    b"US-ASCII": "latin-1",  #252 (line in Coconut source)
    b"latin1": "latin-1",  #253 (line in Coconut source)
    b"GB18030": "gb18030",  #254 (line in Coconut source)
    b"windows-1251": "cp1251",  #255 (line in Coconut source)
    b"Shift_JIS": "shift_jis",  #256 (line in Coconut source)
    b"Windows-31J": "cp932"})  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #250 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def typedContentToSnippet(typed: TypedContent, most: int) -> Maybe[str]:  #261 (line in Coconut source)
    """
    typedContentToSnippet :: TypedContent -> Int64 -> Maybe Text
    -- the start of some text, or Nothing if it isn't text, or isn't in memory
    """  #265 (line in Coconut source)
    _coconut_where_main_1, _coconut_where_params_0 = parseContentType(typed.contentType)  #274 (line in Coconut source)
    _coconut_where_charset_0 = dict(_coconut_where_params_0).get(b"charset")  #275 (line in Coconut source)
    _coconut_where_body_0 = (  #276 (line in Coconut source)
        toLazyByteString(typed.content.builder)  #277 (line in Coconut source)
        if (isinstance)(typed.content, ContentBuilder)  #278 (line in Coconut source)
        else b"")  #279 (line in Coconut source)
    _coconut_where_more_0 = f"...+ {len(_coconut_where_body_0) - most}" if len(_coconut_where_body_0) > most else ""  #281 (line in Coconut source)


    if (isinstance)(typed.content, ContentBuilder) and (  #270 (line in Coconut source)
        _coconut_where_charset_0 is not None or _coconut_where_main_1.startswith(_TEXT)):  #271 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #267 (line in Coconut source)
                _coconut_where_body_0[:most].decode(_ENCODINGS.get((b"" if _coconut_where_charset_0 is None else _coconut_where_charset_0), "utf-8"), "replace") + _coconut_where_more_0)  #268 (line in Coconut source)
    return nothing  #272 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(typedContentToSnippet)  #261 (line in Coconut source)


_TEXT = (b"text", b"application/json", b"application/rss", b"application/atom")  #284 (line in Coconut source)


__all__ = [  #287 (line in Coconut source)
    "Content",  #288 (line in Coconut source)
    "ContentBuilder",  #289 (line in Coconut source)
    "ContentDontEvaluate",  #290 (line in Coconut source)
    "ContentFile",  #291 (line in Coconut source)
    "ContentSource",  #292 (line in Coconut source)
    "ContentType",  #293 (line in Coconut source)
    "contentTypeTypes",  #294 (line in Coconut source)
    "DontFullyEvaluate",  #295 (line in Coconut source)
    "emptyContent",  #296 (line in Coconut source)
    "getContentType",  #297 (line in Coconut source)
    "JSONResponse",  #298 (line in Coconut source)
    "RepHtml",  #299 (line in Coconut source)
    "RepJson",  #300 (line in Coconut source)
    "repJson",  #301 (line in Coconut source)
    "repPlain",  #302 (line in Coconut source)
    "RepPlain",  #303 (line in Coconut source)
    "repXml",  #304 (line in Coconut source)
    "RepXml",  #305 (line in Coconut source)
    "simpleContentType",  #306 (line in Coconut source)
    "toContent",  #307 (line in Coconut source)
    "toFlushBuilder",  #308 (line in Coconut source)
    "toTypedContent",  #309 (line in Coconut source)
    "typeAtom",  #310 (line in Coconut source)
    "typeCss",  #311 (line in Coconut source)
    "TypedContent",  #312 (line in Coconut source)
    "typedContentToSnippet",  #313 (line in Coconut source)
    "typeFlv",  #314 (line in Coconut source)
    "typeGif",  #315 (line in Coconut source)
    "typeHtml",  #316 (line in Coconut source)
    "typeJavascript",  #317 (line in Coconut source)
    "typeJpeg",  #318 (line in Coconut source)
    "typeJson",  #319 (line in Coconut source)
    "typeOctet",  #320 (line in Coconut source)
    "typeOgv",  #321 (line in Coconut source)
    "typePlain",  #322 (line in Coconut source)
    "typePng",  #323 (line in Coconut source)
    "typeRss",  #324 (line in Coconut source)
    "typeSvg",  #325 (line in Coconut source)
    "typeXml"]  #326 (line in Coconut source)
