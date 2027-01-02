#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xef68f0dd

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Servant/Multipart/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
Servant.Multipart (the servant-multipart packages): APIs that take forms with
files, as pages send them, and as clients do (Servant.Multipart.Client).

    data Post_(title: str, picture: FileData[bytes], tags: str[])

    api = "posts" / MultipartForm(Mem, Post_) / Post([JSON], int)

    def server(post: Post_) -> Handler[int] = pure(len(post.picture.fdPayload))

A type's fields are found in a form by their names. For forms that come in some
other shape, give a type a __fromMultipart__ method, or take the form itself, as a
MultipartData. MultipartOptions in a server's context say how much to accept.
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.classes import asTypeOf  #18 (line in Coconut source)
from prelude.base.do_notation import do  #19 (line in Coconut source)
from prelude.base.foldable import traverse  #20 (line in Coconut source)
from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import instance  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.show import show  #23 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import either  #24 (line in Coconut source)
from prelude.base.types import maybe  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.Control.Exception import try_  #25 (line in Coconut source)
from prelude.Data.Bifunctor import first  #26 (line in Coconut source)
from prelude.Data.List import lookup  #27 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #28 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #29 (line in Coconut source)
from prelude.Network.Wai import Request  #30 (line in Coconut source)
from prelude.Network.Wai.Parse import File  #31 (line in Coconut source)
from prelude.Network.Wai.Parse import FileInfo  #31 (line in Coconut source)
from prelude.Network.Wai.Parse import HeaderLineTooLong  #31 (line in Coconut source)
from prelude.Network.Wai.Parse import MaxFileNumberExceeded  #31 (line in Coconut source)
from prelude.Network.Wai.Parse import ParamNameTooLong  #31 (line in Coconut source)
from prelude.Network.Wai.Parse import ParseRequestBodyOptions  #31 (line in Coconut source)
from prelude.Network.Wai.Parse import RequestParseException  #31 (line in Coconut source)
from prelude.Network.Wai.Parse import TooManyHeaderLines  #31 (line in Coconut source)
from prelude.Network.Wai.Parse import defaultParseRequestBodyOptions  #31 (line in Coconut source)
from prelude.Network.Wai.Parse import parseContentType  #31 (line in Coconut source)
from prelude.Network.Wai.Parse import parseRequestBodyEx  #31 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestFileSize  #31 (line in Coconut source)
from prelude.Servant.API.Modifiers import isLenient  #45 (line in Coconut source)
import prelude.Servant.Docs as _Docs  #46 (line in Coconut source)
from prelude.Servant.Docs import DocNote  #47 (line in Coconut source)
from prelude.Servant.Docs import DocOptions  #47 (line in Coconut source)
from prelude.Servant.Internal import ServerError  #48 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Servant.Multipart.API")  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Servant.Multipart.API import *  # NOQA (re-exported)  #49 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Servant.Multipart.API import FileData  #50 (line in Coconut source)
from prelude.Servant.Multipart.API import Input  #50 (line in Coconut source)
from prelude.Servant.Multipart.API import MultipartData  #50 (line in Coconut source)
from prelude.Servant.Multipart.API import MultipartFormOf  #50 (line in Coconut source)
from prelude.Servant.Multipart.API import fromMultipart  #50 (line in Coconut source)
from prelude.Servant.Multipart.API import toMultipart  #50 (line in Coconut source)
from prelude.Servant.Multipart.Client import genBoundary  #58 (line in Coconut source)
from prelude.Servant.Multipart.Client import multipartToBody  #58 (line in Coconut source)
from prelude.Servant.Server.Internal import Asked  #59 (line in Coconut source)
from prelude.Servant.Server.Internal import BodyStage  #59 (line in Coconut source)
from prelude.Servant.Server.Internal import Check  #59 (line in Coconut source)
from prelude.Servant.Server.Internal import ContentTypeStage  #59 (line in Coconut source)
from prelude.Servant.Server.Internal import Context  #59 (line in Coconut source)
from prelude.Servant.Server.Internal import ErrorFormatters  #59 (line in Coconut source)
from prelude.Servant.Server.Internal import Fail  #59 (line in Coconut source)
from prelude.Servant.Server.Internal import FailFatal  #59 (line in Coconut source)
from prelude.Servant.Server.Internal import Matched  #59 (line in Coconut source)
from prelude.Servant.Server.Internal import RouteResult  #59 (line in Coconut source)
from prelude.Servant.Server.Internal import _formatters  #59 (line in Coconut source)
from prelude.util import type_parts  #72 (line in Coconut source)


