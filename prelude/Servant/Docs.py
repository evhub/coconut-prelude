#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2505dfb6

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Servant/Docs.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.Docs (the servant-docs package): documentation for an API, in Markdown,
with examples of what's sent and what comes back.

    data User(id: int, name: str):
        @staticmethod
        def __toSamples__() -> (str; User)[] = singleSample(User(1, "Ada"))

    user = "users" / Capture("id", int) / Get([JSON], User)

    putStr(markdown(docsWith(
        defaultDocOptions._replace(described=[
            (Capture("id", int), DocCapture("id", "the number of the user")),
        ]),
        [DocIntro("Users", ["What there is to know about them."])],
        extraInfo(user, defAction._replace(notes=[DocNote("Names", ["Not everyone has one."])])),
        user,
    )))

The examples are of types that have a __toSamples__ (or an @instance for it),
such as User. If all of a type's fields have some, it does too. In Haskell, what
captures and parameters are for comes from instances too, but here they're in
DocOptions, by what they're for: a capture, a query parameter or flag, a
fragment, or a kind of authentication.

This is best imported qualified, since it has an Endpoint, an API, and a
Response of its own. For a part of a route that you've made, define
    def __docsFor__(self, endpoint: Endpoint, action: Action, options: DocOptions) -> (Endpoint; Action)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #31 (line in Coconut source)
    import typing as T  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    try:  #31 (line in Coconut source)
        T = _coconut.typing  #31 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #31 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #31 (line in Coconut source)
from collections import abc as _abc  #32 (line in Coconut source)
from itertools import islice as _islice  #33 (line in Coconut source)

from prelude.base.classes import mappend  #35 (line in Coconut source)
from prelude.base.deriving import Bounded  #36 (line in Coconut source)
from prelude.base.deriving import constructors_of  #36 (line in Coconut source)
from prelude.base.deriving import deriving  #36 (line in Coconut source)
from prelude.base.deriving import Enum  #36 (line in Coconut source)
from prelude.base.deriving import Ord  #36 (line in Coconut source)
from prelude.base.deriving import Read  #36 (line in Coconut source)
from prelude.base.instances import defines  #37 (line in Coconut source)
from prelude.base.instances import method  #37 (line in Coconut source)
from prelude.base.instances import noInstance  #37 (line in Coconut source)
from prelude.base.show import show  #38 (line in Coconut source)
from prelude.base.types import EQ  #39 (line in Coconut source)
from prelude.base.types import GT  #39 (line in Coconut source)
from prelude.base.types import Just  #39 (line in Coconut source)
from prelude.base.types import LT  #39 (line in Coconut source)
from prelude.base.types import Maybe  #39 (line in Coconut source)
from prelude.base.types import Ordering  #39 (line in Coconut source)
from prelude.base.types import maybe  #39 (line in Coconut source)
from prelude.base.types import nothing  #39 (line in Coconut source)
from prelude.Data.Aeson import encodePretty  #40 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #41 (line in Coconut source)
from prelude.Data.List import lookup  #42 (line in Coconut source)
from prelude.Network.HTTP.Media import MediaType  #43 (line in Coconut source)
from prelude.Network.HTTP.Media import renderHeader  #43 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import renderStdMethod  #45 (line in Coconut source)
import prelude.Servant.API.Internal as _A  #46 (line in Coconut source)
from prelude.Servant.API.Internal import Api  #47 (line in Coconut source)
from prelude.Servant.API.Internal import routesOf  #47 (line in Coconut source)
from prelude.Servant.API.Internal import Several  #47 (line in Coconut source)
from prelude.Servant.API.Internal import Under  #47 (line in Coconut source)
from prelude.Servant.API.ContentTypes import allMime  #48 (line in Coconut source)
from prelude.Servant.API.ContentTypes import ContentTypes  #48 (line in Coconut source)
from prelude.Servant.API.ContentTypes import JSON  #48 (line in Coconut source)
from prelude.Servant.API.ContentTypes import NoContent  #48 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import HeadersOf  #49 (line in Coconut source)
from prelude.Servant.Auth import Auth  #50 (line in Coconut source)
from prelude.Servant.Auth import BasicAuth  #50 (line in Coconut source)
from prelude.Servant.Auth import Cookie  #50 (line in Coconut source)
from prelude.Servant.Auth import JWT  #50 (line in Coconut source)
from prelude.typevars import TypeForm  #51 (line in Coconut source)
from prelude.util import field_types  #52 (line in Coconut source)
from prelude.util import type_parts  #52 (line in Coconut source)
from prelude.Web.HttpApiData import toHeader  #53 (line in Coconut source)


# What there is to say:


@deriving(Ord)  #59 (line in Coconut source)
class Endpoint(_coconut.NamedTuple("Endpoint", [("path", 'T.Tuple[str, ...]'), ("method", 'bytes')])):  #60 (line in Coconut source)
    """
    data Endpoint = Endpoint {_path :: [String], _method :: Method}
    -- it's shown as "GET" /users/:id
    """  #64 (line in Coconut source)

    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('path', 'method')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        path: T.Tuple[str, ...]  #60 (line in Coconut source)
        method: bytes  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, method,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    def __new__(cls, path: T.Tuple[str, ...]=(), method: bytes=b"GET"):  #60 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (path, method))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #60 (line in Coconut source)
        _field_defaults = {"path": __new__.__defaults__[0], "method": __new__.__defaults__[1]}  #60 (line in Coconut source)

    def __repr__(self) -> str:  #66 (line in Coconut source)
        return f'"{self.method.decode()}" {showPath(self.path)}'  #66 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'method'))  #66 (line in Coconut source)

def showPath(path: _coconut.typing.Sequence[str]) -> str:  #69 (line in Coconut source)
    """
    showPath :: [String] -> String
    """  #72 (line in Coconut source)
    return "".join(["/" + name for name in path]) or "/"  #73 (line in Coconut source)


#: defEndpoint :: Endpoint
if not TYPE_CHECKING: _coconut_lazy_annotate_def(showPath)  #69 (line in Coconut source)


defEndpoint: Endpoint = Endpoint()  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


class DocCapture(_coconut.NamedTuple("DocCapture", [("capSymbol", 'str'), ("capDesc", 'str')])):  #80 (line in Coconut source)
    """
    data DocCapture = DocCapture {_capSymbol :: String, _capDesc :: String}
    """  #83 (line in Coconut source)


    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('capSymbol', 'capDesc')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        capSymbol: str  #80 (line in Coconut source)
        capDesc: str  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (capSymbol, capDesc,) = _coconut.data_field_getters(2)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('capSymbol', 'capDesc'))  #80 (line in Coconut source)

class _coconut_union_ParamKind(_coconut.union_base):  #86 (line in Coconut source)
    """
    data ParamKind = Normal | List | Flag
    -- for a QueryParam, QueryParams, or QueryFlag
    """  #90 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Normal], _coconut.typing.Type[List], _coconut.typing.Type[Flag]], ...]]'  #86 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ParamKind]]'  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        _coconut_union_variants = ('Normal', 'List', 'Flag')  #86 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ParamKind = _coconut.class_named(_coconut_py_str('ParamKind'))(_coconut_union_ParamKind)  #86 (line in Coconut source)
class Normal(_coconut_union_ParamKind, _coconut.collections.namedtuple("Normal", ()), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ()  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

class List(_coconut_union_ParamKind, _coconut.collections.namedtuple("List", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)

class Flag(_coconut_union_ParamKind, _coconut.collections.namedtuple("Flag", ()), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ()  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)



if TYPE_CHECKING:  #86 (line in Coconut source)
    ParamKind: _coconut.typing.TypeAlias = Normal | List | Flag  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    _coconut_union_ParamKind.__union_variants__ = (Normal, List, Flag)  #86 (line in Coconut source)
    _coconut_union_ParamKind.__union__ = _coconut_union_ParamKind  #86 (line in Coconut source)
    ParamKind = _coconut_union_ParamKind  #86 (line in Coconut source)

class DocQueryParam(_coconut.NamedTuple("DocQueryParam", [("paramName", 'str'), ("paramValues", '_coconut.typing.Sequence[str]'), ("paramDesc", 'str'), ("paramKind", 'ParamKind')])):  #96 (line in Coconut source)
    """
    data DocQueryParam = DocQueryParam {_paramName :: String, _paramValues :: [String], _paramDesc :: String, _paramKind :: ParamKind}
    -- paramValues are examples, or all of them if there are only a few
    """  #105 (line in Coconut source)


    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('paramName', 'paramValues', 'paramDesc', 'paramKind')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        paramName: str  #96 (line in Coconut source)
        paramValues: _coconut.typing.Sequence[str]  #96 (line in Coconut source)
        paramDesc: str  #96 (line in Coconut source)
        paramKind: ParamKind  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName, paramValues, paramDesc, paramKind,) = _coconut.data_field_getters(4)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    def __new__(cls,  #96 (line in Coconut source)
        paramName: str,  #97 (line in Coconut source)
        paramValues: _coconut.typing.Sequence[str],  #98 (line in Coconut source)
        paramDesc: str,  #99 (line in Coconut source)
        paramKind: ParamKind=Normal()):  #100 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (paramName, paramValues, paramDesc, paramKind))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #96 (line in Coconut source)
        _field_defaults = {"paramKind": __new__.__defaults__[0]}  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName', 'paramValues', 'paramDesc', 'paramKind'))  #96 (line in Coconut source)

class DocFragment(_coconut.NamedTuple("DocFragment", [("fragSymbol", 'str'), ("fragDesc", 'str')])):  #108 (line in Coconut source)
    """
    data DocFragment = DocFragment {_fragSymbol :: String, _fragDesc :: String}
    """  #111 (line in Coconut source)


    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('fragSymbol', 'fragDesc')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        fragSymbol: str  #108 (line in Coconut source)
        fragDesc: str  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fragSymbol, fragDesc,) = _coconut.data_field_getters(2)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fragSymbol', 'fragDesc'))  #108 (line in Coconut source)

class DocIntro(_coconut.NamedTuple("DocIntro", [("introTitle", 'str'), ("introBody", '_coconut.typing.Sequence[str]')])):  #114 (line in Coconut source)
    """
    data DocIntro = DocIntro {_introTitle :: String, _introBody :: [String]}
    -- a section to start with, and its paragraphs
    """  #118 (line in Coconut source)


    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('introTitle', 'introBody')  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        introTitle: str  #114 (line in Coconut source)
        introBody: _coconut.typing.Sequence[str]  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (introTitle, introBody,) = _coconut.data_field_getters(2)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('introTitle', 'introBody'))  #114 (line in Coconut source)

class DocAuthentication(_coconut.NamedTuple("DocAuthentication", [("authIntro", 'str'), ("authDataRequired", 'str')])):  #121 (line in Coconut source)
    """
    data DocAuthentication = DocAuthentication {_authIntro :: String, _authDataRequired :: String}
    """  #124 (line in Coconut source)


    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('authIntro', 'authDataRequired')  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        authIntro: str  #121 (line in Coconut source)
        authDataRequired: str  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authIntro, authDataRequired,) = _coconut.data_field_getters(2)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authIntro', 'authDataRequired'))  #121 (line in Coconut source)

class DocNote(_coconut.NamedTuple("DocNote", [("noteTitle", 'str'), ("noteBody", '_coconut.typing.Sequence[str]')])):  #127 (line in Coconut source)
    """
    data DocNote = DocNote {_noteTitle :: String, _noteBody :: [String]}
    """  #130 (line in Coconut source)


    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('noteTitle', 'noteBody')  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        noteTitle: str  #127 (line in Coconut source)
        noteBody: _coconut.typing.Sequence[str]  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (noteTitle, noteBody,) = _coconut.data_field_getters(2)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('noteTitle', 'noteBody'))  #127 (line in Coconut source)

if TYPE_CHECKING:  #133 (line in Coconut source)
    _Body = _coconut.TypeAliasType("_Body", '(_coconut.typing.Tuple[str, MediaType, bytes])')  # type: _coconut.typing.TypeAlias  #133 (line in Coconut source)
else:  #133 (line in Coconut source)
    _Body = _coconut_type_alias('_Body', '(_coconut.typing.Tuple[str, MediaType, bytes])', _coconut.globals())  #133 (line in Coconut source)



class Response(_coconut.NamedTuple("Response", [("respStatus", 'int'), ("respTypes", '_coconut.typing.Sequence[MediaType]'), ("respBody", '_coconut.typing.Sequence[_Body]'), ("respHeaders", '_coconut.typing.Sequence[Header]')])):  #136 (line in Coconut source)
    """
    data Response = Response {_respStatus :: Int, _respTypes :: [MediaType], _respBody :: [(Text, MediaType, ByteString)], _respHeaders :: [Header]}
    -- each example has a few words on when it's what you get
    """  #145 (line in Coconut source)


    #: defResponse :: Response
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('respStatus', 'respTypes', 'respBody', 'respHeaders')  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        respStatus: int  #136 (line in Coconut source)
        respTypes: _coconut.typing.Sequence[MediaType]  #136 (line in Coconut source)
        respBody: _coconut.typing.Sequence[_Body]  #136 (line in Coconut source)
        respHeaders: _coconut.typing.Sequence[Header]  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (respStatus, respTypes, respBody, respHeaders,) = _coconut.data_field_getters(4)  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)
    def __new__(cls,  #136 (line in Coconut source)
        respStatus: int=200,  #137 (line in Coconut source)
        respTypes: _coconut.typing.Sequence[MediaType]=(),  #138 (line in Coconut source)
        respBody: _coconut.typing.Sequence[_Body]=(),  #139 (line in Coconut source)
        respHeaders: _coconut.typing.Sequence[Header]=()):  #140 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (respStatus, respTypes, respBody, respHeaders))  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #136 (line in Coconut source)
        _field_defaults = {"respStatus": __new__.__defaults__[0], "respTypes": __new__.__defaults__[1], "respBody": __new__.__defaults__[2], "respHeaders": __new__.__defaults__[3]}  #136 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('respStatus', 'respTypes', 'respBody', 'respHeaders'))  #136 (line in Coconut source)

defResponse: Response = Response()  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)


def combineResponse(res: Response, other: Response) -> Response:  #152 (line in Coconut source)
    """
    combineResponse :: Response -> Response -> Response
    -- with the first one's status
    """  #156 (line in Coconut source)
    return Response(  #157 (line in Coconut source)
        res.respStatus,  #158 (line in Coconut source)
        (*res.respTypes, *other.respTypes),  #159 (line in Coconut source)
        (*res.respBody, *other.respBody),  #160 (line in Coconut source)
        (*res.respHeaders, *other.respHeaders))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(combineResponse)  #152 (line in Coconut source)


class Action(_coconut.NamedTuple("Action", [("authInfo", '_coconut.typing.Sequence[DocAuthentication]'), ("captures", '_coconut.typing.Sequence[DocCapture]'), ("headers", '_coconut.typing.Sequence[Header]'), ("params", '_coconut.typing.Sequence[DocQueryParam]'), ("fragment", 'Maybe[DocFragment]'), ("notes", '_coconut.typing.Sequence[DocNote]'), ("rqtypes", '_coconut.typing.Sequence[MediaType]'), ("rqbody", '_coconut.typing.Sequence[_Body]'), ("response", 'Response')])):  #165 (line in Coconut source)
    """
    data Action = Action {_authInfo :: [DocAuthentication], _captures :: [DocCapture], _headers :: [Header], _params :: [DocQueryParam], _fragment :: Maybe DocFragment, _notes :: [DocNote], _rqtypes :: [MediaType], _rqbody :: [(Text, MediaType, ByteString)], _response :: Response}
    -- all that there is to say about an Endpoint
    """  #179 (line in Coconut source)


    #: defAction :: Action
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('authInfo', 'captures', 'headers', 'params', 'fragment', 'notes', 'rqtypes', 'rqbody', 'response')  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        authInfo: _coconut.typing.Sequence[DocAuthentication]  #165 (line in Coconut source)
        captures: _coconut.typing.Sequence[DocCapture]  #165 (line in Coconut source)
        headers: _coconut.typing.Sequence[Header]  #165 (line in Coconut source)
        params: _coconut.typing.Sequence[DocQueryParam]  #165 (line in Coconut source)
        fragment: Maybe[DocFragment]  #165 (line in Coconut source)
        notes: _coconut.typing.Sequence[DocNote]  #165 (line in Coconut source)
        rqtypes: _coconut.typing.Sequence[MediaType]  #165 (line in Coconut source)
        rqbody: _coconut.typing.Sequence[_Body]  #165 (line in Coconut source)
        response: Response  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authInfo, captures, headers, params, fragment, notes, rqtypes, rqbody, response,) = _coconut.data_field_getters(9)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    def __new__(cls,  #165 (line in Coconut source)
        authInfo: _coconut.typing.Sequence[DocAuthentication]=(),  #166 (line in Coconut source)
        captures: _coconut.typing.Sequence[DocCapture]=(),  #167 (line in Coconut source)
        headers: _coconut.typing.Sequence[Header]=(),  #168 (line in Coconut source)
        params: _coconut.typing.Sequence[DocQueryParam]=(),  #169 (line in Coconut source)
        fragment: Maybe[DocFragment]=nothing,  #170 (line in Coconut source)
        notes: _coconut.typing.Sequence[DocNote]=(),  #171 (line in Coconut source)
        rqtypes: _coconut.typing.Sequence[MediaType]=(),  #172 (line in Coconut source)
        rqbody: _coconut.typing.Sequence[_Body]=(),  #173 (line in Coconut source)
        response: Response=defResponse):  #174 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (authInfo, captures, headers, params, fragment, notes, rqtypes, rqbody, response))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #165 (line in Coconut source)
        _field_defaults = {"authInfo": __new__.__defaults__[0], "captures": __new__.__defaults__[1], "headers": __new__.__defaults__[2], "params": __new__.__defaults__[3], "fragment": __new__.__defaults__[4], "notes": __new__.__defaults__[5], "rqtypes": __new__.__defaults__[6], "rqbody": __new__.__defaults__[7], "response": __new__.__defaults__[8]}  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authInfo', 'captures', 'headers', 'params', 'fragment', 'notes', 'rqtypes', 'rqbody', 'response'))  #165 (line in Coconut source)

defAction: Action = Action()  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _adding(action: Action, **more: T.Any) -> Action:  #186 (line in Coconut source)
    return _coconut_tail_call_of(action._replace)(**{  #186 (line in Coconut source)
        name: (*getattr(action, name), *xs) for name, xs in more.items()})  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_adding)  #186 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def combineAction(action: Action, other: Action) -> Action:  #191 (line in Coconut source)
    """
    combineAction :: Action -> Action -> Action
    -- with the first one's status and fragment
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(_adding(action, **{  #196 (line in Coconut source)
        name: getattr(other, name)  #197 (line in Coconut source)
        for name in Action._fields  #198 (line in Coconut source)
        if name not in ("fragment", "response")  #199 (line in Coconut source)
        })._replace)(  #200 (line in Coconut source)
        fragment=other.fragment if action.fragment == nothing else action.fragment,  #201 (line in Coconut source)
        response=combineResponse(action.response, other.response))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(combineAction)  #191 (line in Coconut source)


if TYPE_CHECKING:  #206 (line in Coconut source)
    _Endpoints = _coconut.TypeAliasType("_Endpoints", 'T.Mapping[Endpoint, Action]')  # type: _coconut.typing.TypeAlias  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    _Endpoints = _coconut_type_alias('_Endpoints', 'T.Mapping[Endpoint, Action]', _coconut.globals())  #206 (line in Coconut source)



@_coconut_tco  #209 (line in Coconut source)
def _combined(endpoints: _Endpoints, others: _Endpoints) -> _Endpoints:  #209 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #209 (line in Coconut source)
        **endpoints, **{  #210 (line in Coconut source)
            key: combineAction(endpoints[key], action) if key in endpoints else action  #212 (line in Coconut source)
            for key, action in others.items()}})  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #209 (line in Coconut source)


class API(_coconut.NamedTuple("API", [("apiIntros", '_coconut.typing.Sequence[DocIntro]'), ("apiEndpoints", '_Endpoints')])):  #218 (line in Coconut source)
    """
    data API = API {_apiIntros :: [DocIntro], _apiEndpoints :: HashMap Endpoint Action}
    """  #221 (line in Coconut source)

    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('apiIntros', 'apiEndpoints')  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        apiIntros: _coconut.typing.Sequence[DocIntro]  #218 (line in Coconut source)
        apiEndpoints: _Endpoints  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (apiIntros, apiEndpoints,) = _coconut.data_field_getters(2)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)
    def __new__(cls, apiIntros: _coconut.typing.Sequence[DocIntro]=(), apiEndpoints: _Endpoints=frozendict()):  #218 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (apiIntros, apiEndpoints))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #218 (line in Coconut source)
        _field_defaults = {"apiIntros": __new__.__defaults__[0], "apiEndpoints": __new__.__defaults__[1]}  #218 (line in Coconut source)

    def __mappend__(self, other: API) -> API:  #223 (line in Coconut source)
        return API(  #223 (line in Coconut source)
            (*self.apiIntros, *other.apiIntros),  #224 (line in Coconut source)
            _combined(self.apiEndpoints, other.apiEndpoints))  #225 (line in Coconut source)


    @staticmethod  #228 (line in Coconut source)
    def __mempty__() -> API:  #229 (line in Coconut source)
        return API()  #229 (line in Coconut source)


    #: emptyAPI :: API

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('apiIntros', 'apiEndpoints'))  #229 (line in Coconut source)

emptyAPI: API = API()  #233 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)


def single(endpoint: Endpoint, action: Action) -> API:  #236 (line in Coconut source)
    """
    single :: Endpoint -> Action -> API
    """  #239 (line in Coconut source)
    return API((), frozendict({endpoint: action}))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #236 (line in Coconut source)


class ExtraInfo(_coconut.NamedTuple("ExtraInfo", [("endpoints", '_Endpoints')])):  #243 (line in Coconut source)
    """
    newtype ExtraInfo api = ExtraInfo (HashMap Endpoint Action)
    """  #246 (line in Coconut source)

    __slots__ = ()  #243 (line in Coconut source)
    _coconut_is_data = True  #243 (line in Coconut source)
    __match_args__ = ('endpoints',)  #243 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #243 (line in Coconut source)
    def __eq__(self, other):  #243 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #243 (line in Coconut source)
    def __hash__(self):  #243 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #243 (line in Coconut source)
    if not TYPE_CHECKING:  #243 (line in Coconut source)
        endpoints: _Endpoints  #243 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #243 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #243 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #243 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #243 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #243 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (endpoints,) = _coconut.data_field_getters(1)  #243 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #243 (line in Coconut source)
    def __new__(cls, endpoints: _Endpoints=frozendict()):  #243 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (endpoints,))  #243 (line in Coconut source)
    if not TYPE_CHECKING:  #243 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #243 (line in Coconut source)
        _field_defaults = {"endpoints": __new__.__defaults__[0]}  #243 (line in Coconut source)

    def __mappend__(self, other: ExtraInfo) -> ExtraInfo:  #248 (line in Coconut source)
        return ExtraInfo(  #248 (line in Coconut source)
            _combined(self.endpoints, other.endpoints))  #249 (line in Coconut source)


    @staticmethod  #252 (line in Coconut source)
    def __mempty__() -> ExtraInfo:  #253 (line in Coconut source)
        return ExtraInfo()  #253 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('endpoints',))  #253 (line in Coconut source)

if TYPE_CHECKING:  #256 (line in Coconut source)
    Description = _coconut.TypeAliasType("Description", '_coconut.typing.Union[DocCapture, DocQueryParam, DocFragment, DocAuthentication]')  # type: _coconut.typing.TypeAlias  #256 (line in Coconut source)
else:  #256 (line in Coconut source)
    Description = _coconut_type_alias('Description', '_coconut.typing.Union[DocCapture, DocQueryParam, DocFragment, DocAuthentication]', _coconut.globals())  #256 (line in Coconut source)



class DocOptions(_coconut.NamedTuple("DocOptions", [("maxSamples", 'int'), ("described", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Union[Api[T.Any, T.Any], _A.Combinator[T.Any, T.Any]], Description])]')])):  #259 (line in Coconut source)
    """
    data DocOptions = DocOptions {_maxSamples :: Int}
    -- maxSamples is how many examples there can be of each body, and described
    --  what the parts of routes are for (which Haskell has ToCapture, ToParam,
    --  ToFragment, and ToAuthInfo for)
    """  #268 (line in Coconut source)


    #: defaultDocOptions :: DocOptions
    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ('maxSamples', 'described')  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        maxSamples: int  #259 (line in Coconut source)
        described: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Union[Api[T.Any, T.Any], _A.Combinator[T.Any, T.Any]], Description])]  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSamples, described,) = _coconut.data_field_getters(2)  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)
    def __new__(cls,  #259 (line in Coconut source)
        maxSamples: int=5,  #260 (line in Coconut source)
        described: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Union[Api[T.Any, T.Any], _A.Combinator[T.Any, T.Any]], Description])]=()):  #261 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSamples, described))  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #259 (line in Coconut source)
        _field_defaults = {"maxSamples": __new__.__defaults__[0], "described": __new__.__defaults__[1]}  #259 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSamples', 'described'))  #259 (line in Coconut source)

defaultDocOptions: DocOptions = DocOptions()  #272 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #272 (line in Coconut source)


# Samples:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #278 (line in Coconut source)
if TYPE_CHECKING:  #278 (line in Coconut source)
    Samples = _coconut.TypeAliasType("Samples", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut_typevar_A_0])]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #278 (line in Coconut source)
else:  #278 (line in Coconut source)
    Samples = _coconut_type_alias('Samples', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut_typevar_A_0])]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #278 (line in Coconut source)


# more than anyone would read
_ENOUGH = 100  #281 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def toSamples(tp: TypeForm[_coconut_typevar_A_1]) -> Samples[_coconut_typevar_A_1]:  #284 (line in Coconut source)
    """
    toSamples :: ToSample a => Proxy a -> [(Text, a)]
    -- some values of a type, and a few words (or "") on when they're what you
    --  get. Define a __toSamples__, a static or class method that's given the
    --  type's arguments, or an @instance with one, such as for int:

        @instance(int)
        class IntSamples:
            @staticmethod
            def __toSamples__() = samples([1, 2])

    -- Any other data type's are made from its fields', and a list's is of all
    --  of its elements'. (In Haskell, it's of any number of them.)
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(_samples)(tp, ())  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSamples)  #284 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _samples(tp: T.Any, within: T.Tuple[T.Any, ...]) -> T.Any:  #302 (line in Coconut source)
    # (a type that's inside of itself has to end somewhere)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #309 (line in Coconut source)


    if within.count(tp) > 1:  #306 (line in Coconut source)
        return []  #306 (line in Coconut source)
    return _coconut_tail_call_of(_samples_of)(_coconut_where_origin_0, _coconut_where_args_0, tp, _coconut_complex_partial(_samples, {1: (*within, tp)}, 2, ()))  #307 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_samples)  #302 (line in Coconut source)


if TYPE_CHECKING:  #312 (line in Coconut source)
    @_coconut_tco  #312 (line in Coconut source)
    def _samples_of(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, inside: _coconut.typing.Callable[[T.Any], Samples[T.Any]]) -> Samples[T.Any]:  #312 (line in Coconut source)

        _coconut_case_item_0 = origin  #319 (line in Coconut source)
        if _coconut.bool():  #319 (line in Coconut source)
            return samples([False, True])  #319 (line in Coconut source)
        _coconut_case_origin_0 = origin  #320 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__toSamples__"):  #325 (line in Coconut source)
            return method(_coconut_case_origin_0, "__toSamples__")(*args)  #326 (line in Coconut source)
        if origin is None:  #327 (line in Coconut source)
            return singleSample(None)  #327 (line in Coconut source)
        _coconut_case_item_1 = origin  #328 (line in Coconut source)
        if _coconut.bool():  #328 (line in Coconut source)
            return singleSample(None)  #328 (line in Coconut source)
        _coconut_case_item_2 = origin  #329 (line in Coconut source)
        if _coconut.bool():  #329 (line in Coconut source)
            return samples([LT(), EQ(), GT()])  #329 (line in Coconut source)
        if _coconut.bool():  #330 (line in Coconut source)
            return [found for arg in args for found in inside(arg)]  #330 (line in Coconut source)
        _coconut_case_item_3 = origin  #331 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #331 (line in Coconut source)
        _coconut_case_item_4 = args  #331 (line in Coconut source)
        if _coconut.bool():  #331 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #331 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #331 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #331 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #331 (line in Coconut source)
            return _all_of(tuple, inside(_coconut_case_tp_0))  #331 (line in Coconut source)
        _coconut_case_item_6 = origin  #332 (line in Coconut source)
        if _coconut.bool():  #332 (line in Coconut source)
            return _products(  #332 (line in Coconut source)
                lambda *xs: xs, [inside(arg) for arg in args])  #333 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #335 (line in Coconut source)
        _coconut_case_item_7 = args  #335 (line in Coconut source)
        if _coconut.bool():  #335 (line in Coconut source)
            _coconut_case_origin_1 = _coconut_sentinel  #335 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #335 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 1  #335 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #335 (line in Coconut source)
            if _coconut_case_origin_1 in (list, _abc.Sequence, _abc.Iterable):  #340 (line in Coconut source)
                return _all_of(list, inside(_coconut_case_tp_1))  #341 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_case_args_0 = _coconut_sentinel  #342 (line in Coconut source)
        if constructors_of(_coconut_case_origin_2):  #342 (line in Coconut source)
            return _sums([  #342 (line in Coconut source)
                _products(  #343 (line in Coconut source)
                    con, [inside(field) for field in field_types(con, _coconut_case_args_0, _coconut_case_origin_2).values()])  #344 (line in Coconut source)
                for con in constructors_of(_coconut_case_origin_2)])  #346 (line in Coconut source)
        return noInstance("ToSample", tp)  #348 (line in Coconut source)