# What can be wrong:


class LimitExceeded(_coconut.NamedTuple("LimitExceeded", [("statusOverride", 'Maybe[(_coconut.typing.Tuple[int, str])]'), ("limitMessage", 'str')])):  #78 (line in Coconut source)
    """
    data LimitExceeded = LimitExceeded {statusOverride :: Maybe (Int, String), limitMessage :: String}
    -- there's too much of something
    """  #82 (line in Coconut source)


    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('statusOverride', 'limitMessage')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        statusOverride: Maybe[(_coconut.typing.Tuple[int, str])]  #78 (line in Coconut source)
        limitMessage: str  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (statusOverride, limitMessage,) = _coconut.data_field_getters(2)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('statusOverride', 'limitMessage'))  #78 (line in Coconut source)

class InvalidUtf8(_coconut.NamedTuple("InvalidUtf8", [("kind", 'str'), ("part", 'str'), ("iname", 'bytes')])):  #85 (line in Coconut source)
    """
    data InvalidUtf8 = InvalidUtf8 {kind :: String, part :: String, iname :: ByteString}
    """  #88 (line in Coconut source)


    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('kind', 'part', 'iname')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        kind: str  #85 (line in Coconut source)
        part: str  #85 (line in Coconut source)
        iname: bytes  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, part, iname,) = _coconut.data_field_getters(3)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'part', 'iname'))  #85 (line in Coconut source)

class _coconut_union_CheckError(_coconut.union_base):  #91 (line in Coconut source)
    """
    data CheckError = ParseError String | DecodeError InvalidUtf8 | LimitError LimitExceeded
    """  #94 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    if TYPE_CHECKING:  #91 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ParseError], _coconut.typing.Type[DecodeError], _coconut.typing.Type[LimitError]], ...]]'  #91 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CheckError]]'  #91 (line in Coconut source)
    else:  #91 (line in Coconut source)
        _coconut_union_variants = ('ParseError', 'DecodeError', 'LimitError')  #91 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CheckError = _coconut.class_named(_coconut_py_str('CheckError'))(_coconut_union_CheckError)  #91 (line in Coconut source)