else:  #312 (line in Coconut source)
    @_coconut_tco  #312 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, inside', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "inside": '_coconut.typing.Callable[[T.Any], Samples[T.Any]]', "return": 'Samples[T.Any]'})  #312 (line in Coconut source)
    def _samples_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #312 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #312 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #312 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #312 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #312 (line in Coconut source)
        if not _coconut_match_check_0:  #319 (line in Coconut source)
            if _coconut_match_args_len == 4:  #319 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #319 (line in Coconut source)
                    if not _coconut_match_kwargs:  #319 (line in Coconut source)
                        _coconut_match_check_0 = True  #319 (line in Coconut source)
            if _coconut_match_check_0:  #319 (line in Coconut source)

                return _coconut_tail_call_of(samples)([False, True])  #319 (line in Coconut source)

        if not _coconut_match_check_0:  #320 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #320 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #320 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #320 (line in Coconut source)
                if not _coconut_match_kwargs:  #320 (line in Coconut source)
                    _coconut_match_check_0 = True  #320 (line in Coconut source)
            if _coconut_match_check_0:  #320 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #320 (line in Coconut source)
                args = _coconut_match_set_name_args  #320 (line in Coconut source)
                if (defines)(origin, "__toSamples__"):  #325 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__toSamples__"))(*args)  #326 (line in Coconut source)
                else:  #325 (line in Coconut source)
                    _coconut_match_check_0 = False  #320 (line in Coconut source)

        if not _coconut_match_check_0:  #327 (line in Coconut source)
            if _coconut_match_args_len == 4:  #327 (line in Coconut source)
                if _coconut_match_args[0] is None:  #327 (line in Coconut source)
                    if not _coconut_match_kwargs:  #327 (line in Coconut source)
                        _coconut_match_check_0 = True  #327 (line in Coconut source)
            if _coconut_match_check_0:  #327 (line in Coconut source)

                return _coconut_tail_call_of(singleSample)(None)  #327 (line in Coconut source)

        if not _coconut_match_check_0:  #328 (line in Coconut source)
            if _coconut_match_args_len == 4:  #328 (line in Coconut source)
                if _coconut_match_args[0] == type(None):  #328 (line in Coconut source)
                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                        _coconut_match_check_0 = True  #328 (line in Coconut source)
            if _coconut_match_check_0:  #328 (line in Coconut source)

                return _coconut_tail_call_of(singleSample)(None)  #328 (line in Coconut source)

        if not _coconut_match_check_0:  #329 (line in Coconut source)
            if _coconut_match_args_len == 4:  #329 (line in Coconut source)
                if _coconut_match_args[0] == Ordering:  #329 (line in Coconut source)
                    if not _coconut_match_kwargs:  #329 (line in Coconut source)
                        _coconut_match_check_0 = True  #329 (line in Coconut source)
            if _coconut_match_check_0:  #329 (line in Coconut source)

                return _coconut_tail_call_of(samples)([LT(), EQ(), GT()])  #329 (line in Coconut source)

        if not _coconut_match_check_0:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #330 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #330 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #330 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #330 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_0  #330 (line in Coconut source)
                    if not _coconut_match_kwargs:  #330 (line in Coconut source)
                        _coconut_match_check_0 = True  #330 (line in Coconut source)
            if _coconut_match_check_0:  #330 (line in Coconut source)
                args = _coconut_match_set_name_args  #330 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #330 (line in Coconut source)

                return [found for arg in args for found in inside(arg)]  #330 (line in Coconut source)

        if not _coconut_match_check_0:  #331 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #331 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #331 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #331 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #331 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #331 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2) and (_coconut_match_temp_1[1] == Ellipsis):  #331 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_1[0]  #331 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_2  #331 (line in Coconut source)
                        if not _coconut_match_kwargs:  #331 (line in Coconut source)
                            _coconut_match_check_0 = True  #331 (line in Coconut source)
            if _coconut_match_check_0:  #331 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #331 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #331 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #331 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (tp, ==Ellipsis), _, inside)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #331 (line in Coconut source)

                return _coconut_tail_call_of(_all_of)(tuple, inside(tp))  #331 (line in Coconut source)

        if not _coconut_match_check_0:  #332 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #332 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #332 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #332 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #332 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #332 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_3  #332 (line in Coconut source)
                    if not _coconut_match_kwargs:  #332 (line in Coconut source)
                        _coconut_match_check_0 = True  #332 (line in Coconut source)
            if _coconut_match_check_0:  #332 (line in Coconut source)
                args = _coconut_match_set_name_args  #332 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #332 (line in Coconut source)

                return _coconut_tail_call_of(_products)(  #332 (line in Coconut source)
                    lambda *xs: xs, [inside(arg) for arg in args])  #333 (line in Coconut source)

        if not _coconut_match_check_0:  #335 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #335 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #335 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #335 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #335 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #335 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 1):  #335 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_4[0]  #335 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_5  #335 (line in Coconut source)
                    if not _coconut_match_kwargs:  #335 (line in Coconut source)
                        _coconut_match_check_0 = True  #335 (line in Coconut source)
            if _coconut_match_check_0:  #335 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #335 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #335 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #335 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #340 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #335 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (tp,), _, inside, if origin in (list, _abc.Sequence, _abc.Iterable))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #335 (line in Coconut source)

                    return _coconut_tail_call_of(_all_of)(list, inside(tp))  #341 (line in Coconut source)
                else:  #340 (line in Coconut source)
                    _coconut_match_check_0 = False  #335 (line in Coconut source)

        if not _coconut_match_check_0:  #342 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #342 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #342 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #342 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #342 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #342 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_temp_6  #342 (line in Coconut source)
                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                    _coconut_match_check_0 = True  #342 (line in Coconut source)
            if _coconut_match_check_0:  #342 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #342 (line in Coconut source)
                args = _coconut_match_set_name_args  #342 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #342 (line in Coconut source)
                if constructors_of(origin):  #342 (line in Coconut source)

                    return _coconut_tail_call_of(_sums)([  #342 (line in Coconut source)
                        _products(  #343 (line in Coconut source)
                            con, [inside(field) for field in field_types(con, args, origin).values()])  #344 (line in Coconut source)
                        for con in constructors_of(origin)])  #346 (line in Coconut source)
                else:  #342 (line in Coconut source)
                    _coconut_match_check_0 = False  #342 (line in Coconut source)

        if not _coconut_match_check_0:  #348 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #348 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #348 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #348 (line in Coconut source)
                if not _coconut_match_kwargs:  #348 (line in Coconut source)
                    _coconut_match_check_0 = True  #348 (line in Coconut source)
            if _coconut_match_check_0:  #348 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #348 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToSample", tp)  #348 (line in Coconut source)



        if _coconut_match_check_0 is False:  #312 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _samples_of', _coconut_match_args, _coconut_match_kwargs)  #312 (line in Coconut source)




@_coconut_tco  #351 (line in Coconut source)
def _all_of(make: T.Any, found: Samples[T.Any]) -> Samples[T.Any]:  #351 (line in Coconut source)
    return _coconut_tail_call_of(singleSample)(  #351 (line in Coconut source)
        make((x for _, x in found)))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #351 (line in Coconut source)


def _products(make: T.Any, fields: _coconut.typing.Sequence[Samples[T.Any]]) -> Samples[T.Any]:  #356 (line in Coconut source)
    return [(about, make(*xs)) for about, xs in _paired(fields)]  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_products)  #356 (line in Coconut source)


if TYPE_CHECKING:  #361 (line in Coconut source)
    def _paired(fields: _coconut.typing.Sequence[Samples[T.Any]]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Tuple[T.Any, ...]])]:  #361 (line in Coconut source)
        """Every way to choose one from each, starting with the first of all of them."""  #361 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((fields,)))  #364 (line in Coconut source)
        if _coconut.isinstance(fields, _coconut.abc.Sequence) and not _coconut.isinstance(fields, (_coconut.str, _coconut.bytes)) and _coconut.len(fields) == 0:  #364 (line in Coconut source)
            return [("", ()),]  #364 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((fields,)))  #365 (line in Coconut source)
        if _coconut.isinstance(fields, _coconut.abc.Sequence) and not _coconut.isinstance(fields, (_coconut.str, _coconut.bytes)) and _coconut.len(fields) == 1:  #365 (line in Coconut source)
            found = fields[0]  # pyright: ignore[reportGeneralTypeIssues]  #365 (line in Coconut source)
            return [(about, (x,)) for about, x in found]  #365 (line in Coconut source)
        half = len(fields) // 2  #367 (line in Coconut source)
        firsts, seconds = _paired(fields[:half]), _paired(fields[half:])  #368 (line in Coconut source)
        both = (  #369 (line in Coconut source)
            (firsts[i], seconds[n - i])  #370 (line in Coconut source)
            for n in range(len(firsts) + len(seconds))  #371 (line in Coconut source)
            for i in range(n + 1)  #372 (line in Coconut source)
            if i < len(firsts) and n - i < len(seconds))  #373 (line in Coconut source)
        return [  #375 (line in Coconut source)
            (", ".join(_coconut.filter(None, (first, second))), (*xs, *ys))  #376 (line in Coconut source)
            for (first, xs), (second, ys) in _islice(both, _ENOUGH)]  #377 (line in Coconut source)


else:  #361 (line in Coconut source)
    @_coconut_match_params('0 fields', {"fields": '_coconut.typing.Sequence[Samples[T.Any]]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Tuple[T.Any, ...]])]'})  #361 (line in Coconut source)
    def _paired(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #361 (line in Coconut source)
        """Every way to choose one from each, starting with the first of all of them."""  #361 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #361 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #361 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #361 (line in Coconut source)
        if not _coconut_match_check_1:  #364 (line in Coconut source)
            if not TYPE_CHECKING:  #364 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #364 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #364 (line in Coconut source)
                if _coconut_match_args_len == 1:  #364 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #364 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 0):  #364 (line in Coconut source)
                        if not _coconut_match_kwargs:  #364 (line in Coconut source)
                            _coconut_match_check_1 = True  #364 (line in Coconut source)
                if _coconut_match_check_1:  #364 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #364 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #364 (line in Coconut source)

                    return [("", ()),]  #364 (line in Coconut source)

        if not _coconut_match_check_1:  #365 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #365 (line in Coconut source)
                if _coconut_match_args_len == 1:  #365 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #365 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 1):  #365 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_8[0]  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_1 = True  #365 (line in Coconut source)
                if _coconut_match_check_1:  #365 (line in Coconut source)
                    found = _coconut_match_set_name_found  #365 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #365 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([found])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #365 (line in Coconut source)

                    return [(about, (x,)) for about, x in found]  #365 (line in Coconut source)

        if not _coconut_match_check_1:  #366 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #366 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #366 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_9  #366 (line in Coconut source)
                if not _coconut_match_kwargs:  #366 (line in Coconut source)
                    _coconut_match_check_1 = True  #366 (line in Coconut source)
            if _coconut_match_check_1:  #366 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #366 (line in Coconut source)

                half = len(fields) // 2  #367 (line in Coconut source)
                firsts, seconds = _paired(fields[:half]), _paired(fields[half:])  #368 (line in Coconut source)
                both = (  #369 (line in Coconut source)
                    (firsts[i], seconds[n - i])  #370 (line in Coconut source)
                    for n in range(len(firsts) + len(seconds))  #371 (line in Coconut source)
                    for i in range(n + 1)  #372 (line in Coconut source)
                    if i < len(firsts) and n - i < len(seconds))  #373 (line in Coconut source)
                return [(", ".join(_coconut.filter(None, (first, second))), (*xs, *ys))  #376 (line in Coconut source)
                    for (first, xs), (second, ys) in _islice(both, _ENOUGH)]  #377 (line in Coconut source)



        if _coconut_match_check_1 is False:  #361 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _paired', _coconut_match_args, _coconut_match_kwargs)  #361 (line in Coconut source)




if TYPE_CHECKING:  #381 (line in Coconut source)
    def _sums(found: _coconut.typing.Sequence[Samples[T.Any]]) -> Samples[T.Any]:  #381 (line in Coconut source)
        """Some from each, in turn."""  #381 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #384 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 0:  #384 (line in Coconut source)
            return []  #384 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #385 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 1:  #385 (line in Coconut source)
            one = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #385 (line in Coconut source)
            return one  #385 (line in Coconut source)
        several = found  #386 (line in Coconut source)
        half = len(several) // 2  #387 (line in Coconut source)
        sides = [_sums(several[:half]), _sums(several[half:])]  #388 (line in Coconut source)
        return [side[i] for i in range(max(_coconut.map(len, sides))) for side in sides if i < len(side)]  #389 (line in Coconut source)


else:  #381 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": '_coconut.typing.Sequence[Samples[T.Any]]', "return": 'Samples[T.Any]'})  #381 (line in Coconut source)
    def _sums(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #381 (line in Coconut source)
        """Some from each, in turn."""  #381 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #381 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #381 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #381 (line in Coconut source)
        if not _coconut_match_check_2:  #384 (line in Coconut source)
            if not TYPE_CHECKING:  #384 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #384 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #384 (line in Coconut source)
                if _coconut_match_args_len == 1:  #384 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #384 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 0):  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_2 = True  #384 (line in Coconut source)
                if _coconut_match_check_2:  #384 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #384 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #384 (line in Coconut source)

                    return []  #384 (line in Coconut source)

        if not _coconut_match_check_2:  #385 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #385 (line in Coconut source)
                if _coconut_match_args_len == 1:  #385 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #385 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 1):  #385 (line in Coconut source)
                        _coconut_match_set_name_one = _coconut_match_temp_11[0]  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_2 = True  #385 (line in Coconut source)
                if _coconut_match_check_2:  #385 (line in Coconut source)
                    one = _coconut_match_set_name_one  #385 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #385 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([one])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #385 (line in Coconut source)

                    return one  #385 (line in Coconut source)

        if not _coconut_match_check_2:  #386 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("several" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("several")  #386 (line in Coconut source)
                _coconut_match_set_name_several = _coconut_match_temp_12  #386 (line in Coconut source)
                if not _coconut_match_kwargs:  #386 (line in Coconut source)
                    _coconut_match_check_2 = True  #386 (line in Coconut source)
            if _coconut_match_check_2:  #386 (line in Coconut source)
                several = _coconut_match_set_name_several  #386 (line in Coconut source)

                half = len(several) // 2  #387 (line in Coconut source)
                sides = [_sums(several[:half]), _sums(several[half:])]  #388 (line in Coconut source)
                return [side[i] for i in range(max(_coconut.map(len, sides))) for side in sides if i < len(side)]  #389 (line in Coconut source)



        if _coconut_match_check_2 is False:  #381 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sums', _coconut_match_args, _coconut_match_kwargs)  #381 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #392 (line in Coconut source)

@_coconut_tco  #396 (line in Coconut source)
def toSample(tp: TypeForm[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #392 (line in Coconut source)
    """
    toSample :: ToSample a => Proxy a -> Maybe a
    -- the first one
    """  #396 (line in Coconut source)
    _coconut_where_found_0 = toSamples(tp)  #398 (line in Coconut source)


    #: noSamples :: [(Text, a)]
    if _coconut_where_found_0:  #397 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_found_0[0][1])  #397 (line in Coconut source)
    return nothing  #397 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSample)  #392 (line in Coconut source)


noSamples: Samples[T.Any] = []  #402 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #402 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #405 (line in Coconut source)

def singleSample(x: _coconut_typevar_A_3) -> Samples[_coconut_typevar_A_3]:  #405 (line in Coconut source)
    """
    singleSample :: a -> [(Text, a)]
    """  #408 (line in Coconut source)
    return [("", x),]  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleSample)  #405 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #412 (line in Coconut source)

def samples(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> Samples[_coconut_typevar_A_4]:  #412 (line in Coconut source)
    """
    samples :: [a] -> [(Text, a)]
    """  #415 (line in Coconut source)
    return [("", x) for x in xs]  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples)  #412 (line in Coconut source)


def sampleByteStrings(ctypes: ContentTypes, tp: T.Any) -> _coconut.typing.Sequence[_Body]:  #419 (line in Coconut source)
    """
    sampleByteStrings :: (ToSample a, AllMimeRender ctypes a) => Proxy ctypes -> Proxy a -> [(Text, MediaType, ByteString)]
    -- each sample in each content type
    """  #423 (line in Coconut source)
    return [  #424 (line in Coconut source)
        (about, media, b"" if (isinstance)(x, NoContent) else ctype.mimeRender(x))  #425 (line in Coconut source)
        for about, x in toSamples(tp)  #426 (line in Coconut source)
        for ctype in ctypes  #427 (line in Coconut source)
        for media in ctype.contentTypes()]  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampleByteStrings)  #419 (line in Coconut source)


def sampleByteString(ctypes: ContentTypes, tp: T.Any) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[MediaType, bytes])]:  #432 (line in Coconut source)
    """
    sampleByteString :: (ToSample a, AllMimeRender ctypes a) => Proxy ctypes -> Proxy a -> [(MediaType, ByteString)]
    -- the first sample in each content type
    """  #436 (line in Coconut source)
    return [  #437 (line in Coconut source)
        (media, b"" if (isinstance)(x, NoContent) else ctype.mimeRender(x))  #438 (line in Coconut source)
        for _, x in toSamples(tp)[:1]  #439 (line in Coconut source)
        for ctype in ctypes  #440 (line in Coconut source)
        for media in ctype.contentTypes()]  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampleByteString)  #432 (line in Coconut source)