class ParseError(_coconut_union_CheckError, _coconut.NamedTuple("ParseError", [("message", 'str')]), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('message',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        message: str  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #95 (line in Coconut source)
class DecodeError(_coconut_union_CheckError, _coconut.NamedTuple("DecodeError", [("problem", 'InvalidUtf8')]), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('problem',)  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        problem: InvalidUtf8  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (problem,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('problem',))  #96 (line in Coconut source)
class LimitError(_coconut_union_CheckError, _coconut.NamedTuple("LimitError", [("limit", 'LimitExceeded')]), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('limit',)  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        limit: LimitExceeded  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #97 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    CheckError: _coconut.typing.TypeAlias = ParseError | DecodeError | LimitError  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    _coconut_union_CheckError.__union_variants__ = (ParseError, DecodeError, LimitError)  #91 (line in Coconut source)
    _coconut_union_CheckError.__union__ = _coconut_union_CheckError  #91 (line in Coconut source)
    CheckError = _coconut_union_CheckError  #91 (line in Coconut source)

_TOO_LARGE: Maybe[(_coconut.typing.Tuple[int, str])] = Just((413, "Request Entity Too Large"))  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
_FIELDS_TOO_LARGE: Maybe[(_coconut.typing.Tuple[int, str])] = Just((431, "Request Header Fields Too Large"))  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    def _limit_of(problem: RequestParseException) -> LimitExceeded:  #104 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(ParamNameTooLong, _coconut.typing.cast(ParamNameTooLong, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #106 (line in Coconut source)
        if _coconut.is_instance(problem, _coconut_case_instance_0):  #106 (line in Coconut source)
            _coconut_case_e_0 = problem  #106 (line in Coconut source)
            return LimitExceeded(nothing, f"an input name exceeds {_coconut_case_e_0.args[1]} bytes")  #107 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(MaxFileNumberExceeded, _coconut.typing.cast(MaxFileNumberExceeded, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #108 (line in Coconut source)
        if _coconut.is_instance(problem, _coconut_case_instance_1):  #108 (line in Coconut source)
            _coconut_case_e_1 = problem  #108 (line in Coconut source)
            return LimitExceeded(nothing, f"the form has more than {_coconut_case_e_1.args[0]} files")  #109 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(TooManyHeaderLines, _coconut.typing.cast(TooManyHeaderLines, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(problem, _coconut_case_instance_2):  #110 (line in Coconut source)
            return LimitExceeded(_FIELDS_TOO_LARGE, "a part has too many header lines")  #111 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(HeaderLineTooLong, _coconut.typing.cast(HeaderLineTooLong, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #112 (line in Coconut source)
        if _coconut.is_instance(problem, _coconut_case_instance_3):  #112 (line in Coconut source)
            return LimitExceeded(  #113 (line in Coconut source)
                _FIELDS_TOO_LARGE, "a part header line exceeds the length limit")  #114 (line in Coconut source)
        return LimitExceeded(_TOO_LARGE, "the form exceeds a size limit")  #116 (line in Coconut source)


# How much to accept, and where to put it:


else:  #104 (line in Coconut source)
    @_coconut_match_params('1 problem', {"problem": 'RequestParseException', "return": 'LimitExceeded'})  #104 (line in Coconut source)
    def _limit_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #106 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, ParamNameTooLong):  #106 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_0  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                e = _coconut_match_set_name_e  #106 (line in Coconut source)

                return LimitExceeded(nothing, f"an input name exceeds {e.args[1]} bytes")  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #108 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, MaxFileNumberExceeded):  #108 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_1  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                e = _coconut_match_set_name_e  #108 (line in Coconut source)

                return LimitExceeded(nothing, f"the form has more than {e.args[0]} files")  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], TooManyHeaderLines):  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)

                return LimitExceeded(_FIELDS_TOO_LARGE, "a part has too many header lines")  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], HeaderLineTooLong):  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)

                return LimitExceeded(  #113 (line in Coconut source)
                    _FIELDS_TOO_LARGE, "a part header line exceeds the length limit")  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)

                return LimitExceeded(_TOO_LARGE, "the form exceeds a size limit")  #116 (line in Coconut source)






        if _coconut_match_check_0 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _limit_of', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




class MultipartOptions(_coconut.NamedTuple("MultipartOptions", [("backend", 'T.Any'), ("generalOptions", 'ParseRequestBodyOptions'), ("backendOptions", 'T.Any')])):  #122 (line in Coconut source)
    """
    data MultipartOptions tag = MultipartOptions
        {generalOptions :: ParseRequestBodyOptions, backendOptions :: MultipartBackendOptions tag}
    -- for a server's context, where there can be one for each backend (Mem or
    --  Tmp); make it from defaultMultipartOptions(Mem), with _replace
    """  #132 (line in Coconut source)


    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('backend', 'generalOptions', 'backendOptions')  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        backend: T.Any  #122 (line in Coconut source)
        generalOptions: ParseRequestBodyOptions  #122 (line in Coconut source)
        backendOptions: T.Any  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (backend, generalOptions, backendOptions,) = _coconut.data_field_getters(3)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('backend', 'generalOptions', 'backendOptions'))  #122 (line in Coconut source)

def defaultMultipartOptions(backend: T.Any) -> MultipartOptions:  #135 (line in Coconut source)
    """
    defaultMultipartOptions :: MultipartBackend tag => Proxy tag -> MultipartOptions tag
    -- up to ten files, of at most 25 MiB
    """  #139 (line in Coconut source)
    return MultipartOptions(  #140 (line in Coconut source)
        backend,  #141 (line in Coconut source)
        setMaxRequestFileSize(25 * 1024 * 1024, defaultParseRequestBodyOptions),  #142 (line in Coconut source)
        method(backend, "__defaultBackendOptions__")())  #143 (line in Coconut source)