def _sample_header(header: _A.HeaderOf[T.Any, T.Any]) -> Header:  #445 (line in Coconut source)
    # (it's not worth an error if there isn't one, unlike for a body)
    return (  #447 (line in Coconut source)
        mk(header.headerName.encode()),  #448 (line in Coconut source)
        maybe(  #449 (line in Coconut source)
            b"<no header sample provided>",  #450 (line in Coconut source)
            toHeader,  #451 (line in Coconut source)
            safe_call(toSample, header.headerType).handle(  #452 (line in Coconut source)
                TypeError, const(nothing)  #453 (line in Coconut source)
            ).unwrap()))  #454 (line in Coconut source)


# From an API:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample_header)  #445 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def docs(api: Api[T.Any, T.Any]) -> API:  #462 (line in Coconut source)
    """
    docs :: HasDocs api => Proxy api -> API
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(docsWithOptions)(api, defaultDocOptions)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docs)  #462 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def docsWithOptions(api: Api[T.Any, T.Any], options: DocOptions) -> API:  #469 (line in Coconut source)
    """
    docsWithOptions :: HasDocs api => Proxy api -> DocOptions -> API
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(docsFor)(api, (defEndpoint, defAction), options)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsWithOptions)  #469 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def docsWithIntros(intros: _coconut.typing.Sequence[DocIntro], api: Api[T.Any, T.Any]) -> API:  #476 (line in Coconut source)
    """
    docsWithIntros :: HasDocs api => [DocIntro] -> Proxy api -> API
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(docsWith)(defaultDocOptions, intros, ExtraInfo(), api)  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsWithIntros)  #476 (line in Coconut source)


def docsWith(  #483 (line in Coconut source)
    options: DocOptions,  #484 (line in Coconut source)
    intros: _coconut.typing.Sequence[DocIntro],  #485 (line in Coconut source)
    extra: ExtraInfo,  #486 (line in Coconut source)
    api: Api[T.Any, T.Any]  #487 (line in Coconut source)
    ) -> API:  #488 (line in Coconut source)
    """
    docsWith :: HasDocs api => DocOptions -> [DocIntro] -> ExtraInfo api -> Proxy api -> API
    """  #491 (line in Coconut source)
    found = docsWithOptions(api, options)  #492 (line in Coconut source)
    unknown = [key for key in extra.endpoints if key not in found.apiEndpoints]  #493 (line in Coconut source)
    if unknown:  #494 (line in Coconut source)
        raise ValueError(  #495 (line in Coconut source)
            f"docsWith: there's extra information about {unknown[0]}, which isn't in the API")  #496 (line in Coconut source)
    return API(  #498 (line in Coconut source)
        (*found.apiIntros, *intros), _combined(found.apiEndpoints, extra.endpoints))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsWith)  #483 (line in Coconut source)


def extraInfo(endpoint: Api[T.Any, T.Any], action: Action) -> ExtraInfo:  #503 (line in Coconut source)
    """
    extraInfo :: (IsIn endpoint api, HasLink endpoint, HasDocs endpoint) => Proxy endpoint -> Action -> ExtraInfo api
    -- more about a route, such as notes, which can be combined with <>
    """  #507 (line in Coconut source)
    return ExtraInfo(frozendict({  #508 (line in Coconut source)
        _endpoint_of(route): action for route in routesOf(endpoint)}))  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extraInfo)  #503 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def _endpoint_of(route: _A.Route) -> Endpoint:  #513 (line in Coconut source)
    return _coconut_tail_call_of(Endpoint)(  #513 (line in Coconut source)
        tuple((name for part in route.parts for name in _in_path(part))),  #514 (line in Coconut source)
        _method_of(route.endpoint))  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_endpoint_of)  #513 (line in Coconut source)


if TYPE_CHECKING:  #519 (line in Coconut source)
    def _in_path(part: T.Any) -> _coconut.typing.Sequence[str]:  #519 (line in Coconut source)

        if _coconut.isinstance(part, str):  #521 (line in Coconut source)
            name = part  #521 (line in Coconut source)
            return [name,]  #521 (line in Coconut source)
        _coconut_case_item_8 = part  #522 (line in Coconut source)
        if _coconut.bool():  #522 (line in Coconut source)
            _coconut_case_part_0 = _coconut_sentinel  #522 (line in Coconut source)
            return [":" + _coconut_case_part_0.captureName,]  #522 (line in Coconut source)
        _coconut_case_part_1 = _coconut_sentinel  #523 (line in Coconut source)
        if (defines)(_coconut_case_part_1, "__docsFor__"):  #523 (line in Coconut source)
            return method(_coconut_case_part_1, "__docsFor__")(  #523 (line in Coconut source)
                defEndpoint, defAction, defaultDocOptions  #524 (line in Coconut source)
                )[0].path  #525 (line in Coconut source)
        return []  #526 (line in Coconut source)


else:  #519 (line in Coconut source)
    @_coconut_match_params('0 part', {"part": 'T.Any', "return": '_coconut.typing.Sequence[str]'})  #519 (line in Coconut source)
    def _in_path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #519 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #519 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #519 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #519 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #519 (line in Coconut source)
        if not _coconut_match_check_3:  #521 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #521 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #521 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #521 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_13, str):  #521 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_13  #521 (line in Coconut source)
                    if not _coconut_match_kwargs:  #521 (line in Coconut source)
                        _coconut_match_check_3 = True  #521 (line in Coconut source)
            if _coconut_match_check_3:  #521 (line in Coconut source)
                name = _coconut_match_set_name_name  #521 (line in Coconut source)

                return [name,]  #521 (line in Coconut source)

        if not _coconut_match_check_3:  #522 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #522 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)):  #522 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #522 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, (_A.CaptureOf, _A.CaptureAll)):  #522 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_14  #522 (line in Coconut source)
                    if not _coconut_match_kwargs:  #522 (line in Coconut source)
                        _coconut_match_check_3 = True  #522 (line in Coconut source)
            if _coconut_match_check_3:  #522 (line in Coconut source)
                part = _coconut_match_set_name_part  #522 (line in Coconut source)

                return [":" + part.captureName,]  #522 (line in Coconut source)

        if not _coconut_match_check_3:  #523 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #523 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)):  #523 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #523 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_15  #523 (line in Coconut source)
                if not _coconut_match_kwargs:  #523 (line in Coconut source)
                    _coconut_match_check_3 = True  #523 (line in Coconut source)
            if _coconut_match_check_3:  #523 (line in Coconut source)
                part = _coconut_match_set_name_part  #523 (line in Coconut source)
                if (defines)(part, "__docsFor__"):  #523 (line in Coconut source)

                    return method(part, "__docsFor__")(  #523 (line in Coconut source)
                        defEndpoint, defAction, defaultDocOptions  #524 (line in Coconut source)
                        )[0].path  #525 (line in Coconut source)
                else:  #523 (line in Coconut source)
                    _coconut_match_check_3 = False  #523 (line in Coconut source)

        if not _coconut_match_check_3:  #526 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #526 (line in Coconut source)
            if _coconut_match_args_len == 1:  #526 (line in Coconut source)
                if not _coconut_match_kwargs:  #526 (line in Coconut source)
                    _coconut_match_check_3 = True  #526 (line in Coconut source)
            if _coconut_match_check_3:  #526 (line in Coconut source)

                return []  #526 (line in Coconut source)



        if _coconut_match_check_3 is False:  #519 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_path', _coconut_match_args, _coconut_match_kwargs)  #519 (line in Coconut source)




@_coconut_tco  #529 (line in Coconut source)
def _method_of(end: Api[T.Any, T.Any]) -> bytes:  #529 (line in Coconut source)
    if (isinstance)(end, (_A.Verb, _A.NoContentVerb, _A.UVerb, _A.StreamOf)):  #531 (line in Coconut source)
        return _coconut_tail_call_of(renderStdMethod)(end.method)  #530 (line in Coconut source)
    return b"GET"  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_method_of)  #529 (line in Coconut source)


def docsFor(  #536 (line in Coconut source)
    api: Api[T.Any, T.Any],  #537 (line in Coconut source)
    start: (_coconut.typing.Tuple[Endpoint, Action]),  #538 (line in Coconut source)
    options: DocOptions  #539 (line in Coconut source)
    ) -> API:  #540 (line in Coconut source)
    """
    docsFor :: HasDocs api => Proxy api -> (Endpoint, Action) -> DocOptions -> API
    -- for an API that comes after something else
    """  #544 (line in Coconut source)
    return reduce(  #545 (line in Coconut source)
        mappend, (_docs_of(route, start, options) for route in routesOf(api)), emptyAPI)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsFor)  #536 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def _docs_of(route: _A.Route, start: (_coconut.typing.Tuple[Endpoint, Action]), options: DocOptions) -> API:  #550 (line in Coconut source)
    _coconut_where_endpoint_0, _coconut_where_action_0 = reduce(  #555 (line in Coconut source)
        lambda so_far, part: _after_part(part, *so_far, options), route.parts, start)  #556 (line in Coconut source)


    return _coconut_tail_call_of(single)(  #551 (line in Coconut source)
        _coconut_where_endpoint_0._replace(method=_method_of(route.endpoint)),  #552 (line in Coconut source)
        _finished(route.endpoint, _coconut_where_action_0, options))  #553 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_docs_of)  #550 (line in Coconut source)


if TYPE_CHECKING:  #560 (line in Coconut source)
    @_coconut_tco  #560 (line in Coconut source)
    def _after_part(part: T.Any, endpoint: Endpoint, action: Action, options: DocOptions) -> (_coconut.typing.Tuple[Endpoint, Action]):  #560 (line in Coconut source)

        _coconut_case_part_2 = part  #567 (line in Coconut source)
        if (defines)(_coconut_case_part_2, "__docsFor__"):  #572 (line in Coconut source)
            return method(_coconut_case_part_2, "__docsFor__")(  #573 (line in Coconut source)
                endpoint, action, options)  #574 (line in Coconut source)
        if _coconut.isinstance(part, str):  #577 (line in Coconut source)
            name = _coconut_sentinel  #576 (line in Coconut source)
            return (_adding_name(endpoint, name), action)  #581 (line in Coconut source)
        _coconut_case_item_9 = part  #582 (line in Coconut source)
        if _coconut.bool():  #583 (line in Coconut source)
            _coconut_case_part_3 = _coconut_sentinel  #582 (line in Coconut source)
            return (_adding_name(endpoint, ":" + _coconut_case_part_3.captureName),  #583 (line in Coconut source)
                _adding(action, captures=[  #584 (line in Coconut source)
                    _described(  #585 (line in Coconut source)
                        _coconut_case_part_3, options, DocCapture(_coconut_case_part_3.captureName, _type_name(_coconut_case_part_3.captureType))),]))  #586 (line in Coconut source)
        _coconut_case_part_4 = _coconut_sentinel  #590 (line in Coconut source)
        return (  #590 (line in Coconut source)
            endpoint, _about_part(_coconut_case_part_4, action, options))  #591 (line in Coconut source)


else:  #560 (line in Coconut source)
    @_coconut_tco  #560 (line in Coconut source)
    @_coconut_match_params('0 part, endpoint, action, options', {"part": 'T.Any', "endpoint": 'Endpoint', "action": 'Action', "options": 'DocOptions', "return": '(_coconut.typing.Tuple[Endpoint, Action])'})  #560 (line in Coconut source)
    def _after_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #560 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #560 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #560 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #560 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #560 (line in Coconut source)
        if not _coconut_match_check_4:  #567 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #567 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("endpoint" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("options" in _coconut_match_kwargs)):  #567 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #567 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("endpoint")  #567 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("action")  #567 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("options")  #567 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_16  #567 (line in Coconut source)
                _coconut_match_set_name_endpoint = _coconut_match_temp_17  #567 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_18  #567 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_19  #567 (line in Coconut source)
                if not _coconut_match_kwargs:  #567 (line in Coconut source)
                    _coconut_match_check_4 = True  #567 (line in Coconut source)
            if _coconut_match_check_4:  #567 (line in Coconut source)
                part = _coconut_match_set_name_part  #567 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #567 (line in Coconut source)
                action = _coconut_match_set_name_action  #567 (line in Coconut source)
                options = _coconut_match_set_name_options  #567 (line in Coconut source)
                if (defines)(part, "__docsFor__"):  #572 (line in Coconut source)

                    return _coconut_tail_call_of(method(part, "__docsFor__"))(endpoint, action, options)  #573 (line in Coconut source)
                else:  #572 (line in Coconut source)
                    _coconut_match_check_4 = False  #567 (line in Coconut source)

        if not _coconut_match_check_4:  #576 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #576 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("name" not in _coconut_match_kwargs) and ("endpoint" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #576 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], str):  #576 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #576 (line in Coconut source)
                    _coconut_match_set_name_endpoint = _coconut_match_args[1]  #576 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[2]  #576 (line in Coconut source)
                    if not _coconut_match_kwargs:  #576 (line in Coconut source)
                        _coconut_match_check_4 = True  #576 (line in Coconut source)
            if _coconut_match_check_4:  #576 (line in Coconut source)
                name = _coconut_match_set_name_name  #576 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #576 (line in Coconut source)
                action = _coconut_match_set_name_action  #576 (line in Coconut source)

                return (_adding_name(endpoint, name), action)  #581 (line in Coconut source)

        if not _coconut_match_check_4:  #582 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #582 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("endpoint" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("options" in _coconut_match_kwargs)):  #582 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #582 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("endpoint")  #582 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("action")  #582 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("options")  #582 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, (_A.CaptureOf, _A.CaptureAll)):  #582 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_20  #582 (line in Coconut source)
                    _coconut_match_set_name_endpoint = _coconut_match_temp_21  #582 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_22  #582 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_23  #582 (line in Coconut source)
                    if not _coconut_match_kwargs:  #582 (line in Coconut source)
                        _coconut_match_check_4 = True  #582 (line in Coconut source)
            if _coconut_match_check_4:  #582 (line in Coconut source)
                part = _coconut_match_set_name_part  #582 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #582 (line in Coconut source)
                action = _coconut_match_set_name_action  #582 (line in Coconut source)
                options = _coconut_match_set_name_options  #582 (line in Coconut source)

                return (_adding_name(endpoint, ":" + part.captureName),  #583 (line in Coconut source)
                    _adding(action, captures=[  #584 (line in Coconut source)
                        _described(  #585 (line in Coconut source)
                            part, options, DocCapture(part.captureName, _type_name(part.captureType))),]))  #586 (line in Coconut source)

        if not _coconut_match_check_4:  #590 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #590 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("endpoint" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("options" in _coconut_match_kwargs)):  #590 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #590 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("endpoint")  #590 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("action")  #590 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("options")  #590 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_24  #590 (line in Coconut source)
                _coconut_match_set_name_endpoint = _coconut_match_temp_25  #590 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_26  #590 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_27  #590 (line in Coconut source)
                if not _coconut_match_kwargs:  #590 (line in Coconut source)
                    _coconut_match_check_4 = True  #590 (line in Coconut source)
            if _coconut_match_check_4:  #590 (line in Coconut source)
                part = _coconut_match_set_name_part  #590 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #590 (line in Coconut source)
                action = _coconut_match_set_name_action  #590 (line in Coconut source)
                options = _coconut_match_set_name_options  #590 (line in Coconut source)

                return (endpoint, _about_part(part, action, options))  #591 (line in Coconut source)



        if _coconut_match_check_4 is False:  #560 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_part', _coconut_match_args, _coconut_match_kwargs)  #560 (line in Coconut source)




@_coconut_tco  #595 (line in Coconut source)
def _adding_name(endpoint: Endpoint, name: str) -> Endpoint:  #595 (line in Coconut source)
    return _coconut_tail_call_of(endpoint._replace)(  #595 (line in Coconut source)
        path=(*endpoint.path, name))  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_adding_name)  #595 (line in Coconut source)


def _type_name(tp: T.Any) -> str:  #600 (line in Coconut source)
    return (str(tp) if (__coconut_none_coalesce_0__ := getattr(tp, "__name__", None)) is None else __coconut_none_coalesce_0__)  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #600 (line in Coconut source)


@_coconut_tco  #603 (line in Coconut source)
def _described(part: T.Any, options: DocOptions, default: T.Any) -> T.Any:  #603 (line in Coconut source)
    """What the options say that a part is for, whatever its modifiers are."""  #604 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #605 (line in Coconut source)
        default,  #606 (line in Coconut source)
        ident,  #607 (line in Coconut source)
        lookup(  #608 (line in Coconut source)
            _plain(part), [(_plain(known), what) for known, what in options.described]))  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #603 (line in Coconut source)


@_coconut_tco  #614 (line in Coconut source)
def _plain(part: T.Any) -> T.Any:  #614 (line in Coconut source)
    if (isinstance)(part, (_A.CaptureOf, _A.QueryParamOf)):  #615 (line in Coconut source)
        return _coconut_tail_call_of(part._replace)(mods=())  #615 (line in Coconut source)
    return part  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #614 (line in Coconut source)


if TYPE_CHECKING:  #618 (line in Coconut source)
    @_coconut_tco  #618 (line in Coconut source)
    def _about_part(part: T.Any, action: Action, options: DocOptions) -> Action:  #618 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_A.HeaderOf, _coconut.typing.cast(_A.HeaderOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #620 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_0):  #620 (line in Coconut source)
            _coconut_case_part_5 = part  #620 (line in Coconut source)
            return _adding(  #620 (line in Coconut source)
                action, headers=[_sample_header(_coconut_case_part_5),])  #621 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_A.QueryParamOf, _coconut.typing.cast(_A.QueryParamOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #623 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_1):  #623 (line in Coconut source)
            _coconut_case_part_6 = part  #623 (line in Coconut source)
            return _with_param(  #623 (line in Coconut source)
                _coconut_case_part_6,  #624 (line in Coconut source)
                action,  #625 (line in Coconut source)
                options,  #626 (line in Coconut source)
                DocQueryParam(_coconut_case_part_6.paramName, [], _type_name(_coconut_case_part_6.paramType), Normal()))  #627 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_A.QueryParams, _coconut.typing.cast(_A.QueryParams, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #629 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_2):  #629 (line in Coconut source)
            _coconut_case_part_7 = part  #629 (line in Coconut source)
            return _with_param(  #629 (line in Coconut source)
                _coconut_case_part_7,  #630 (line in Coconut source)
                action,  #631 (line in Coconut source)
                options,  #632 (line in Coconut source)
                DocQueryParam(_coconut_case_part_7.paramName, [], _type_name(_coconut_case_part_7.paramType), List()))  #633 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_A.QueryFlag, _coconut.typing.cast(_A.QueryFlag, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #635 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_3):  #635 (line in Coconut source)
            _coconut_case_part_8 = part  #635 (line in Coconut source)
            return _with_param(  #635 (line in Coconut source)
                _coconut_case_part_8, action, options, DocQueryParam(_coconut_case_part_8.paramName, [], "", Flag()))  #636 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_A.Fragment, _coconut.typing.cast(_A.Fragment, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #638 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_4):  #638 (line in Coconut source)
            _coconut_case_part_9 = part  #638 (line in Coconut source)
            return action._replace(fragment=Just(  #638 (line in Coconut source)
                _described(_coconut_case_part_9, options, DocFragment("fragment", _type_name(_coconut_case_part_9.fragmentType)))))  #639 (line in Coconut source)
        _coconut_case_item_10 = part  #641 (line in Coconut source)
        if _coconut.bool():  #641 (line in Coconut source)
            _coconut_case_part_10 = _coconut_sentinel  #641 (line in Coconut source)
            return _adding(  #641 (line in Coconut source)
                action, notes=[DocNote(_coconut_case_part_10.description, []),])  #642 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(_A.ReqBodyOf, _coconut.typing.cast(_A.ReqBodyOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #644 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_5):  #644 (line in Coconut source)
            _coconut_case_part_11 = _coconut_sentinel  #644 (line in Coconut source)
            return action._replace(  #644 (line in Coconut source)
                rqtypes=allMime(_coconut_case_part_11.contentTypes),  #645 (line in Coconut source)
                rqbody=sampleByteStrings(_coconut_case_part_11.contentTypes, _coconut_case_part_11.bodyType)[:options.maxSamples])  #646 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(_A.StreamBody, _coconut.typing.cast(_A.StreamBody, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #648 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_6):  #648 (line in Coconut source)
            _coconut_case_part_12 = _coconut_sentinel  #648 (line in Coconut source)
            return action._replace(  #648 (line in Coconut source)
                rqtypes=allMime([_coconut_case_part_12.contentType,]))  #649 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_A.BasicAuth, _coconut.typing.cast(_A.BasicAuth, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #651 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_7):  #655 (line in Coconut source)
            _coconut_case_part_13 = _coconut_sentinel  #651 (line in Coconut source)
            return _adding(action, authInfo=[_described(  #655 (line in Coconut source)
                _coconut_case_part_13,  #656 (line in Coconut source)
                options,  #657 (line in Coconut source)
                DocAuthentication(  #658 (line in Coconut source)
                    f"HTTP basic authentication, for {_coconut_case_part_13.realm}.", "A name and a password")),])  #659 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_A.AuthProtect, _coconut.typing.cast(_A.AuthProtect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #662 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_8):  #666 (line in Coconut source)
            _coconut_case_part_14 = _coconut_sentinel  #662 (line in Coconut source)
            return _adding(action, authInfo=[_described(  #666 (line in Coconut source)
                _coconut_case_part_14,  #667 (line in Coconut source)
                options,  #668 (line in Coconut source)
                DocAuthentication(  #669 (line in Coconut source)
                    f"Authentication is by {_coconut_case_part_14.tag}.", "Whatever proves who you are")),])  #670 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Auth, _coconut.typing.cast(Auth, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #673 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_9):  #677 (line in Coconut source)
            _coconut_case_part_15 = _coconut_sentinel  #673 (line in Coconut source)
            return _adding(action, authInfo=[_described(  #677 (line in Coconut source)
                _coconut_case_part_15, options, _about_auths([_about_auth(way) for way in _coconut_case_part_15.auths])),])  #678 (line in Coconut source)
        return action  #680 (line in Coconut source)


else:  #618 (line in Coconut source)
    @_coconut_tco  #618 (line in Coconut source)
    @_coconut_match_params('0 part, action, options', {"part": 'T.Any', "action": 'Action', "options": 'DocOptions', "return": 'Action'})  #618 (line in Coconut source)
    def _about_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #618 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #618 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #618 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #618 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #618 (line in Coconut source)
        if not _coconut_match_check_5:  #620 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #620 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.HeaderOf):  #620 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_args[0]  #620 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #620 (line in Coconut source)
                    if not _coconut_match_kwargs:  #620 (line in Coconut source)
                        _coconut_match_check_5 = True  #620 (line in Coconut source)
            if _coconut_match_check_5:  #620 (line in Coconut source)
                part = _coconut_match_set_name_part  #620 (line in Coconut source)
                action = _coconut_match_set_name_action  #620 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(  #620 (line in Coconut source)
                    action, headers=[_sample_header(part),])  #621 (line in Coconut source)

        if not _coconut_match_check_5:  #623 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #623 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #623 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #623 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #623 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #623 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, _A.QueryParamOf):  #623 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_28  #623 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_29  #623 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_30  #623 (line in Coconut source)
                    if not _coconut_match_kwargs:  #623 (line in Coconut source)
                        _coconut_match_check_5 = True  #623 (line in Coconut source)
            if _coconut_match_check_5:  #623 (line in Coconut source)
                part = _coconut_match_set_name_part  #623 (line in Coconut source)
                action = _coconut_match_set_name_action  #623 (line in Coconut source)
                options = _coconut_match_set_name_options  #623 (line in Coconut source)

                return _coconut_tail_call_of(_with_param)(  #623 (line in Coconut source)
                    part,  #624 (line in Coconut source)
                    action,  #625 (line in Coconut source)
                    options,  #626 (line in Coconut source)
                    DocQueryParam(part.paramName, [], _type_name(part.paramType), Normal()))  #627 (line in Coconut source)

        if not _coconut_match_check_5:  #629 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #629 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #629 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #629 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #629 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #629 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, _A.QueryParams):  #629 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_31  #629 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_32  #629 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_33  #629 (line in Coconut source)
                    if not _coconut_match_kwargs:  #629 (line in Coconut source)
                        _coconut_match_check_5 = True  #629 (line in Coconut source)
            if _coconut_match_check_5:  #629 (line in Coconut source)
                part = _coconut_match_set_name_part  #629 (line in Coconut source)
                action = _coconut_match_set_name_action  #629 (line in Coconut source)
                options = _coconut_match_set_name_options  #629 (line in Coconut source)

                return _coconut_tail_call_of(_with_param)(  #629 (line in Coconut source)
                    part,  #630 (line in Coconut source)
                    action,  #631 (line in Coconut source)
                    options,  #632 (line in Coconut source)
                    DocQueryParam(part.paramName, [], _type_name(part.paramType), List()))  #633 (line in Coconut source)

        if not _coconut_match_check_5:  #635 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #635 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #635 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #635 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #635 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #635 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, _A.QueryFlag):  #635 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_34  #635 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_35  #635 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_36  #635 (line in Coconut source)
                    if not _coconut_match_kwargs:  #635 (line in Coconut source)
                        _coconut_match_check_5 = True  #635 (line in Coconut source)
            if _coconut_match_check_5:  #635 (line in Coconut source)
                part = _coconut_match_set_name_part  #635 (line in Coconut source)
                action = _coconut_match_set_name_action  #635 (line in Coconut source)
                options = _coconut_match_set_name_options  #635 (line in Coconut source)

                return _coconut_tail_call_of(_with_param)(  #635 (line in Coconut source)
                    part, action, options, DocQueryParam(part.paramName, [], "", Flag()))  #636 (line in Coconut source)

        if not _coconut_match_check_5:  #638 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #638 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #638 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #638 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #638 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #638 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_37, _A.Fragment):  #638 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_37  #638 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_38  #638 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_39  #638 (line in Coconut source)
                    if not _coconut_match_kwargs:  #638 (line in Coconut source)
                        _coconut_match_check_5 = True  #638 (line in Coconut source)
            if _coconut_match_check_5:  #638 (line in Coconut source)
                part = _coconut_match_set_name_part  #638 (line in Coconut source)
                action = _coconut_match_set_name_action  #638 (line in Coconut source)
                options = _coconut_match_set_name_options  #638 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(fragment=Just(  #638 (line in Coconut source)
                    _described(part, options, DocFragment("fragment", _type_name(part.fragmentType)))))  #639 (line in Coconut source)

        if not _coconut_match_check_5:  #641 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #641 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #641 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (_A.Summary, _A.Description)):  #641 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_args[0]  #641 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #641 (line in Coconut source)
                    if not _coconut_match_kwargs:  #641 (line in Coconut source)
                        _coconut_match_check_5 = True  #641 (line in Coconut source)
            if _coconut_match_check_5:  #641 (line in Coconut source)
                part = _coconut_match_set_name_part  #641 (line in Coconut source)
                action = _coconut_match_set_name_action  #641 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(  #641 (line in Coconut source)
                    action, notes=[DocNote(part.description, []),])  #642 (line in Coconut source)

        if not _coconut_match_check_5:  #644 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #644 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #644 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #644 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #644 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #644 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_40, _A.ReqBodyOf):  #644 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_40  #644 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_41  #644 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_42  #644 (line in Coconut source)
                    if not _coconut_match_kwargs:  #644 (line in Coconut source)
                        _coconut_match_check_5 = True  #644 (line in Coconut source)
            if _coconut_match_check_5:  #644 (line in Coconut source)
                part = _coconut_match_set_name_part  #644 (line in Coconut source)
                action = _coconut_match_set_name_action  #644 (line in Coconut source)
                options = _coconut_match_set_name_options  #644 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(  #644 (line in Coconut source)
                    rqtypes=allMime(part.contentTypes),  #645 (line in Coconut source)
                    rqbody=sampleByteStrings(part.contentTypes, part.bodyType)[:options.maxSamples])  #646 (line in Coconut source)

        if not _coconut_match_check_5:  #648 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #648 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #648 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.StreamBody):  #648 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_args[0]  #648 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #648 (line in Coconut source)
                    if not _coconut_match_kwargs:  #648 (line in Coconut source)
                        _coconut_match_check_5 = True  #648 (line in Coconut source)
            if _coconut_match_check_5:  #648 (line in Coconut source)
                part = _coconut_match_set_name_part  #648 (line in Coconut source)
                action = _coconut_match_set_name_action  #648 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(  #648 (line in Coconut source)
                    rqtypes=allMime([part.contentType,]))  #649 (line in Coconut source)

        if not _coconut_match_check_5:  #651 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #651 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #651 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #651 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #651 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #651 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_43, _A.BasicAuth):  #651 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_43  #651 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_44  #651 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_45  #651 (line in Coconut source)
                    if not _coconut_match_kwargs:  #651 (line in Coconut source)
                        _coconut_match_check_5 = True  #651 (line in Coconut source)
            if _coconut_match_check_5:  #651 (line in Coconut source)
                part = _coconut_match_set_name_part  #651 (line in Coconut source)
                action = _coconut_match_set_name_action  #651 (line in Coconut source)
                options = _coconut_match_set_name_options  #651 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(action, authInfo=[_described(  #655 (line in Coconut source)
                    part,  #656 (line in Coconut source)
                    options,  #657 (line in Coconut source)
                    DocAuthentication(  #658 (line in Coconut source)
                        f"HTTP basic authentication, for {part.realm}.", "A name and a password")),])  #659 (line in Coconut source)

        if not _coconut_match_check_5:  #662 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #662 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #662 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #662 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #662 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #662 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, _A.AuthProtect):  #662 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_46  #662 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_47  #662 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_48  #662 (line in Coconut source)
                    if not _coconut_match_kwargs:  #662 (line in Coconut source)
                        _coconut_match_check_5 = True  #662 (line in Coconut source)
            if _coconut_match_check_5:  #662 (line in Coconut source)
                part = _coconut_match_set_name_part  #662 (line in Coconut source)
                action = _coconut_match_set_name_action  #662 (line in Coconut source)
                options = _coconut_match_set_name_options  #662 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(action, authInfo=[_described(  #666 (line in Coconut source)
                    part,  #667 (line in Coconut source)
                    options,  #668 (line in Coconut source)
                    DocAuthentication(  #669 (line in Coconut source)
                        f"Authentication is by {part.tag}.", "Whatever proves who you are")),])  #670 (line in Coconut source)

        if not _coconut_match_check_5:  #673 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #673 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #673 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #673 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #673 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #673 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, Auth):  #673 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_49  #673 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_50  #673 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_51  #673 (line in Coconut source)
                    if not _coconut_match_kwargs:  #673 (line in Coconut source)
                        _coconut_match_check_5 = True  #673 (line in Coconut source)
            if _coconut_match_check_5:  #673 (line in Coconut source)
                part = _coconut_match_set_name_part  #673 (line in Coconut source)
                action = _coconut_match_set_name_action  #673 (line in Coconut source)
                options = _coconut_match_set_name_options  #673 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(action, authInfo=[_described(  #677 (line in Coconut source)
                    part, options, _about_auths([_about_auth(way) for way in part.auths])),])  #678 (line in Coconut source)

        if not _coconut_match_check_5:  #680 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #680 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("action" not in _coconut_match_kwargs):  #680 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[1]  #680 (line in Coconut source)
                if not _coconut_match_kwargs:  #680 (line in Coconut source)
                    _coconut_match_check_5 = True  #680 (line in Coconut source)
            if _coconut_match_check_5:  #680 (line in Coconut source)
                action = _coconut_match_set_name_action  #680 (line in Coconut source)

                return action  #680 (line in Coconut source)



        if _coconut_match_check_5 is False:  #618 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _about_part', _coconut_match_args, _coconut_match_kwargs)  #618 (line in Coconut source)




if TYPE_CHECKING:  #683 (line in Coconut source)
    @_coconut_tco  #683 (line in Coconut source)
    def _about_auth(way: T.Any) -> (_coconut.typing.Tuple[str, str]):  #683 (line in Coconut source)
        """
    What to call one of an Auth's ways, and what it needs. For one of your own,
    define a static __authDocs__() method.
    """  #683 (line in Coconut source)

        _coconut_case_way_0 = way  #689 (line in Coconut source)
        if (defines)(_coconut_case_way_0, "__authDocs__"):  #689 (line in Coconut source)
            return method(_coconut_case_way_0, "__authDocs__")()  #689 (line in Coconut source)
        _coconut_case_way_1 = _coconut_sentinel  #690 (line in Coconut source)
        if _coconut_case_way_1 is JWT:  #690 (line in Coconut source)
            return ("JSON Web Tokens ([JWTs](https://en.wikipedia.org/wiki/JSON_Web_Token))",  #691 (line in Coconut source)
                "A JWT Token signed with this server's key")  #692 (line in Coconut source)
        _coconut_case_way_2 = _coconut_sentinel  #694 (line in Coconut source)
        if _coconut_case_way_2 is Cookie:  #694 (line in Coconut source)
            return ("[Cookies](https://en.wikipedia.org/wiki/HTTP_cookie)",  #695 (line in Coconut source)
                "Cookies automatically set by browsers, plus a header")  #696 (line in Coconut source)
        # (Haskell's says the same for this as for a Cookie)
        _coconut_case_way_3 = _coconut_sentinel  #699 (line in Coconut source)
        if _coconut_case_way_3 is BasicAuth:  #699 (line in Coconut source)
            return ("[Basic Authentication](https://en.wikipedia.org/wiki/Basic_access_authentication)",  #700 (line in Coconut source)
                "A name and a password")  #701 (line in Coconut source)
        _coconut_case_way_4 = _coconut_sentinel  #703 (line in Coconut source)
        return noInstance("OneDoc", _coconut_case_way_4)  #703 (line in Coconut source)


else:  #683 (line in Coconut source)
    @_coconut_tco  #683 (line in Coconut source)
    @_coconut_match_params('0 way', {"way": 'T.Any', "return": '(_coconut.typing.Tuple[str, str])'})  #683 (line in Coconut source)
    def _about_auth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #683 (line in Coconut source)
        """
    What to call one of an Auth's ways, and what it needs. For one of your own,
    define a static __authDocs__() method.
    """  #683 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #683 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #683 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #683 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #683 (line in Coconut source)
        if not _coconut_match_check_6:  #689 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #689 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #689 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #689 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_52  #689 (line in Coconut source)
                if not _coconut_match_kwargs:  #689 (line in Coconut source)
                    _coconut_match_check_6 = True  #689 (line in Coconut source)
            if _coconut_match_check_6:  #689 (line in Coconut source)
                way = _coconut_match_set_name_way  #689 (line in Coconut source)
                if (defines)(way, "__authDocs__"):  #689 (line in Coconut source)

                    return _coconut_tail_call_of(method(way, "__authDocs__"))()  #689 (line in Coconut source)
                else:  #689 (line in Coconut source)
                    _coconut_match_check_6 = False  #689 (line in Coconut source)

        if not _coconut_match_check_6:  #690 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #690 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #690 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #690 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_53  #690 (line in Coconut source)
                if not _coconut_match_kwargs:  #690 (line in Coconut source)
                    _coconut_match_check_6 = True  #690 (line in Coconut source)
            if _coconut_match_check_6:  #690 (line in Coconut source)
                way = _coconut_match_set_name_way  #690 (line in Coconut source)
                if way is JWT:  #690 (line in Coconut source)

                    return ("JSON Web Tokens ([JWTs](https://en.wikipedia.org/wiki/JSON_Web_Token))",  #691 (line in Coconut source)
                        "A JWT Token signed with this server's key")  #692 (line in Coconut source)
                else:  #690 (line in Coconut source)
                    _coconut_match_check_6 = False  #690 (line in Coconut source)

        if not _coconut_match_check_6:  #694 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #694 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #694 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #694 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_54  #694 (line in Coconut source)
                if not _coconut_match_kwargs:  #694 (line in Coconut source)
                    _coconut_match_check_6 = True  #694 (line in Coconut source)
            if _coconut_match_check_6:  #694 (line in Coconut source)
                way = _coconut_match_set_name_way  #694 (line in Coconut source)
                if way is Cookie:  #694 (line in Coconut source)

                    return ("[Cookies](https://en.wikipedia.org/wiki/HTTP_cookie)",  #695 (line in Coconut source)
                        "Cookies automatically set by browsers, plus a header")  #696 (line in Coconut source)

                else:  #694 (line in Coconut source)
                    _coconut_match_check_6 = False  #694 (line in Coconut source)

        if not _coconut_match_check_6:  #699 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #699 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #699 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #699 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_55  #699 (line in Coconut source)
                if not _coconut_match_kwargs:  #699 (line in Coconut source)
                    _coconut_match_check_6 = True  #699 (line in Coconut source)
            if _coconut_match_check_6:  #699 (line in Coconut source)
                way = _coconut_match_set_name_way  #699 (line in Coconut source)
                if way is BasicAuth:  #699 (line in Coconut source)

                    return ("[Basic Authentication](https://en.wikipedia.org/wiki/Basic_access_authentication)",  #700 (line in Coconut source)
                        "A name and a password")  #701 (line in Coconut source)
                else:  #699 (line in Coconut source)
                    _coconut_match_check_6 = False  #699 (line in Coconut source)

        if not _coconut_match_check_6:  #703 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #703 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #703 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #703 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_56  #703 (line in Coconut source)
                if not _coconut_match_kwargs:  #703 (line in Coconut source)
                    _coconut_match_check_6 = True  #703 (line in Coconut source)
            if _coconut_match_check_6:  #703 (line in Coconut source)
                way = _coconut_match_set_name_way  #703 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("OneDoc", way)  #703 (line in Coconut source)



        if _coconut_match_check_6 is False:  #683 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _about_auth', _coconut_match_args, _coconut_match_kwargs)  #683 (line in Coconut source)




if TYPE_CHECKING:  #706 (line in Coconut source)
    def _about_auths(ways: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> DocAuthentication:  #706 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((ways,)))  #708 (line in Coconut source)
        if _coconut.isinstance(ways, _coconut.abc.Sequence) and not _coconut.isinstance(ways, (_coconut.str, _coconut.bytes)) and _coconut.len(ways) == 1 and _coconut.bool():  #708 (line in Coconut source)
            _coconut_case_item_11 = ways[0]  # pyright: ignore[reportGeneralTypeIssues]  #708 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #708 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 2  #708 (line in Coconut source)
            _coconut_case_what_0 = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #708 (line in Coconut source)
            _coconut_case_needs_0 = _coconut_case_item_11[1]  # pyright: ignore[reportGeneralTypeIssues]  #708 (line in Coconut source)
            return DocAuthentication(  #708 (line in Coconut source)
                f"This part of the API is protected by {_coconut_case_what_0}", _coconut_case_needs_0)  #709 (line in Coconut source)
        return DocAuthentication(  #711 (line in Coconut source)
            "This part of the API is protected by the following authentication mechanisms:\n\n"  #712 (line in Coconut source)
            + " * " + "\n * ".join([what for what, _coconut_comp__ in ways]),  #713 (line in Coconut source)
            "\nOne of the following:\n\n" + " * " + "\n * ".join([needs for _coconut_comp__, needs in ways]))  #714 (line in Coconut source)


else:  #706 (line in Coconut source)
    @_coconut_match_params('0 ways', {"ways": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]', "return": 'DocAuthentication'})  #706 (line in Coconut source)
    def _about_auths(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #706 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #706 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #706 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #706 (line in Coconut source)
        if not _coconut_match_check_7:  #708 (line in Coconut source)
            if _coconut_match_args_len == 1:  #708 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #708 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_57, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_57) == 1):  #708 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57[0]  #708 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_58, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_58) == 2):  #708 (line in Coconut source)
                        _coconut_match_set_name_what = _coconut_match_temp_58[0]  #708 (line in Coconut source)
                        _coconut_match_set_name_needs = _coconut_match_temp_58[1]  #708 (line in Coconut source)
                        if not _coconut_match_kwargs:  #708 (line in Coconut source)
                            _coconut_match_check_7 = True  #708 (line in Coconut source)
            if _coconut_match_check_7:  #708 (line in Coconut source)
                what = _coconut_match_set_name_what  #708 (line in Coconut source)
                needs = _coconut_match_set_name_needs  #708 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #708 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(what, needs)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #708 (line in Coconut source)

                return DocAuthentication(  #708 (line in Coconut source)
                    f"This part of the API is protected by {what}", needs)  #709 (line in Coconut source)

        if not _coconut_match_check_7:  #711 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ways" in _coconut_match_kwargs)):  #711 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ways")  #711 (line in Coconut source)
                _coconut_match_set_name_ways = _coconut_match_temp_59  #711 (line in Coconut source)
                if not _coconut_match_kwargs:  #711 (line in Coconut source)
                    _coconut_match_check_7 = True  #711 (line in Coconut source)
            if _coconut_match_check_7:  #711 (line in Coconut source)
                ways = _coconut_match_set_name_ways  #711 (line in Coconut source)

                return DocAuthentication(  #711 (line in Coconut source)
                    "This part of the API is protected by the following authentication mechanisms:\n\n"  #712 (line in Coconut source)
                    + " * " + "\n * ".join([_coconut_comp_what for _coconut_comp_what, _coconut_comp__ in ways]),  #713 (line in Coconut source)
                    "\nOne of the following:\n\n" + " * " + "\n * ".join([_coconut_comp_needs for _coconut_comp__, _coconut_comp_needs in ways]))  #714 (line in Coconut source)



        if _coconut_match_check_7 is False:  #706 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _about_auths', _coconut_match_args, _coconut_match_kwargs)  #706 (line in Coconut source)




@_coconut_tco  #718 (line in Coconut source)
def _with_param(  #718 (line in Coconut source)
    part: T.Any,  #719 (line in Coconut source)
    action: Action,  #720 (line in Coconut source)
    options: DocOptions,  #721 (line in Coconut source)
    default: DocQueryParam  #722 (line in Coconut source)
    ) -> Action:  #723 (line in Coconut source)
    return _coconut_tail_call_of(_adding)(action, params=[_described(part, options, default),])  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_param)  #718 (line in Coconut source)


if TYPE_CHECKING:  #727 (line in Coconut source)
    @_coconut_tco  #727 (line in Coconut source)
    def _finished(end: T.Any, action: Action, options: DocOptions) -> Action:  #727 (line in Coconut source)

        _coconut_case_instance_10 = _coconut.instance_of(_A.Verb, _coconut.typing.cast(_A.Verb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #729 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_10):  #729 (line in Coconut source)
            _coconut_case_end_0 = end  #729 (line in Coconut source)
            return _with_result(_coconut_case_end_0.status, _coconut_case_end_0.contentTypes, _coconut_case_end_0.result, action, options)  #730 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(_A.NoContentVerb, _coconut.typing.cast(_A.NoContentVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_11):  #732 (line in Coconut source)
            _coconut_case_end_1 = end  #732 (line in Coconut source)
            return action._replace(response=Response(204))  #735 (line in Coconut source)
        # (Haskell's doesn't have these yet: the first result is the response, and there are notes on any others)
        _coconut_case_instance_12 = _coconut.instance_of(_A.UVerb, _coconut.typing.cast(_A.UVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #737 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_12):  #737 (line in Coconut source)
            _coconut_case_end_2 = end  #737 (line in Coconut source)
            (status, result), *others = _coconut_case_end_2.results.items()  #738 (line in Coconut source)
            return _adding(  #739 (line in Coconut source)
                _with_result(status, _coconut_case_end_2.contentTypes, result, action, options),  #740 (line in Coconut source)
                notes=[  #741 (line in Coconut source)
                    DocNote(f"Status code {code}", _examples(_coconut_case_end_2.contentTypes, tp, options))  #742 (line in Coconut source)
                    for code, tp in others])  #743 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(_A.StreamOf, _coconut.typing.cast(_A.StreamOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #746 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_13):  #750 (line in Coconut source)
            _coconut_case_end_3 = end  #750 (line in Coconut source)
            return action._replace(response=action.response._replace(  #750 (line in Coconut source)
                respStatus=_coconut_case_end_3.status, respTypes=allMime([_coconut_case_end_3.contentType,])))  #751 (line in Coconut source)
        return action  #753 (line in Coconut source)


else:  #727 (line in Coconut source)
    @_coconut_tco  #727 (line in Coconut source)
    @_coconut_match_params('0 end, action, options', {"end": 'T.Any', "action": 'Action', "options": 'DocOptions', "return": 'Action'})  #727 (line in Coconut source)
    def _finished(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #727 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #727 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #727 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #727 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #727 (line in Coconut source)
        if not _coconut_match_check_8:  #729 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #729 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #729 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #729 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #729 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #729 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_60, _A.Verb):  #729 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_60  #729 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_61  #729 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_62  #729 (line in Coconut source)
                    if not _coconut_match_kwargs:  #729 (line in Coconut source)
                        _coconut_match_check_8 = True  #729 (line in Coconut source)
            if _coconut_match_check_8:  #729 (line in Coconut source)
                end = _coconut_match_set_name_end  #729 (line in Coconut source)
                action = _coconut_match_set_name_action  #729 (line in Coconut source)
                options = _coconut_match_set_name_options  #729 (line in Coconut source)

                return _coconut_tail_call_of(_with_result)(end.status, end.contentTypes, end.result, action, options)  #730 (line in Coconut source)

        if not _coconut_match_check_8:  #731 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #731 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("end" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #731 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.NoContentVerb):  #731 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #731 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #731 (line in Coconut source)
                    if not _coconut_match_kwargs:  #731 (line in Coconut source)
                        _coconut_match_check_8 = True  #731 (line in Coconut source)
            if _coconut_match_check_8:  #731 (line in Coconut source)
                end = _coconut_match_set_name_end  #731 (line in Coconut source)
                action = _coconut_match_set_name_action  #731 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(response=Response(204))  #735 (line in Coconut source)


        if not _coconut_match_check_8:  #737 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #737 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #737 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #737 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #737 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #737 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_63, _A.UVerb):  #737 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_63  #737 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_64  #737 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_65  #737 (line in Coconut source)
                    if not _coconut_match_kwargs:  #737 (line in Coconut source)
                        _coconut_match_check_8 = True  #737 (line in Coconut source)
            if _coconut_match_check_8:  #737 (line in Coconut source)
                end = _coconut_match_set_name_end  #737 (line in Coconut source)
                action = _coconut_match_set_name_action  #737 (line in Coconut source)
                options = _coconut_match_set_name_options  #737 (line in Coconut source)

                (status, result), *others = end.results.items()  #738 (line in Coconut source)
                return _coconut_tail_call_of(_adding)(  #739 (line in Coconut source)
                    _with_result(status, end.contentTypes, result, action, options),  #740 (line in Coconut source)
                    notes=[  #741 (line in Coconut source)
                        DocNote(f"Status code {code}", _examples(end.contentTypes, tp, options))  #742 (line in Coconut source)
                        for code, tp in others])  #743 (line in Coconut source)

        if not _coconut_match_check_8:  #746 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #746 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("end" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #746 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.StreamOf):  #746 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #746 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #746 (line in Coconut source)
                    if not _coconut_match_kwargs:  #746 (line in Coconut source)
                        _coconut_match_check_8 = True  #746 (line in Coconut source)
            if _coconut_match_check_8:  #746 (line in Coconut source)
                end = _coconut_match_set_name_end  #746 (line in Coconut source)
                action = _coconut_match_set_name_action  #746 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(response=action.response._replace(  #750 (line in Coconut source)
                    respStatus=end.status, respTypes=allMime([end.contentType,])))  #751 (line in Coconut source)

        if not _coconut_match_check_8:  #753 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #753 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("action" not in _coconut_match_kwargs):  #753 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[1]  #753 (line in Coconut source)
                if not _coconut_match_kwargs:  #753 (line in Coconut source)
                    _coconut_match_check_8 = True  #753 (line in Coconut source)
            if _coconut_match_check_8:  #753 (line in Coconut source)
                action = _coconut_match_set_name_action  #753 (line in Coconut source)

                return action  #753 (line in Coconut source)



        if _coconut_match_check_8 is False:  #727 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished', _coconut_match_args, _coconut_match_kwargs)  #727 (line in Coconut source)




@_coconut_tco  #756 (line in Coconut source)
def _with_result(  #756 (line in Coconut source)
    status: int,  #757 (line in Coconut source)
    ctypes: ContentTypes,  #758 (line in Coconut source)
    result: T.Any,  #759 (line in Coconut source)
    action: Action,  #760 (line in Coconut source)
    options: DocOptions  #761 (line in Coconut source)
    ) -> Action:  #762 (line in Coconut source)
    return _coconut_tail_call_of(action._replace)(response=action.response._replace(  #762 (line in Coconut source)
        respStatus=status,  #763 (line in Coconut source)
        respTypes=allMime(ctypes),  #764 (line in Coconut source)
        respBody=sampleByteStrings(ctypes, _body_type(result))[:options.maxSamples],  #765 (line in Coconut source)
        respHeaders=[  #766 (line in Coconut source)
            _sample_header(header) for header in result.headers  #767 (line in Coconut source)
        ] if (isinstance)(result, HeadersOf) else []))  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_result)  #756 (line in Coconut source)


def _body_type(result: T.Any) -> T.Any:  #772 (line in Coconut source)
    return (result.result if (isinstance)(result, HeadersOf) else result)  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_type)  #772 (line in Coconut source)


def _examples(ctypes: ContentTypes, result: T.Any, options: DocOptions) -> _coconut.typing.Sequence[str]:  #777 (line in Coconut source)
    return ["\n".join(  #778 (line in Coconut source)
            _format_bodies(  #779 (line in Coconut source)
                FirstContentType(),  #780 (line in Coconut source)
                sampleByteStrings(ctypes, _body_type(result))[:options.maxSamples])  #781 (line in Coconut source)
        ).rstrip(),]  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_examples)  #777 (line in Coconut source)


class PrettyJSON(JSON):  #787 (line in Coconut source)
    """
    data PrettyJSON
    -- JSON on several lines
    """  #791 (line in Coconut source)

    @staticmethod  #793 (line in Coconut source)
    @_coconut_tco  #794 (line in Coconut source)
    def mimeRender(x: T.Any) -> bytes:  #794 (line in Coconut source)
        return _coconut_tail_call_of(encodePretty)(x)  #794 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #794 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #794 (line in Coconut source)

@_coconut_tco  #797 (line in Coconut source)
def pretty(api: Api[T.Any, T.Any]) -> Api[T.Any, T.Any]:  #797 (line in Coconut source)
    """
    pretty :: Proxy api -> Proxy (Pretty api)
    -- the same API, whose JSON is easier to read: markdown(docs(pretty(api)))
    """  #801 (line in Coconut source)
    return _coconut_tail_call_of(Several)(tuple(  #802 (line in Coconut source)
        (Under(tuple(map(_pretty_part, route.parts)), _pretty_part(route.endpoint))  #803 (line in Coconut source)
        for route in routesOf(api))))  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretty)  #797 (line in Coconut source)


@_coconut_tco  #808 (line in Coconut source)
def _pretty_part(part: T.Any) -> T.Any:  #808 (line in Coconut source)
    if ((isinstance)(part, (_A.ReqBodyOf, _A.Verb, _A.UVerb))):  #810 (line in Coconut source)
        return _coconut_tail_call_of(part._replace)(contentTypes=[PrettyJSON if ctype is JSON else ctype for ctype in part.contentTypes])  #809 (line in Coconut source)
    return part  #811 (line in Coconut source)


# Markdown:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pretty_part)  #808 (line in Coconut source)


@deriving(Ord, Read, Enum, Bounded)  #817 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ShowContentTypes'))  #818 (line in Coconut source)
class _coconut_union_ShowContentTypes(_coconut.union_base):  #818 (line in Coconut source)
    """
    data ShowContentTypes = AllContentTypes | FirstContentType
    -- whether to say every content type that an example is the same in
    """  #822 (line in Coconut source)
    __slots__ = ()  #818 (line in Coconut source)
    if TYPE_CHECKING:  #818 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AllContentTypes], _coconut.typing.Type[FirstContentType]], ...]]'  #818 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ShowContentTypes]]'  #818 (line in Coconut source)
    else:  #818 (line in Coconut source)
        _coconut_union_variants = ('AllContentTypes', 'FirstContentType')  #818 (line in Coconut source)
class AllContentTypes(_coconut_union_ShowContentTypes, _coconut.collections.namedtuple("AllContentTypes", ()), _coconut.union_variant):  #823 (line in Coconut source)
    __slots__ = ()  #823 (line in Coconut source)
    _coconut_is_data = True  #823 (line in Coconut source)
    __match_args__ = ()  #823 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #823 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #823 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #823 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #823 (line in Coconut source)
    def __eq__(self, other):  #823 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #823 (line in Coconut source)
    def __hash__(self):  #823 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #823 (line in Coconut source)
    if not TYPE_CHECKING:  #823 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #823 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #823 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #823 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #823 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #823 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #823 (line in Coconut source)

class FirstContentType(_coconut_union_ShowContentTypes, _coconut.collections.namedtuple("FirstContentType", ()), _coconut.union_variant):  #824 (line in Coconut source)
    __slots__ = ()  #824 (line in Coconut source)
    _coconut_is_data = True  #824 (line in Coconut source)
    __match_args__ = ()  #824 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #824 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #824 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #824 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #824 (line in Coconut source)
    def __eq__(self, other):  #824 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #824 (line in Coconut source)
    def __hash__(self):  #824 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #824 (line in Coconut source)
    if not TYPE_CHECKING:  #824 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #824 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #824 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #824 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #824 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #824 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #824 (line in Coconut source)



if TYPE_CHECKING:  #818 (line in Coconut source)
    ShowContentTypes: _coconut.typing.TypeAlias = AllContentTypes | FirstContentType  #818 (line in Coconut source)
else:  #818 (line in Coconut source)
    _coconut_union_ShowContentTypes.__union_variants__ = (AllContentTypes, FirstContentType)  #818 (line in Coconut source)
    _coconut_union_ShowContentTypes.__union__ = _coconut_union_ShowContentTypes  #818 (line in Coconut source)
    ShowContentTypes = _coconut_union_ShowContentTypes  #818 (line in Coconut source)

class RenderingOptions(_coconut.NamedTuple("RenderingOptions", [("requestExamples", 'ShowContentTypes'), ("responseExamples", 'ShowContentTypes'), ("notesHeading", 'Maybe[str]'), ("renderCurlBasePath", 'Maybe[str]')])):  #827 (line in Coconut source)
    """
    data RenderingOptions = RenderingOptions {_requestExamples :: ShowContentTypes, _responseExamples :: ShowContentTypes, _notesHeading :: Maybe String, _renderCurlBasePath :: Maybe String}
    -- with a renderCurlBasePath, such as Just("http://localhost:8080"), there are
    --  commands to try
    """  #837 (line in Coconut source)


    #: defRenderingOptions :: RenderingOptions
    __slots__ = ()  #827 (line in Coconut source)
    _coconut_is_data = True  #827 (line in Coconut source)
    __match_args__ = ('requestExamples', 'responseExamples', 'notesHeading', 'renderCurlBasePath')  #827 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #827 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #827 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #827 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #827 (line in Coconut source)
    def __eq__(self, other):  #827 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #827 (line in Coconut source)
    def __hash__(self):  #827 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #827 (line in Coconut source)
    if not TYPE_CHECKING:  #827 (line in Coconut source)
        requestExamples: ShowContentTypes  #827 (line in Coconut source)
        responseExamples: ShowContentTypes  #827 (line in Coconut source)
        notesHeading: Maybe[str]  #827 (line in Coconut source)
        renderCurlBasePath: Maybe[str]  #827 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #827 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #827 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #827 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #827 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #827 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requestExamples, responseExamples, notesHeading, renderCurlBasePath,) = _coconut.data_field_getters(4)  #827 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #827 (line in Coconut source)
    def __new__(cls,  #827 (line in Coconut source)
        requestExamples: ShowContentTypes=AllContentTypes(),  #828 (line in Coconut source)
        responseExamples: ShowContentTypes=AllContentTypes(),  #829 (line in Coconut source)
        notesHeading: Maybe[str]=nothing,  #830 (line in Coconut source)
        renderCurlBasePath: Maybe[str]=nothing):  #831 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (requestExamples, responseExamples, notesHeading, renderCurlBasePath))  #827 (line in Coconut source)
    if not TYPE_CHECKING:  #827 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #827 (line in Coconut source)
        _field_defaults = {"requestExamples": __new__.__defaults__[0], "responseExamples": __new__.__defaults__[1], "notesHeading": __new__.__defaults__[2], "renderCurlBasePath": __new__.__defaults__[3]}  #827 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requestExamples', 'responseExamples', 'notesHeading', 'renderCurlBasePath'))  #827 (line in Coconut source)

defRenderingOptions: RenderingOptions = RenderingOptions()  #841 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #841 (line in Coconut source)


@_coconut_tco  #844 (line in Coconut source)
def markdown(api: API) -> str:  #844 (line in Coconut source)
    """
    markdown :: API -> String
    """  #847 (line in Coconut source)
    return _coconut_tail_call_of(markdownWith)(defRenderingOptions, api)  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(markdown)  #844 (line in Coconut source)


def markdownWith(options: RenderingOptions, api: API) -> str:  #851 (line in Coconut source)
    """
    markdownWith :: RenderingOptions -> API -> String
    """  #854 (line in Coconut source)
    return "".join([line + "\n" for line in (*(  #855 (line in Coconut source)
            line  #857 (line in Coconut source)
            for intro in api.apiIntros  #858 (line in Coconut source)
            for line in _section("## " + intro.introTitle, _paragraphs(intro.introBody))), *(  #859 (line in Coconut source)
            line  #862 (line in Coconut source)
            for endpoint, action in sorted(api.apiEndpoints.items(), key=_coconut.operator.itemgetter((0)))  #863 (line in Coconut source)
            for line in _endpoint(options, endpoint, action)))])  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(markdownWith)  #851 (line in Coconut source)


def _section(title: str, lines: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #869 (line in Coconut source)
    return [title, "", *lines, ""]  #869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_section)  #869 (line in Coconut source)


@_coconut_tco  #872 (line in Coconut source)
def _section_of(title: str, lines: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #872 (line in Coconut source)
    """A section, if there's anything in it."""  #873 (line in Coconut source)
    if lines:  #874 (line in Coconut source)
        return _coconut_tail_call_of(_section)(title, lines)  #874 (line in Coconut source)
    return []  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_section_of)  #872 (line in Coconut source)