# Reading a form:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMultipartOptions)  #135 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _decoded(kind: str, part: str, name: bytes, raw: bytes) -> Either[CheckError, str]:  #150 (line in Coconut source)
    return _coconut_tail_call_of(first)(  #151 (line in Coconut source)
        lambda _: DecodeError(InvalidUtf8(kind, part, name)),  #152 (line in Coconut source)
        ((lambda got: (  #153 (line in Coconut source)
            Left(got.error) if got.result is None else Right(got.result))))(  #154 (line in Coconut source)
        safe_call(raw.decode, "utf-8")))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #150 (line in Coconut source)


@do  #159 (line in Coconut source)
@_coconut_lazy_annotated  #160 (line in Coconut source)
async def _input(name: bytes, value: bytes) -> Either[CheckError, Input]:  #160 (line in Coconut source)
    iname = await _decoded("input", "name", name, name)  #161 (line in Coconut source)
    return Right(Input(iname, await _decoded("input", "value", name, value)))  #162 (line in Coconut source)



@do  #165 (line in Coconut source)
@_coconut_lazy_annotated  #166 (line in Coconut source)
async def _file(  #166 (line in Coconut source)
    name: bytes,  #167 (line in Coconut source)
    found: FileInfo[T.Any]  #168 (line in Coconut source)
    ) -> Either[CheckError, FileData[T.Any]]:  #169 (line in Coconut source)
    decoded = _coconut_complex_partial(_decoded, {0: "file input", 2: name}, 3, ())  #170 (line in Coconut source)
    return Right(FileData(  #171 (line in Coconut source)
        await decoded("name", name),  #172 (line in Coconut source)
        await decoded("file name", found.fileName),  #173 (line in Coconut source)
        await decoded("content type", found.fileContentType),  #174 (line in Coconut source)
        found.fileContent))  #175 (line in Coconut source)



@do  #179 (line in Coconut source)
@_coconut_lazy_annotated  #180 (line in Coconut source)
async def _from_raw(  #180 (line in Coconut source)
    inputs: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])],  #181 (line in Coconut source)
    files: _coconut.typing.Sequence[File[T.Any]]  #182 (line in Coconut source)
    ) -> Either[CheckError, MultipartData[T.Any]]:  #183 (line in Coconut source)
    got = await asTypeOf(traverse(lambda pair: _input(*pair), inputs), Right([]))  #184 (line in Coconut source)
    return Right(MultipartData(  #185 (line in Coconut source)
        got, await asTypeOf(traverse(lambda pair: _file(*pair), files), Right([]))))  #186 (line in Coconut source)



@_coconut_tco  #190 (line in Coconut source)
def _is_form(ctype: bytes) -> bool:  #190 (line in Coconut source)
    """Whether a request's content type is that of a form (and says what's between its parts)."""  #191 (line in Coconut source)
    kind, attrs = parseContentType(ctype)  #192 (line in Coconut source)
    if TYPE_CHECKING:  #193 (line in Coconut source)
        return kind == b"application/x-www-form-urlencoded" or (  #193 (line in Coconut source)
            kind == b"multipart/form-data"  #194 (line in Coconut source)
            and (isinstance)(lookup(b"boundary", attrs), Just))  #195 (line in Coconut source)
    else:  #193 (line in Coconut source)
        _coconut_tail_operand_0 = kind == b"application/x-www-form-urlencoded"  #193 (line in Coconut source)
        if _coconut_tail_operand_0:  #194 (line in Coconut source)
            return _coconut_tail_operand_0  #194 (line in Coconut source)
        _coconut_tail_operand_0 = kind == b"multipart/form-data"  #194 (line in Coconut source)
        if not _coconut_tail_operand_0:  #195 (line in Coconut source)
            return _coconut_tail_operand_0  #195 (line in Coconut source)
        return _coconut_tail_call_of((isinstance))(lookup(b"boundary", attrs), Just)  #195 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_form)  #190 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _options(part: MultipartFormOf[T.Any, T.Any], context: Context) -> MultipartOptions:  #199 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := next((  #200 (line in Coconut source)
            x for x in context  #202 (line in Coconut source)
            if (isinstance)(x, MultipartOptions) and x.backend is part.backend),  #203 (line in Coconut source)
        None)) is None:  #205 (line in Coconut source)
        return _coconut_tail_call_of(defaultMultipartOptions)(part.backend)  #206 (line in Coconut source)
    return __coconut_none_coalesce_0__  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_options)  #199 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _error(  #209 (line in Coconut source)
    part: T.Any,  #210 (line in Coconut source)
    context: Context,  #211 (line in Coconut source)
    req: Request,  #212 (line in Coconut source)
    message: str,  #213 (line in Coconut source)
    status: Maybe[(_coconut.typing.Tuple[int, str])]=nothing  #214 (line in Coconut source)
    ) -> ServerError:  #215 (line in Coconut source)
    """What the context's ErrorFormatters make of something wrong, but for its status."""  #216 (line in Coconut source)
    formatter = _formatters(context).bodyParserErrorFormatter  #217 (line in Coconut source)
    found = (  #218 (line in Coconut source)
        ServerError(  #219 (line in Coconut source)
            400,  #220 (line in Coconut source)
            "Bad Request",  #221 (line in Coconut source)
            f"Could not decode multipart mime body: {message}".encode())  #222 (line in Coconut source)
        if formatter is ErrorFormatters().bodyParserErrorFormatter  #224 (line in Coconut source)
        else formatter(part, req, message))  #225 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #227 (line in Coconut source)
        found,  #228 (line in Coconut source)
        lambda pair: found._replace(errHTTPCode=pair[0], errReasonPhrase=pair[1]),  #229 (line in Coconut source)
        status)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_error)  #209 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _check_type(part: T.Any, context: Context, req: Request) -> RouteResult[T.Any]:  #234 (line in Coconut source)
    _coconut_where_ctype_0 = fromMaybe(  #242 (line in Coconut source)
        b"application/octet-stream", lookup(hContentType, req.requestHeaders))  #243 (line in Coconut source)


    if _is_form(_coconut_where_ctype_0):  #235 (line in Coconut source)
        return _coconut_tail_call_of(Matched)(())  #235 (line in Coconut source)
    return _coconut_tail_call_of(Fail)(_error(  #235 (line in Coconut source)
        part,  #236 (line in Coconut source)
        context,  #237 (line in Coconut source)
        req,  #238 (line in Coconut source)
        "the content type of the request body is not application/x-www-form-urlencoded or multipart/form-data",  #239 (line in Coconut source)
        Just((415, "Unsupported Media Type"))))  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_type)  #234 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def _check_form(part: T.Any, context: Context, asked: Asked) -> IO[RouteResult[T.Any]]:  #247 (line in Coconut source)
    """What's in the form, as the type that it's for."""  #248 (line in Coconut source)
    options = _options(part, context)  #249 (line in Coconut source)
    back_end = method(part.backend, "__backend__")(  #250 (line in Coconut source)
        options.backendOptions, asked.resources)  #251 (line in Coconut source)
    read = parseRequestBodyEx(options.generalOptions, back_end, asked.request)  #253 (line in Coconut source)

    @_coconut_tco  #255 (line in Coconut source)
    def found(got: Either[RequestParseException, T.Any]) -> RouteResult[T.Any]:  #255 (line in Coconut source)
        form = either(_coconut_base_compose(_limit_of, (LimitError, 0, False), (Left, 0, False)), lambda pair: _from_raw(*pair), got)  #256 (line in Coconut source)
        result = form.__bind__(  #257 (line in Coconut source)
            lambda data: first(ParseError, fromMultipart(part.formType, data)))  #258 (line in Coconut source)
        if isLenient(part.mods):  #260 (line in Coconut source)
            return _coconut_tail_call_of(Matched)(result)  #260 (line in Coconut source)
        return _coconut_tail_call_of(either)(  #260 (line in Coconut source)
            lambda problem: FailFatal(  #261 (line in Coconut source)
                _problem(problem, _coconut_partial(_error, part, context, asked.request))),  #262 (line in Coconut source)
            Matched,  #264 (line in Coconut source)
            result)  #265 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"Either": lambda: Either, "RequestParseException": lambda: RequestParseException, "T": lambda: T, "RouteResult": lambda: RouteResult})  #255 (line in Coconut source)


    return _coconut_tail_call_of(try_(read, RequestParseException).__fmap__)(found)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_form)  #247 (line in Coconut source)