@_coconut_tco  #877 (line in Coconut source)
def _paragraphs(paragraphs: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #877 (line in Coconut source)
    if paragraphs:  #878 (line in Coconut source)
        return _coconut_tail_call_of("\n\n".join(paragraphs).split)("\n")  #878 (line in Coconut source)
    return []  #878 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraphs)  #877 (line in Coconut source)


def _endpoint(options: RenderingOptions, endpoint: Endpoint, action: Action) -> _coconut.typing.Sequence[str]:  #882 (line in Coconut source)
    _coconut_where_verb_0 = endpoint.method.decode()  #908 (line in Coconut source)


    return [f"## {_coconut_where_verb_0} {showPath(endpoint.path)}",  #883 (line in Coconut source)
        "",  #884 (line in Coconut source)
        *_notes(options, action.notes),  #885 (line in Coconut source)
        *_auth(action.authInfo),  #886 (line in Coconut source)
        *_section_of(  #887 (line in Coconut source)
            "### Captures:",  #888 (line in Coconut source)
            [f"- *{cap.capSymbol}*: {cap.capDesc}" for cap in action.captures]),  #889 (line in Coconut source)
        *_section_of("### Headers:", [  #891 (line in Coconut source)
            f"- This endpoint is sensitive to the value of the **{name.original.decode()}** HTTP header."  #892 (line in Coconut source)
            for name, _ in action.headers]),  #893 (line in Coconut source)
        *_section_of(  #895 (line in Coconut source)
            f"### {_coconut_where_verb_0} Parameters:",  #896 (line in Coconut source)
            [line for param in action.params for line in _param(_coconut_where_verb_0, param)]),  #897 (line in Coconut source)
        *maybe([],  #899 (line in Coconut source)
            lambda frag: _section("### Fragment:", [f"- *{frag.fragSymbol}*: {frag.fragDesc}",]),  #901 (line in Coconut source)
            action.fragment),  #902 (line in Coconut source)
        *_request(options, action),  #904 (line in Coconut source)
        *_response(options, action.response),  #905 (line in Coconut source)
        *maybe([], lambda base: _curl(base, endpoint, action), options.renderCurlBasePath)]  #906 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_endpoint)  #882 (line in Coconut source)


@_coconut_tco  #911 (line in Coconut source)
def _notes(options: RenderingOptions, notes: _coconut.typing.Sequence[DocNote]) -> _coconut.typing.Sequence[str]:  #911 (line in Coconut source)
    _coconut_where_lines_0 = lambda level: [  #916 (line in Coconut source)
        line  #917 (line in Coconut source)
        for note in notes  #918 (line in Coconut source)
        for line in _section(f"{level} {note.noteTitle}", _paragraphs(note.noteBody))]  #919 (line in Coconut source)


    return _coconut_tail_call_of(maybe)(  #911 (line in Coconut source)
        _coconut_where_lines_0("###"),  #912 (line in Coconut source)
        lambda heading: [f"### {heading}", "", *_coconut_where_lines_0("####")] if notes else [],  #913 (line in Coconut source)
        options.notesHeading)  #914 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_notes)  #911 (line in Coconut source)


def _auth(infos: _coconut.typing.Sequence[DocAuthentication]) -> _coconut.typing.Sequence[str]:  #923 (line in Coconut source)
    return [*_section("### Authentication", [info.authIntro for info in infos]),  #924 (line in Coconut source)
        "Clients must supply the following data",  #925 (line in Coconut source)
        "",  #926 (line in Coconut source)
        *(info.authDataRequired for info in infos),  #927 (line in Coconut source)
        ""  #928 (line in Coconut source)
        ] if infos else []  #929 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_auth)  #923 (line in Coconut source)


def _param(verb: str, param: DocQueryParam) -> _coconut.typing.Sequence[str]:  #932 (line in Coconut source)
    return [f"- {param.paramName}", *(  #933 (line in Coconut source)
            [f"     - **Values**: *{', '.join(param.paramValues)}*",]  #935 (line in Coconut source)
            if param.paramValues  #936 (line in Coconut source)
            else []),  #937 (line in Coconut source)
        f"     - **Description**: {param.paramDesc}", *([  #939 (line in Coconut source)
            f"     - This parameter is a **list**. All {verb} parameters with the name {param.paramName}[]"  #941 (line in Coconut source)
            + " will forward their values in a list to the handler.",  #942 (line in Coconut source)
        ] if param.paramKind == List() else []), *([  #943 (line in Coconut source)
            "     - This parameter is a **flag**. This means no value is expected to be associated to this parameter.",  #945 (line in Coconut source)
        ] if param.paramKind == Flag() else []),  #946 (line in Coconut source)
        ""]  #947 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param)  #932 (line in Coconut source)


def _request(options: RenderingOptions, action: Action) -> _coconut.typing.Sequence[str]:  #951 (line in Coconut source)
    return ["### Request:",  #952 (line in Coconut source)
        "",  #953 (line in Coconut source)
        *_format_types(action.rqtypes),  #954 (line in Coconut source)
        *_format_bodies(options.requestExamples, action.rqbody)  #955 (line in Coconut source)
        ] if action.rqtypes or action.rqbody else []  #956 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request)  #951 (line in Coconut source)


def _response(options: RenderingOptions, res: Response) -> _coconut.typing.Sequence[str]:  #959 (line in Coconut source)
    return ["### Response:",  #960 (line in Coconut source)
        "",  #961 (line in Coconut source)
        f"- Status code {res.respStatus}",  #962 (line in Coconut source)
        fr"- Headers: {show([(name.original.decode(), given.decode()) for name, given in res.respHeaders])}",  #963 (line in Coconut source)
        "",  #964 (line in Coconut source)
        *_format_types(res.respTypes),  #965 (line in Coconut source)
        *_format_body_of(options, res.respBody)]  #966 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_response)  #959 (line in Coconut source)


if TYPE_CHECKING:  #970 (line in Coconut source)
    @_coconut_tco  #970 (line in Coconut source)
    def _format_body_of(options: RenderingOptions, bodies: _coconut.typing.Sequence[_Body]) -> _coconut.typing.Sequence[str]:  #970 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((bodies,)))  #972 (line in Coconut source)
        if _coconut.isinstance(bodies, _coconut.abc.Sequence) and not _coconut.isinstance(bodies, (_coconut.str, _coconut.bytes)) and _coconut.len(bodies) == 0:  #972 (line in Coconut source)
            return ["- No response body", ""]  #972 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bodies,)))  #973 (line in Coconut source)
        if _coconut.isinstance(bodies, _coconut.abc.Sequence) and not _coconut.isinstance(bodies, (_coconut.str, _coconut.bytes)) and _coconut.len(bodies) == 1 and _coconut.bool():  #973 (line in Coconut source)
            _coconut_case_item_12 = bodies[0]  # pyright: ignore[reportGeneralTypeIssues]  #973 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #973 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 3  #973 (line in Coconut source)
            _coconut_case_item_13 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #973 (line in Coconut source)
            assert _coconut_case_item_13 == ""  #973 (line in Coconut source)
            media = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #973 (line in Coconut source)
            body = _coconut_case_item_12[2]  # pyright: ignore[reportGeneralTypeIssues]  #973 (line in Coconut source)
            return ["- Response body as below.", *_contents(media, body)]  #973 (line in Coconut source)
        return _format_bodies(options.responseExamples, bodies)  #974 (line in Coconut source)


else:  #970 (line in Coconut source)
    @_coconut_tco  #970 (line in Coconut source)
    @_coconut_match_params('0 options, bodies', {"options": 'RenderingOptions', "bodies": '_coconut.typing.Sequence[_Body]', "return": '_coconut.typing.Sequence[str]'})  #970 (line in Coconut source)
    def _format_body_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #970 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #970 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #970 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #970 (line in Coconut source)
        if not _coconut_match_check_9:  #972 (line in Coconut source)
            if not TYPE_CHECKING:  #972 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #972 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 0:  #972 (line in Coconut source)
                if _coconut_match_args_len == 2:  #972 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[1]  #972 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list) or _coconut.isinstance(_coconut_match_temp_66, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_66, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_66) == 0):  #972 (line in Coconut source)
                        if not _coconut_match_kwargs:  #972 (line in Coconut source)
                            _coconut_match_check_9 = True  #972 (line in Coconut source)
                if _coconut_match_check_9:  #972 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_66, _coconut.str_like_types)):  #972 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #972 (line in Coconut source)

                    return ["- No response body", ""]  #972 (line in Coconut source)

        if not _coconut_match_check_9:  #973 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 1:  #973 (line in Coconut source)
                if _coconut_match_args_len == 2:  #973 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1]  #973 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_67, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_67) == 1):  #973 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_temp_67[0]  #973 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_68, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_68) == 3) and (_coconut_match_temp_68[0] == ""):  #973 (line in Coconut source)
                            _coconut_match_set_name_media = _coconut_match_temp_68[1]  #973 (line in Coconut source)
                            _coconut_match_set_name_body = _coconut_match_temp_68[2]  #973 (line in Coconut source)
                            if not _coconut_match_kwargs:  #973 (line in Coconut source)
                                _coconut_match_check_9 = True  #973 (line in Coconut source)
                if _coconut_match_check_9:  #973 (line in Coconut source)
                    media = _coconut_match_set_name_media  #973 (line in Coconut source)
                    body = _coconut_match_set_name_body  #973 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #973 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [("", media, body)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #973 (line in Coconut source)

                    return ["- Response body as below.", *_contents(media, body)]  #973 (line in Coconut source)

        if not _coconut_match_check_9:  #974 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bodies" in _coconut_match_kwargs)):  #974 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #974 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bodies")  #974 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_69  #974 (line in Coconut source)
                _coconut_match_set_name_bodies = _coconut_match_temp_70  #974 (line in Coconut source)
                if not _coconut_match_kwargs:  #974 (line in Coconut source)
                    _coconut_match_check_9 = True  #974 (line in Coconut source)
            if _coconut_match_check_9:  #974 (line in Coconut source)
                options = _coconut_match_set_name_options  #974 (line in Coconut source)
                bodies = _coconut_match_set_name_bodies  #974 (line in Coconut source)

                return _coconut_tail_call_of(_format_bodies)(options.responseExamples, bodies)  #974 (line in Coconut source)



        if _coconut_match_check_9 is False:  #970 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_body_of', _coconut_match_args, _coconut_match_kwargs)  #970 (line in Coconut source)




@_coconut_tco  #977 (line in Coconut source)
def _shown_media(media: MediaType) -> str:  #977 (line in Coconut source)
    return _coconut_tail_call_of(renderHeader(media).decode)()  #977 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_media)  #977 (line in Coconut source)


@_coconut_tco  #980 (line in Coconut source)
def _format_types(types: _coconut.typing.Sequence[MediaType]) -> _coconut.typing.Sequence[str]:  #980 (line in Coconut source)
    if types:  #985 (line in Coconut source)
        return _coconut_tail_call_of(_section)(  #981 (line in Coconut source)
                "- Supported content types are:",  #982 (line in Coconut source)
                [f"    - `{_shown_media(media)}`" for media in types])  #983 (line in Coconut source)
    return []  #985 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_types)  #980 (line in Coconut source)


def _format_bodies(shown: ShowContentTypes, bodies: _coconut.typing.Sequence[_Body]) -> _coconut.typing.Sequence[str]:  #990 (line in Coconut source)
    """Each example once, with all of the types that it's the same in."""  #991 (line in Coconut source)
    return [  #992 (line in Coconut source)
        line  #993 (line in Coconut source)
        for (about, body), medias in collectby(  #994 (line in Coconut source)
            lambda body: (body[0], body[2]), bodies, value_func=_coconut.operator.itemgetter((1))  #995 (line in Coconut source)
        ).items()  #996 (line in Coconut source)
        for line in (  #997 (line in Coconut source)
            "- {} ({}):".format(  #998 (line in Coconut source)
                about or "Example",  #999 (line in Coconut source)
                ", ".join([f"`{_shown_media(media)}`" for media in (  #1000 (line in Coconut source)
                    medias if shown == AllContentTypes() else medias[:1])])),  #1001 (line in Coconut source)
            *_contents(medias[0], body))]  #1004 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_bodies)  #990 (line in Coconut source)


_LANGUAGES = frozendict({  #1009 (line in Coconut source)
    "text/html": "html",  #1010 (line in Coconut source)
    "application/xml": "xml",  #1011 (line in Coconut source)
    "text/xml": "xml",  #1012 (line in Coconut source)
    "application/json": "json",  #1013 (line in Coconut source)
    "application/javascript": "javascript",  #1014 (line in Coconut source)
    "text/css": "css"})  #1015 (line in Coconut source)


def _contents(media: MediaType, body: bytes) -> _coconut.typing.Sequence[str]:  #1019 (line in Coconut source)
    return ["",  #1020 (line in Coconut source)
        "```" + _LANGUAGES.get(_shown_media(media).split(";")[0], ""),  #1021 (line in Coconut source)
        body.decode("utf-8", "replace"),  #1022 (line in Coconut source)
        "```",  #1023 (line in Coconut source)
        ""]  #1024 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #1019 (line in Coconut source)


@_coconut_tco  #1028 (line in Coconut source)
def _curl(  #1028 (line in Coconut source)
    base: str,  #1029 (line in Coconut source)
    endpoint: Endpoint,  #1030 (line in Coconut source)
    action: Action) -> _coconut.typing.Sequence[str]:  #1031 (line in Coconut source)
    return _coconut_tail_call_of(_section)("### Sample Request:", [  #1032 (line in Coconut source)
        "```bash",  #1033 (line in Coconut source)
        " \\\n".join([  #1034 (line in Coconut source)
            f"curl -X{endpoint.method.decode()}", *(  #1035 (line in Coconut source)
                f"  -H {_quoted(f'Content-Type: {_shown_media(media)}')}"  #1037 (line in Coconut source)
                for _, media, _ in action.rqbody[:1]), *(  #1038 (line in Coconut source)
                f"  -H {_quoted(f'{name.original.decode()}: {given.decode()}')}"  #1041 (line in Coconut source)
                for name, given in action.headers),  #1042 (line in Coconut source)
            *(f"  -d {_quoted(body.decode())}" for _, _, body in action.rqbody[:1]),  #1044 (line in Coconut source)
            f"  {base}{showPath(endpoint.path)}"]),  #1045 (line in Coconut source)
        "```"])  #1047 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_curl)  #1028 (line in Coconut source)


def _quoted(s: str) -> str:  #1051 (line in Coconut source)
    return ('"' + "".join(["\\" + c if c in '"\\$`' else c for c in s]) + '"')  #1052 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #1051 (line in Coconut source)


__all__ = [  #1056 (line in Coconut source)
    "docsFor",  #1057 (line in Coconut source)
    "docs",  #1058 (line in Coconut source)
    "pretty",  #1059 (line in Coconut source)
    "PrettyJSON",  #1060 (line in Coconut source)
    "markdown",  #1061 (line in Coconut source)
    "markdownWith",  #1062 (line in Coconut source)
    "RenderingOptions",  #1063 (line in Coconut source)
    "defRenderingOptions",  #1064 (line in Coconut source)
    "ShowContentTypes",  #1065 (line in Coconut source)
    "AllContentTypes",  #1066 (line in Coconut source)
    "FirstContentType",  #1067 (line in Coconut source)
    "docsWith",  #1068 (line in Coconut source)
    "docsWithIntros",  #1069 (line in Coconut source)
    "docsWithOptions",  #1070 (line in Coconut source)
    "ExtraInfo",  #1071 (line in Coconut source)
    "extraInfo",  #1072 (line in Coconut source)
    "DocOptions",  #1073 (line in Coconut source)
    "defaultDocOptions",  #1074 (line in Coconut source)
    "Samples",  #1075 (line in Coconut source)
    "toSamples",  #1076 (line in Coconut source)
    "toSample",  #1077 (line in Coconut source)
    "noSamples",  #1078 (line in Coconut source)
    "singleSample",  #1079 (line in Coconut source)
    "samples",  #1080 (line in Coconut source)
    "sampleByteString",  #1081 (line in Coconut source)
    "sampleByteStrings",  #1082 (line in Coconut source)
    "Endpoint",  #1083 (line in Coconut source)
    "defEndpoint",  #1084 (line in Coconut source)
    "showPath",  #1085 (line in Coconut source)
    "API",  #1086 (line in Coconut source)
    "emptyAPI",  #1087 (line in Coconut source)
    "DocAuthentication",  #1088 (line in Coconut source)
    "DocCapture",  #1089 (line in Coconut source)
    "DocQueryParam",  #1090 (line in Coconut source)
    "ParamKind",  #1091 (line in Coconut source)
    "Normal",  #1092 (line in Coconut source)
    "List",  #1093 (line in Coconut source)
    "Flag",  #1094 (line in Coconut source)
    "DocFragment",  #1095 (line in Coconut source)
    "DocNote",  #1096 (line in Coconut source)
    "DocIntro",  #1097 (line in Coconut source)
    "Response",  #1098 (line in Coconut source)
    "combineResponse",  #1099 (line in Coconut source)
    "defResponse",  #1100 (line in Coconut source)
    "Action",  #1101 (line in Coconut source)
    "combineAction",  #1102 (line in Coconut source)
    "defAction",  #1103 (line in Coconut source)
    "single"]  #1104 (line in Coconut source)