if TYPE_CHECKING:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    def _problem(problem: CheckError, fail: _coconut.typing.Callable[..., ServerError]) -> ServerError:  #271 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #271 (line in Coconut source)
            if _coconut.isinstance(problem, ParseError):  #271 (line in Coconut source)
                pass  #271 (line in Coconut source)
            elif _coconut.isinstance(problem, LimitError):  #271 (line in Coconut source)
                _coconut.match_unhandled(problem)  #271 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = problem[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, LimitExceeded):  #271 (line in Coconut source)
                    pass  #271 (line in Coconut source)
                else:  #271 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #271 (line in Coconut source)
            elif _coconut.isinstance(problem, DecodeError):  #271 (line in Coconut source)
                _coconut.match_unhandled(problem)  #271 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = problem[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, InvalidUtf8):  #271 (line in Coconut source)
                    pass  #271 (line in Coconut source)
                else:  #271 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #271 (line in Coconut source)
            else:  #271 (line in Coconut source)
                _coconut.match_must_be_total(problem)  #271 (line in Coconut source)
        if _coconut.isinstance(problem, ParseError):  #273 (line in Coconut source)
            _coconut_case_message_0 = problem.message  #273 (line in Coconut source)
            return fail(_coconut_case_message_0)  #273 (line in Coconut source)
        if _coconut.isinstance(problem, LimitError) and _coconut.isinstance(problem.limit, LimitExceeded) and _coconut.bool():  #274 (line in Coconut source)
            status = problem.limit.statusOverride  #274 (line in Coconut source)
            _coconut_case_message_1 = problem.limit.limitMessage  #274 (line in Coconut source)
            return fail(_coconut_case_message_1, status)  #274 (line in Coconut source)
        if _coconut.isinstance(problem, DecodeError) and _coconut.isinstance(problem.problem, InvalidUtf8) and _coconut.bool():  #275 (line in Coconut source)
            kind = problem.problem.kind  #275 (line in Coconut source)
            part = problem.problem.part  #275 (line in Coconut source)
            name = problem.problem.iname  #275 (line in Coconut source)
            return fail(f"{part} of {kind} {show(name)} is not valid UTF-8")  #276 (line in Coconut source)


        raise _coconut.NotImplementedError  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    @_coconut_match_params('1 problem, fail', {"problem": 'CheckError', "fail": '_coconut.typing.Callable[..., ServerError]', "return": 'ServerError'})  #271 (line in Coconut source)
    def _problem(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #271 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #271 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #271 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #271 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #271 (line in Coconut source)
        if not _coconut_match_check_1:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #273 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("fail" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #273 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fail")  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ParseError if TYPE_CHECKING or _coconut_type(ParseError) is _coconut_type else _coconut_checkable(ParseError)):  #273 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ParseError and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, ParseError, 'ParseError', 1)  #273 (line in Coconut source)
                    _coconut_match_set_name_fail = _coconut_match_temp_3  #273 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #273 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_4[0]  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_1 = True  #273 (line in Coconut source)
            if _coconut_match_check_1:  #273 (line in Coconut source)
                message = _coconut_match_set_name_message  #273 (line in Coconut source)
                fail = _coconut_match_set_name_fail  #273 (line in Coconut source)

                return _coconut_tail_call_of(fail)(message)  #273 (line in Coconut source)

        if not _coconut_match_check_1:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("fail" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #274 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fail")  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, LimitError if TYPE_CHECKING or _coconut_type(LimitError) is _coconut_type else _coconut_checkable(LimitError)):  #274 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is LimitError and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, LimitError, 'LimitError', 1)  #274 (line in Coconut source)
                    _coconut_match_set_name_fail = _coconut_match_temp_6  #274 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #274 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #274 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, LimitExceeded if TYPE_CHECKING or _coconut_type(LimitExceeded) is _coconut_type else _coconut_checkable(LimitExceeded)):  #274 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is LimitExceeded and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, LimitExceeded, 'LimitExceeded', 2)  #274 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #274 (line in Coconut source)
                                _coconut_match_set_name_status = _coconut_match_temp_9[0]  #274 (line in Coconut source)
                                _coconut_match_set_name_message = _coconut_match_temp_9[1]  #274 (line in Coconut source)
                                if not _coconut_match_kwargs:  #274 (line in Coconut source)
                                    _coconut_match_check_1 = True  #274 (line in Coconut source)
            if _coconut_match_check_1:  #274 (line in Coconut source)
                status = _coconut_match_set_name_status  #274 (line in Coconut source)
                message = _coconut_match_set_name_message  #274 (line in Coconut source)
                fail = _coconut_match_set_name_fail  #274 (line in Coconut source)

                return _coconut_tail_call_of(fail)(message, status)  #274 (line in Coconut source)

        if not _coconut_match_check_1:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("fail" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #275 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fail")  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, DecodeError if TYPE_CHECKING or _coconut_type(DecodeError) is _coconut_type else _coconut_checkable(DecodeError)):  #275 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is DecodeError and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, DecodeError, 'DecodeError', 1)  #275 (line in Coconut source)
                    _coconut_match_set_name_fail = _coconut_match_temp_11  #275 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #275 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12[0]  #275 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_13, InvalidUtf8 if TYPE_CHECKING or _coconut_type(InvalidUtf8) is _coconut_type else _coconut_checkable(InvalidUtf8)):  #275 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is InvalidUtf8 and _coconut.len(_coconut_match_temp_13) == 3 else _coconut_match_data_fields(_coconut_match_temp_13, InvalidUtf8, 'InvalidUtf8', 3)  #275 (line in Coconut source)
                            if _coconut_match_temp_14 is not None:  #275 (line in Coconut source)
                                _coconut_match_set_name_kind = _coconut_match_temp_14[0]  #275 (line in Coconut source)
                                _coconut_match_set_name_part = _coconut_match_temp_14[1]  #275 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_14[2]  #275 (line in Coconut source)
                                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                                    _coconut_match_check_1 = True  #275 (line in Coconut source)
            if _coconut_match_check_1:  #275 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #275 (line in Coconut source)
                part = _coconut_match_set_name_part  #275 (line in Coconut source)
                name = _coconut_match_set_name_name  #275 (line in Coconut source)
                fail = _coconut_match_set_name_fail  #275 (line in Coconut source)

                return _coconut_tail_call_of(fail)(f"{part} of {kind} {show(name)} is not valid UTF-8")  #276 (line in Coconut source)



        if _coconut_match_check_1 is False:  #271 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _problem', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)




@instance(MultipartFormOf)  #279 (line in Coconut source)
class _HasServerMultipart():  #280 (line in Coconut source)
    def __checks__(self: T.Any, context: Context) -> T.List[Check]:  #281 (line in Coconut source)
        return [Check(  #282 (line in Coconut source)
                ContentTypeStage,  #283 (line in Coconut source)
                lambda asked: IO.__pure__(_check_type(self, context, asked.request)),  #284 (line in Coconut source)
                isArgument=False),  #285 (line in Coconut source)
            Check(BodyStage, _coconut_partial(_check_form, self, context))]  #287 (line in Coconut source)


    def __docsFor__(  #290 (line in Coconut source)
        self: T.Any,  #291 (line in Coconut source)
        endpoint: _Docs.Endpoint,  #292 (line in Coconut source)
        action: _Docs.Action,  #293 (line in Coconut source)
        options: DocOptions) -> (  #294 (line in Coconut source)
        _coconut.typing.Tuple[_Docs.Endpoint, _Docs.Action]):  #295 (line in Coconut source)
        return (endpoint,  #296 (line in Coconut source)
            action._replace(notes=[*action.notes, _notes(self.formType, options)]))  #297 (line in Coconut source)


    # Describing one:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #290 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def toMultipartSamples(tp: T.Any) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, MultipartData[T.Any]])]:  #304 (line in Coconut source)
    """
    toMultipartSamples :: ToMultipartSample tag a => Proxy a -> [(Text, MultipartData tag)]
    -- examples for Servant.Docs, each with what it's an example of: define a
    --  static __toMultipartSamples__() method, or the samples that other
    --  formats use are turned into forms
    """  #310 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where___0 = type_parts(tp)  #316 (line in Coconut source)


    if (defines)(_coconut_where_origin_0, "__toMultipartSamples__"):  #313 (line in Coconut source)
        return _coconut_tail_call_of(method(_coconut_where_origin_0, "__toMultipartSamples__"))()  #312 (line in Coconut source)
    return [(about, toMultipart(x)) for about, x in _Docs.toSamples(tp)]  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMultipartSamples)  #304 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def _notes(tp: T.Any, options: DocOptions) -> DocNote:  #319 (line in Coconut source)
    return _coconut_tail_call_of(DocNote)(  #319 (line in Coconut source)
        "Multipart Request Samples", [  #320 (line in Coconut source)
            "This endpoint takes `multipart/form-data` requests. The following is a list of sample requests:",  #322 (line in Coconut source)
            "".join(  #323 (line in Coconut source)
                [_described(*sample) + "\n"  #324 (line in Coconut source)
                for sample in toMultipartSamples(tp)[:options.maxSamples]])])  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_notes)  #319 (line in Coconut source)


def _described(about: str, form: MultipartData[T.Any]) -> str:  #331 (line in Coconut source)
    return (f"- {about}\n"  #332 (line in Coconut source)
        + "    - textual inputs (any `<input>` type but file):\n"  #333 (line in Coconut source)
        + "".join([f"        - *{_coconut_comp_x.iName}*: `{_coconut_comp_x.iValue}`\n" for _coconut_comp_x in form.inputs])  #334 (line in Coconut source)
        + '    - file inputs (any HTML input that looks like `<input type="file" name="somefile" />`):\n'  #335 (line in Coconut source)
        + "".join(  #336 (line in Coconut source)
            [f"        - *{_coconut_comp_x.fdInputName}*, content-type: `{_coconut_comp_x.fdFileCType}`\n"  #337 (line in Coconut source)
            for _coconut_comp_x in form.files]))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #331 (line in Coconut source)


__all__ = [  #343 (line in Coconut source)
    "CheckError",  #344 (line in Coconut source)
    "DecodeError",  #345 (line in Coconut source)
    "defaultMultipartOptions",  #346 (line in Coconut source)
    "defaultTmpBackendOptions",  #347 (line in Coconut source)
    "FileData",  #348 (line in Coconut source)
    "fromMultipart",  #349 (line in Coconut source)
    "genBoundary",  #350 (line in Coconut source)
    "Input",  #351 (line in Coconut source)
    "InvalidUtf8",  #352 (line in Coconut source)
    "LimitError",  #353 (line in Coconut source)
    "LimitExceeded",  #354 (line in Coconut source)
    "lookupAllFiles",  #355 (line in Coconut source)
    "lookupAllInputs",  #356 (line in Coconut source)
    "lookupAllInputsAs",  #357 (line in Coconut source)
    "lookupFile",  #358 (line in Coconut source)
    "lookupInput",  #359 (line in Coconut source)
    "lookupInputAs",  #360 (line in Coconut source)
    "Mem",  #361 (line in Coconut source)
    "MultipartData",  #362 (line in Coconut source)
    "MultipartForm",  #363 (line in Coconut source)
    "MultipartForm_",  #364 (line in Coconut source)
    "MultipartFormOf",  #365 (line in Coconut source)
    "MultipartOptions",  #366 (line in Coconut source)
    "multipartToBody",  #367 (line in Coconut source)
    "ParseError",  #368 (line in Coconut source)
    "Tmp",  #369 (line in Coconut source)
    "TmpBackendOptions",  #370 (line in Coconut source)
    "toMultipart",  #371 (line in Coconut source)
    "toMultipartSamples"]  #372 (line in Coconut source)
