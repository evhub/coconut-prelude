#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x67dc6a76

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #31 (line in Coconut source)
    import typing as T  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    try:  #31 (line in Coconut source)
        T = _coconut.typing  #31 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #31 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #31 (line in Coconut source)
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
from prelude.typevars import TypeForm  #50 (line in Coconut source)
from prelude.util import field_types  #51 (line in Coconut source)
from prelude.util import type_parts  #51 (line in Coconut source)
from prelude.Web.HttpApiData import toHeader  #52 (line in Coconut source)


# What there is to say:


@deriving(Ord)  #58 (line in Coconut source)
class Endpoint(_coconut.typing.NamedTuple("Endpoint", [("path", 'T.Tuple[str, ...]'), ("method", 'bytes')])):  #59 (line in Coconut source)
    """
    data Endpoint = Endpoint {_path :: [String], _method :: Method}
    -- it's shown as "GET" /users/:id
    """  #63 (line in Coconut source)

    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('path', 'method')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        path: T.Tuple[str, ...]  #59 (line in Coconut source)
        method: bytes  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, method,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    def __new__(cls, path: T.Tuple[str, ...]=(), method: bytes=b"GET"):  #59 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (path, method))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #59 (line in Coconut source)
        _field_defaults = {"path": __new__.__defaults__[0], "method": __new__.__defaults__[1]}  #59 (line in Coconut source)

    def __repr__(self) -> str:  #65 (line in Coconut source)
        return f'"{self.method.decode()}" {showPath(self.path)}'  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'method'))  #65 (line in Coconut source)

def showPath(path: _coconut.typing.Sequence[str]) -> str:  #68 (line in Coconut source)
    """
    showPath :: [String] -> String
    """  #71 (line in Coconut source)
    return "".join(("/" + name for name in path)) or "/"  #72 (line in Coconut source)


#: defEndpoint :: Endpoint
if not TYPE_CHECKING: _coconut_lazy_annotate_def(showPath)  #68 (line in Coconut source)


defEndpoint: Endpoint = Endpoint()  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


class DocCapture(_coconut.typing.NamedTuple("DocCapture", [("capSymbol", 'str'), ("capDesc", 'str')])):  #79 (line in Coconut source)
    """
    data DocCapture = DocCapture {_capSymbol :: String, _capDesc :: String}
    """  #82 (line in Coconut source)


    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('capSymbol', 'capDesc')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        capSymbol: str  #79 (line in Coconut source)
        capDesc: str  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (capSymbol, capDesc,) = _coconut.data_field_getters(2)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('capSymbol', 'capDesc'))  #79 (line in Coconut source)

class _coconut_union_ParamKind(_coconut.union_base):  #85 (line in Coconut source)
    """
    data ParamKind = Normal | List | Flag
    -- for a QueryParam, QueryParams, or QueryFlag
    """  #89 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Normal], _coconut.typing.Type[List], _coconut.typing.Type[Flag]], ...]]'  #85 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ParamKind]]'  #85 (line in Coconut source)
    else:  #85 (line in Coconut source)
        _coconut_union_variants = ('Normal', 'List', 'Flag')  #85 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ParamKind'))(_coconut_union_ParamKind)  #85 (line in Coconut source)
class Normal(_coconut_union_ParamKind, _coconut.collections.namedtuple("Normal", ()), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ()  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)

class List(_coconut_union_ParamKind, _coconut.collections.namedtuple("List", ()), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ()  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

class Flag(_coconut_union_ParamKind, _coconut.collections.namedtuple("Flag", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)



if TYPE_CHECKING:  #85 (line in Coconut source)
    ParamKind = Normal | List | Flag  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    _coconut_union_ParamKind.__union_variants__ = (Normal, List, Flag)  #85 (line in Coconut source)
    _coconut_union_ParamKind.__union__ = _coconut_union_ParamKind  #85 (line in Coconut source)
    ParamKind = _coconut_union_ParamKind  #85 (line in Coconut source)

class DocQueryParam(_coconut.typing.NamedTuple("DocQueryParam", [("paramName", 'str'), ("paramValues", '_coconut.typing.Sequence[str]'), ("paramDesc", 'str'), ("paramKind", 'ParamKind')])):  #95 (line in Coconut source)
    """
    data DocQueryParam = DocQueryParam {_paramName :: String, _paramValues :: [String], _paramDesc :: String, _paramKind :: ParamKind}
    -- paramValues are examples, or all of them if there are only a few
    """  #104 (line in Coconut source)


    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('paramName', 'paramValues', 'paramDesc', 'paramKind')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        paramName: str  #95 (line in Coconut source)
        paramValues: _coconut.typing.Sequence[str]  #95 (line in Coconut source)
        paramDesc: str  #95 (line in Coconut source)
        paramKind: ParamKind  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName, paramValues, paramDesc, paramKind,) = _coconut.data_field_getters(4)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    def __new__(cls,  #95 (line in Coconut source)
        paramName: str,  #96 (line in Coconut source)
        paramValues: _coconut.typing.Sequence[str],  #97 (line in Coconut source)
        paramDesc: str,  #98 (line in Coconut source)
        paramKind: ParamKind=Normal()):  #99 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (paramName, paramValues, paramDesc, paramKind))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #95 (line in Coconut source)
        _field_defaults = {"paramKind": __new__.__defaults__[0]}  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName', 'paramValues', 'paramDesc', 'paramKind'))  #95 (line in Coconut source)

class DocFragment(_coconut.typing.NamedTuple("DocFragment", [("fragSymbol", 'str'), ("fragDesc", 'str')])):  #107 (line in Coconut source)
    """
    data DocFragment = DocFragment {_fragSymbol :: String, _fragDesc :: String}
    """  #110 (line in Coconut source)


    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('fragSymbol', 'fragDesc')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        fragSymbol: str  #107 (line in Coconut source)
        fragDesc: str  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fragSymbol, fragDesc,) = _coconut.data_field_getters(2)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fragSymbol', 'fragDesc'))  #107 (line in Coconut source)

class DocIntro(_coconut.typing.NamedTuple("DocIntro", [("introTitle", 'str'), ("introBody", '_coconut.typing.Sequence[str]')])):  #113 (line in Coconut source)
    """
    data DocIntro = DocIntro {_introTitle :: String, _introBody :: [String]}
    -- a section to start with, and its paragraphs
    """  #117 (line in Coconut source)


    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('introTitle', 'introBody')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        introTitle: str  #113 (line in Coconut source)
        introBody: _coconut.typing.Sequence[str]  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (introTitle, introBody,) = _coconut.data_field_getters(2)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('introTitle', 'introBody'))  #113 (line in Coconut source)

class DocAuthentication(_coconut.typing.NamedTuple("DocAuthentication", [("authIntro", 'str'), ("authDataRequired", 'str')])):  #120 (line in Coconut source)
    """
    data DocAuthentication = DocAuthentication {_authIntro :: String, _authDataRequired :: String}
    """  #123 (line in Coconut source)


    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('authIntro', 'authDataRequired')  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        authIntro: str  #120 (line in Coconut source)
        authDataRequired: str  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authIntro, authDataRequired,) = _coconut.data_field_getters(2)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authIntro', 'authDataRequired'))  #120 (line in Coconut source)

class DocNote(_coconut.typing.NamedTuple("DocNote", [("noteTitle", 'str'), ("noteBody", '_coconut.typing.Sequence[str]')])):  #126 (line in Coconut source)
    """
    data DocNote = DocNote {_noteTitle :: String, _noteBody :: [String]}
    """  #129 (line in Coconut source)


    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('noteTitle', 'noteBody')  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        noteTitle: str  #126 (line in Coconut source)
        noteBody: _coconut.typing.Sequence[str]  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (noteTitle, noteBody,) = _coconut.data_field_getters(2)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('noteTitle', 'noteBody'))  #126 (line in Coconut source)

if TYPE_CHECKING:  #132 (line in Coconut source)
    _Body = _coconut.TypeAliasType("_Body", '(_coconut.typing.Tuple[str, MediaType, bytes])')  # type: _coconut.typing.TypeAlias  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    _Body = _coconut_type_alias('_Body', '(_coconut.typing.Tuple[str, MediaType, bytes])', _coconut.globals())  #132 (line in Coconut source)



class Response(_coconut.typing.NamedTuple("Response", [("respStatus", 'int'), ("respTypes", '_coconut.typing.Sequence[MediaType]'), ("respBody", '_coconut.typing.Sequence[_Body]'), ("respHeaders", '_coconut.typing.Sequence[Header]')])):  #135 (line in Coconut source)
    """
    data Response = Response {_respStatus :: Int, _respTypes :: [MediaType], _respBody :: [(Text, MediaType, ByteString)], _respHeaders :: [Header]}
    -- each example has a few words on when it's what you get
    """  #144 (line in Coconut source)


#: defResponse :: Response
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('respStatus', 'respTypes', 'respBody', 'respHeaders')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        respStatus: int  #135 (line in Coconut source)
        respTypes: _coconut.typing.Sequence[MediaType]  #135 (line in Coconut source)
        respBody: _coconut.typing.Sequence[_Body]  #135 (line in Coconut source)
        respHeaders: _coconut.typing.Sequence[Header]  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (respStatus, respTypes, respBody, respHeaders,) = _coconut.data_field_getters(4)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    def __new__(cls,  #135 (line in Coconut source)
        respStatus: int=200,  #136 (line in Coconut source)
        respTypes: _coconut.typing.Sequence[MediaType]=(),  #137 (line in Coconut source)
        respBody: _coconut.typing.Sequence[_Body]=(),  #138 (line in Coconut source)
        respHeaders: _coconut.typing.Sequence[Header]=()):  #139 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (respStatus, respTypes, respBody, respHeaders))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #135 (line in Coconut source)
        _field_defaults = {"respStatus": __new__.__defaults__[0], "respTypes": __new__.__defaults__[1], "respBody": __new__.__defaults__[2], "respHeaders": __new__.__defaults__[3]}  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('respStatus', 'respTypes', 'respBody', 'respHeaders'))  #135 (line in Coconut source)

defResponse: Response = Response()  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)


def combineResponse(res: Response, other: Response) -> Response:  #151 (line in Coconut source)
    """
    combineResponse :: Response -> Response -> Response
    -- with the first one's status
    """  #155 (line in Coconut source)
    return Response(  #156 (line in Coconut source)
        res.respStatus,  #157 (line in Coconut source)
        (*res.respTypes, *other.respTypes),  #158 (line in Coconut source)
        (*res.respBody, *other.respBody),  #159 (line in Coconut source)
        (*res.respHeaders, *other.respHeaders))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(combineResponse)  #151 (line in Coconut source)


class Action(_coconut.typing.NamedTuple("Action", [("authInfo", '_coconut.typing.Sequence[DocAuthentication]'), ("captures", '_coconut.typing.Sequence[DocCapture]'), ("headers", '_coconut.typing.Sequence[Header]'), ("params", '_coconut.typing.Sequence[DocQueryParam]'), ("fragment", 'Maybe[DocFragment]'), ("notes", '_coconut.typing.Sequence[DocNote]'), ("rqtypes", '_coconut.typing.Sequence[MediaType]'), ("rqbody", '_coconut.typing.Sequence[_Body]'), ("response", 'Response')])):  #164 (line in Coconut source)
    """
    data Action = Action {_authInfo :: [DocAuthentication], _captures :: [DocCapture], _headers :: [Header], _params :: [DocQueryParam], _fragment :: Maybe DocFragment, _notes :: [DocNote], _rqtypes :: [MediaType], _rqbody :: [(Text, MediaType, ByteString)], _response :: Response}
    -- all that there is to say about an Endpoint
    """  #178 (line in Coconut source)


#: defAction :: Action
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('authInfo', 'captures', 'headers', 'params', 'fragment', 'notes', 'rqtypes', 'rqbody', 'response')  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        authInfo: _coconut.typing.Sequence[DocAuthentication]  #164 (line in Coconut source)
        captures: _coconut.typing.Sequence[DocCapture]  #164 (line in Coconut source)
        headers: _coconut.typing.Sequence[Header]  #164 (line in Coconut source)
        params: _coconut.typing.Sequence[DocQueryParam]  #164 (line in Coconut source)
        fragment: Maybe[DocFragment]  #164 (line in Coconut source)
        notes: _coconut.typing.Sequence[DocNote]  #164 (line in Coconut source)
        rqtypes: _coconut.typing.Sequence[MediaType]  #164 (line in Coconut source)
        rqbody: _coconut.typing.Sequence[_Body]  #164 (line in Coconut source)
        response: Response  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authInfo, captures, headers, params, fragment, notes, rqtypes, rqbody, response,) = _coconut.data_field_getters(9)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    def __new__(cls,  #164 (line in Coconut source)
        authInfo: _coconut.typing.Sequence[DocAuthentication]=(),  #165 (line in Coconut source)
        captures: _coconut.typing.Sequence[DocCapture]=(),  #166 (line in Coconut source)
        headers: _coconut.typing.Sequence[Header]=(),  #167 (line in Coconut source)
        params: _coconut.typing.Sequence[DocQueryParam]=(),  #168 (line in Coconut source)
        fragment: Maybe[DocFragment]=nothing,  #169 (line in Coconut source)
        notes: _coconut.typing.Sequence[DocNote]=(),  #170 (line in Coconut source)
        rqtypes: _coconut.typing.Sequence[MediaType]=(),  #171 (line in Coconut source)
        rqbody: _coconut.typing.Sequence[_Body]=(),  #172 (line in Coconut source)
        response: Response=defResponse):  #173 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (authInfo, captures, headers, params, fragment, notes, rqtypes, rqbody, response))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #164 (line in Coconut source)
        _field_defaults = {"authInfo": __new__.__defaults__[0], "captures": __new__.__defaults__[1], "headers": __new__.__defaults__[2], "params": __new__.__defaults__[3], "fragment": __new__.__defaults__[4], "notes": __new__.__defaults__[5], "rqtypes": __new__.__defaults__[6], "rqbody": __new__.__defaults__[7], "response": __new__.__defaults__[8]}  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authInfo', 'captures', 'headers', 'params', 'fragment', 'notes', 'rqtypes', 'rqbody', 'response'))  #164 (line in Coconut source)

defAction: Action = Action()  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _adding(action: Action, **more: T.Any) -> Action:  #185 (line in Coconut source)
    return _coconut_tail_call_of(action._replace)(**{  #185 (line in Coconut source)
        name: (*getattr(action, name), *xs) for name, xs in more.items()})  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_adding)  #185 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def combineAction(action: Action, other: Action) -> Action:  #190 (line in Coconut source)
    """
    combineAction :: Action -> Action -> Action
    -- with the first one's status and fragment
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(_adding(action, **{  #195 (line in Coconut source)
        name: getattr(other, name)  #196 (line in Coconut source)
        for name in Action._fields  #197 (line in Coconut source)
        if name not in ("fragment", "response")  #198 (line in Coconut source)
        })._replace)(  #199 (line in Coconut source)
        fragment=other.fragment if action.fragment == nothing else action.fragment,  #200 (line in Coconut source)
        response=combineResponse(action.response, other.response))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(combineAction)  #190 (line in Coconut source)


if TYPE_CHECKING:  #205 (line in Coconut source)
    _Endpoints = _coconut.TypeAliasType("_Endpoints", 'T.Mapping[Endpoint, Action]')  # type: _coconut.typing.TypeAlias  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    _Endpoints = _coconut_type_alias('_Endpoints', 'T.Mapping[Endpoint, Action]', _coconut.globals())  #205 (line in Coconut source)



@_coconut_tco  #208 (line in Coconut source)
def _combined(endpoints: _Endpoints, others: _Endpoints) -> _Endpoints:  #208 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #208 (line in Coconut source)
        **endpoints, **{  #209 (line in Coconut source)
            key: combineAction(endpoints[key], action) if key in endpoints else action  #211 (line in Coconut source)
            for key, action in others.items()}})  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #208 (line in Coconut source)


class API(_coconut.typing.NamedTuple("API", [("apiIntros", '_coconut.typing.Sequence[DocIntro]'), ("apiEndpoints", '_Endpoints')])):  #217 (line in Coconut source)
    """
    data API = API {_apiIntros :: [DocIntro], _apiEndpoints :: HashMap Endpoint Action}
    """  #220 (line in Coconut source)

    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ('apiIntros', 'apiEndpoints')  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        apiIntros: _coconut.typing.Sequence[DocIntro]  #217 (line in Coconut source)
        apiEndpoints: _Endpoints  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (apiIntros, apiEndpoints,) = _coconut.data_field_getters(2)  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)
    def __new__(cls, apiIntros: _coconut.typing.Sequence[DocIntro]=(), apiEndpoints: _Endpoints=frozendict()):  #217 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (apiIntros, apiEndpoints))  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #217 (line in Coconut source)
        _field_defaults = {"apiIntros": __new__.__defaults__[0], "apiEndpoints": __new__.__defaults__[1]}  #217 (line in Coconut source)

    def __mappend__(self, other: API) -> API:  #222 (line in Coconut source)
        return API(  #222 (line in Coconut source)
            (*self.apiIntros, *other.apiIntros),  #223 (line in Coconut source)
            _combined(self.apiEndpoints, other.apiEndpoints))  #224 (line in Coconut source)


    @staticmethod  #227 (line in Coconut source)
    def __mempty__() -> API:  #228 (line in Coconut source)
        return API()  #228 (line in Coconut source)


#: emptyAPI :: API

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('apiIntros', 'apiEndpoints'))  #228 (line in Coconut source)

emptyAPI: API = API()  #232 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)


def single(endpoint: Endpoint, action: Action) -> API:  #235 (line in Coconut source)
    """
    single :: Endpoint -> Action -> API
    """  #238 (line in Coconut source)
    return API((), frozendict({endpoint: action}))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #235 (line in Coconut source)


class ExtraInfo(_coconut.typing.NamedTuple("ExtraInfo", [("endpoints", '_Endpoints')])):  #242 (line in Coconut source)
    """
    newtype ExtraInfo api = ExtraInfo (HashMap Endpoint Action)
    """  #245 (line in Coconut source)

    __slots__ = ()  #242 (line in Coconut source)
    _coconut_is_data = True  #242 (line in Coconut source)
    __match_args__ = ('endpoints',)  #242 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #242 (line in Coconut source)
    def __eq__(self, other):  #242 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #242 (line in Coconut source)
    def __hash__(self):  #242 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #242 (line in Coconut source)
    if not TYPE_CHECKING:  #242 (line in Coconut source)
        endpoints: _Endpoints  #242 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #242 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #242 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #242 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #242 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #242 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (endpoints,) = _coconut.data_field_getters(1)  #242 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #242 (line in Coconut source)
    def __new__(cls, endpoints: _Endpoints=frozendict()):  #242 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (endpoints,))  #242 (line in Coconut source)
    if not TYPE_CHECKING:  #242 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #242 (line in Coconut source)
        _field_defaults = {"endpoints": __new__.__defaults__[0]}  #242 (line in Coconut source)

    def __mappend__(self, other: ExtraInfo) -> ExtraInfo:  #247 (line in Coconut source)
        return ExtraInfo(  #247 (line in Coconut source)
            _combined(self.endpoints, other.endpoints))  #248 (line in Coconut source)


    @staticmethod  #251 (line in Coconut source)
    def __mempty__() -> ExtraInfo:  #252 (line in Coconut source)
        return ExtraInfo()  #252 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('endpoints',))  #252 (line in Coconut source)

if TYPE_CHECKING:  #255 (line in Coconut source)
    Description = _coconut.TypeAliasType("Description", '_coconut.typing.Union[DocCapture, DocQueryParam, DocFragment, DocAuthentication]')  # type: _coconut.typing.TypeAlias  #255 (line in Coconut source)
else:  #255 (line in Coconut source)
    Description = _coconut_type_alias('Description', '_coconut.typing.Union[DocCapture, DocQueryParam, DocFragment, DocAuthentication]', _coconut.globals())  #255 (line in Coconut source)



class DocOptions(_coconut.typing.NamedTuple("DocOptions", [("maxSamples", 'int'), ("described", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Union[Api[T.Any, T.Any], _A.Combinator[T.Any, T.Any]], Description])]')])):  #258 (line in Coconut source)
    """
    data DocOptions = DocOptions {_maxSamples :: Int}
    -- maxSamples is how many examples there can be of each body, and described
    --  what the parts of routes are for (which Haskell has ToCapture, ToParam,
    --  ToFragment, and ToAuthInfo for)
    """  #264 (line in Coconut source)


#: defaultDocOptions :: DocOptions
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ('maxSamples', 'described')  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        maxSamples: int  #258 (line in Coconut source)
        described: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Union[Api[T.Any, T.Any], _A.Combinator[T.Any, T.Any]], Description])]  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSamples, described,) = _coconut.data_field_getters(2)  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)
    def __new__(cls, maxSamples: int=5, described: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Union[Api[T.Any, T.Any], _A.Combinator[T.Any, T.Any]], Description])]=()):  #258 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSamples, described))  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #258 (line in Coconut source)
        _field_defaults = {"maxSamples": __new__.__defaults__[0], "described": __new__.__defaults__[1]}  #258 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSamples', 'described'))  #258 (line in Coconut source)

defaultDocOptions: DocOptions = DocOptions()  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #268 (line in Coconut source)


# Samples:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #274 (line in Coconut source)
if TYPE_CHECKING:  #274 (line in Coconut source)
    Samples = _coconut.TypeAliasType("Samples", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut_typevar_A_0])]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #274 (line in Coconut source)
else:  #274 (line in Coconut source)
    Samples = _coconut_type_alias('Samples', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut_typevar_A_0])]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #274 (line in Coconut source)


# more than anyone would read
_ENOUGH = 100  #277 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #280 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def toSamples(tp: TypeForm[_coconut_typevar_A_1]) -> Samples[_coconut_typevar_A_1]:  #280 (line in Coconut source)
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
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(_samples)(tp, ())  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSamples)  #280 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _samples(tp: T.Any, within: T.Tuple[T.Any, ...]) -> T.Any:  #298 (line in Coconut source)
# (a type that's inside of itself has to end somewhere)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #301 (line in Coconut source)


    if within.count(tp) > 1:  #300 (line in Coconut source)
        return []  #300 (line in Coconut source)
    return _coconut_tail_call_of(_samples_of)(_coconut_where_origin_0, _coconut_where_args_0, tp, _coconut_complex_partial(_samples, {1: (*within, tp)}, 2, ()))  #300 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_samples)  #298 (line in Coconut source)


if TYPE_CHECKING:  #304 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    def _samples_of(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, inside: _coconut.typing.Callable[[T.Any], Samples[T.Any]]) -> Samples[T.Any]:  #304 (line in Coconut source)

        _coconut_case_item_0 = origin  #311 (line in Coconut source)
        if _coconut.bool():  #311 (line in Coconut source)
            return samples([False, True])  #311 (line in Coconut source)
        _coconut_case_origin_0 = origin  #312 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__toSamples__"):  #316 (line in Coconut source)
            return method(_coconut_case_origin_0, "__toSamples__")(*args)  #317 (line in Coconut source)
        if origin is None:  #318 (line in Coconut source)
            return singleSample(None)  #318 (line in Coconut source)
        _coconut_case_item_1 = origin  #319 (line in Coconut source)
        if _coconut.bool():  #319 (line in Coconut source)
            return singleSample(None)  #319 (line in Coconut source)
        _coconut_case_item_2 = origin  #320 (line in Coconut source)
        if _coconut.bool():  #320 (line in Coconut source)
            return samples([LT(), EQ(), GT()])  #320 (line in Coconut source)
        if _coconut.bool():  #321 (line in Coconut source)
            return [found for arg in args for found in inside(arg)]  #321 (line in Coconut source)
        _coconut_case_item_3 = origin  #322 (line in Coconut source)
        _coconut_case_item_4 = args  #322 (line in Coconut source)
        if _coconut.bool():  #322 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #322 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #322 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #322 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #322 (line in Coconut source)
            return _all_of(tuple, inside(_coconut_case_tp_0))  #322 (line in Coconut source)
        _coconut_case_item_6 = origin  #323 (line in Coconut source)
        if _coconut.bool():  #323 (line in Coconut source)
            return _products(  #323 (line in Coconut source)
                lambda *xs: xs, [inside(arg) for arg in args])  #324 (line in Coconut source)
        _coconut_case_item_7 = args  #326 (line in Coconut source)
        if _coconut.bool():  #326 (line in Coconut source)
            _coconut_case_origin_1 = _coconut_sentinel  #326 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #326 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 1  #326 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #326 (line in Coconut source)
            if _coconut_case_origin_1 in (list, _abc.Sequence, _abc.Iterable):  #330 (line in Coconut source)
                return _all_of(list, inside(_coconut_case_tp_1))  #331 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #332 (line in Coconut source)
        if constructors_of(_coconut_case_origin_2):  #332 (line in Coconut source)
            return _sums([  #332 (line in Coconut source)
                _products(  #333 (line in Coconut source)
                    con, [inside(field) for field in field_types(con, args, _coconut_case_origin_2).values()])  #334 (line in Coconut source)
                for con in constructors_of(_coconut_case_origin_2)])  #336 (line in Coconut source)
        return noInstance("ToSample", tp)  #338 (line in Coconut source)


else:  #304 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, inside', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "inside": '_coconut.typing.Callable[[T.Any], Samples[T.Any]]', "return": 'Samples[T.Any]'})  #305 (line in Coconut source)
    def _samples_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #304 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #304 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #304 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #304 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #304 (line in Coconut source)
        if not _coconut_match_check_0:  #311 (line in Coconut source)
            if _coconut_match_args_len == 4:  #311 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #311 (line in Coconut source)
                    if not _coconut_match_kwargs:  #311 (line in Coconut source)
                        _coconut_match_check_0 = True  #311 (line in Coconut source)
            if _coconut_match_check_0:  #311 (line in Coconut source)

                return _coconut_tail_call_of(samples)([False, True])  #311 (line in Coconut source)

        if not _coconut_match_check_0:  #312 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #312 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #312 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #312 (line in Coconut source)
                if not _coconut_match_kwargs:  #312 (line in Coconut source)
                    _coconut_match_check_0 = True  #312 (line in Coconut source)
            if _coconut_match_check_0:  #312 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #312 (line in Coconut source)
                args = _coconut_match_set_name_args  #312 (line in Coconut source)
                if (defines)(origin, "__toSamples__"):  #316 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__toSamples__"))(*args)  #317 (line in Coconut source)
                else:  #316 (line in Coconut source)
                    _coconut_match_check_0 = False  #312 (line in Coconut source)

        if not _coconut_match_check_0:  #318 (line in Coconut source)
            if _coconut_match_args_len == 4:  #318 (line in Coconut source)
                if _coconut_match_args[0] is None:  #318 (line in Coconut source)
                    if not _coconut_match_kwargs:  #318 (line in Coconut source)
                        _coconut_match_check_0 = True  #318 (line in Coconut source)
            if _coconut_match_check_0:  #318 (line in Coconut source)

                return _coconut_tail_call_of(singleSample)(None)  #318 (line in Coconut source)

        if not _coconut_match_check_0:  #319 (line in Coconut source)
            if _coconut_match_args_len == 4:  #319 (line in Coconut source)
                if _coconut_match_args[0] == type(None):  #319 (line in Coconut source)
                    if not _coconut_match_kwargs:  #319 (line in Coconut source)
                        _coconut_match_check_0 = True  #319 (line in Coconut source)
            if _coconut_match_check_0:  #319 (line in Coconut source)

                return _coconut_tail_call_of(singleSample)(None)  #319 (line in Coconut source)

        if not _coconut_match_check_0:  #320 (line in Coconut source)
            if _coconut_match_args_len == 4:  #320 (line in Coconut source)
                if _coconut_match_args[0] == Ordering:  #320 (line in Coconut source)
                    if not _coconut_match_kwargs:  #320 (line in Coconut source)
                        _coconut_match_check_0 = True  #320 (line in Coconut source)
            if _coconut_match_check_0:  #320 (line in Coconut source)

                return _coconut_tail_call_of(samples)([LT(), EQ(), GT()])  #320 (line in Coconut source)

        if not _coconut_match_check_0:  #321 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #321 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #321 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #321 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #321 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #321 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_0  #321 (line in Coconut source)
                    if not _coconut_match_kwargs:  #321 (line in Coconut source)
                        _coconut_match_check_0 = True  #321 (line in Coconut source)
            if _coconut_match_check_0:  #321 (line in Coconut source)
                args = _coconut_match_set_name_args  #321 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #321 (line in Coconut source)

                return [found for arg in args for found in inside(arg)]  #321 (line in Coconut source)

        if not _coconut_match_check_0:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #322 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #322 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #322 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #322 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2) and (_coconut_match_temp_1[1] == Ellipsis):  #322 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_1[0]  #322 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_2  #322 (line in Coconut source)
                        if not _coconut_match_kwargs:  #322 (line in Coconut source)
                            _coconut_match_check_0 = True  #322 (line in Coconut source)
            if _coconut_match_check_0:  #322 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #322 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #322 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #322 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _samples_of:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #322 (line in Coconut source)

                return _coconut_tail_call_of(_all_of)(tuple, inside(tp))  #322 (line in Coconut source)

        if not _coconut_match_check_0:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #323 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #323 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #323 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #323 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_3  #323 (line in Coconut source)
                    if not _coconut_match_kwargs:  #323 (line in Coconut source)
                        _coconut_match_check_0 = True  #323 (line in Coconut source)
            if _coconut_match_check_0:  #323 (line in Coconut source)
                args = _coconut_match_set_name_args  #323 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #323 (line in Coconut source)

                return _coconut_tail_call_of(_products)(  #323 (line in Coconut source)
                    lambda *xs: xs, [inside(arg) for arg in args])  #324 (line in Coconut source)

        if not _coconut_match_check_0:  #326 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #326 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #326 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #326 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #326 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #326 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 1):  #326 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_4[0]  #326 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_5  #326 (line in Coconut source)
                    if not _coconut_match_kwargs:  #326 (line in Coconut source)
                        _coconut_match_check_0 = True  #326 (line in Coconut source)
            if _coconut_match_check_0:  #326 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #326 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #326 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #326 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #330 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #326 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _samples_of:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #326 (line in Coconut source)

                    return _coconut_tail_call_of(_all_of)(list, inside(tp))  #331 (line in Coconut source)
                else:  #330 (line in Coconut source)
                    _coconut_match_check_0 = False  #326 (line in Coconut source)

        if not _coconut_match_check_0:  #332 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #332 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #332 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #332 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #332 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #332 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_temp_6  #332 (line in Coconut source)
                if not _coconut_match_kwargs:  #332 (line in Coconut source)
                    _coconut_match_check_0 = True  #332 (line in Coconut source)
            if _coconut_match_check_0:  #332 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #332 (line in Coconut source)
                args = _coconut_match_set_name_args  #332 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #332 (line in Coconut source)
                if constructors_of(origin):  #332 (line in Coconut source)

                    return _coconut_tail_call_of(_sums)([  #332 (line in Coconut source)
                        _products(  #333 (line in Coconut source)
                            con, [inside(field) for field in field_types(con, args, origin).values()])  #334 (line in Coconut source)
                        for con in constructors_of(origin)])  #336 (line in Coconut source)
                else:  #332 (line in Coconut source)
                    _coconut_match_check_0 = False  #332 (line in Coconut source)

        if not _coconut_match_check_0:  #338 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #338 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #338 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #338 (line in Coconut source)
                if not _coconut_match_kwargs:  #338 (line in Coconut source)
                    _coconut_match_check_0 = True  #338 (line in Coconut source)
            if _coconut_match_check_0:  #338 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #338 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToSample", tp)  #338 (line in Coconut source)



        if _coconut_match_check_0 is False:  #304 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _samples_of:', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)




@_coconut_tco  #341 (line in Coconut source)
def _all_of(make: T.Any, found: Samples[T.Any]) -> Samples[T.Any]:  #341 (line in Coconut source)
    return _coconut_tail_call_of(singleSample)(  #341 (line in Coconut source)
        make((x for _, x in found)))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #341 (line in Coconut source)


def _products(make: T.Any, fields: _coconut.typing.Sequence[Samples[T.Any]]) -> Samples[T.Any]:  #346 (line in Coconut source)
    return [(about, make(*xs)) for about, xs in _paired(fields)]  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_products)  #346 (line in Coconut source)


if TYPE_CHECKING:  #351 (line in Coconut source)
    def _paired(fields: _coconut.typing.Sequence[Samples[T.Any]]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Tuple[T.Any, ...]])]:  #351 (line in Coconut source)
        """Every way to choose one from each, starting with the first of all of them."""  #351 (line in Coconut source)

        if _coconut.isinstance(fields, _coconut.abc.Sequence) and not _coconut.isinstance(fields, (_coconut.str, _coconut.bytes)) and _coconut.len(fields) == 0:  #354 (line in Coconut source)
            return [("", ()),]  #354 (line in Coconut source)
        if _coconut.isinstance(fields, _coconut.abc.Sequence) and not _coconut.isinstance(fields, (_coconut.str, _coconut.bytes)) and _coconut.len(fields) == 1:  #355 (line in Coconut source)
            found = fields[0]  # pyright: ignore[reportGeneralTypeIssues]  #355 (line in Coconut source)
            return [(about, (x,)) for about, x in found]  #355 (line in Coconut source)
        half = len(fields) // 2  #357 (line in Coconut source)
        firsts, seconds = _paired(fields[:half]), _paired(fields[half:])  #358 (line in Coconut source)
        both = (  #359 (line in Coconut source)
            (firsts[i], seconds[n - i])  #360 (line in Coconut source)
            for n in range(len(firsts) + len(seconds))  #361 (line in Coconut source)
            for i in range(n + 1)  #362 (line in Coconut source)
            if i < len(firsts) and n - i < len(seconds))  #363 (line in Coconut source)
        return [  #365 (line in Coconut source)
            (", ".join(filter(None, (first, second))), (*xs, *ys))  #366 (line in Coconut source)
            for (first, xs), (second, ys) in _islice(both, _ENOUGH)]  #367 (line in Coconut source)


else:  #351 (line in Coconut source)
    @_coconut_match_params('0 fields', {"fields": '_coconut.typing.Sequence[Samples[T.Any]]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Tuple[T.Any, ...]])]'})  #351 (line in Coconut source)
    def _paired(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #351 (line in Coconut source)
        """Every way to choose one from each, starting with the first of all of them."""  #351 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #351 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #351 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #351 (line in Coconut source)
        if not _coconut_match_check_1:  #354 (line in Coconut source)
            if _coconut_match_args_len == 1:  #354 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #354 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 0):  #354 (line in Coconut source)
                    if not _coconut_match_kwargs:  #354 (line in Coconut source)
                        _coconut_match_check_1 = True  #354 (line in Coconut source)
            if _coconut_match_check_1:  #354 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #354 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _paired:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #354 (line in Coconut source)

                return [("", ()),]  #354 (line in Coconut source)

        if not _coconut_match_check_1:  #355 (line in Coconut source)
            if _coconut_match_args_len == 1:  #355 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #355 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 1):  #355 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_8[0]  #355 (line in Coconut source)
                    if not _coconut_match_kwargs:  #355 (line in Coconut source)
                        _coconut_match_check_1 = True  #355 (line in Coconut source)
            if _coconut_match_check_1:  #355 (line in Coconut source)
                found = _coconut_match_set_name_found  #355 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #355 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _paired:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #355 (line in Coconut source)

                return [(about, (x,)) for about, x in found]  #355 (line in Coconut source)

        if not _coconut_match_check_1:  #356 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #356 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_9  #356 (line in Coconut source)
                if not _coconut_match_kwargs:  #356 (line in Coconut source)
                    _coconut_match_check_1 = True  #356 (line in Coconut source)
            if _coconut_match_check_1:  #356 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #356 (line in Coconut source)

                half = len(fields) // 2  #357 (line in Coconut source)
                firsts, seconds = _paired(fields[:half]), _paired(fields[half:])  #358 (line in Coconut source)
                both = (  #359 (line in Coconut source)
                    (firsts[i], seconds[n - i])  #360 (line in Coconut source)
                    for n in range(len(firsts) + len(seconds))  #361 (line in Coconut source)
                    for i in range(n + 1)  #362 (line in Coconut source)
                    if i < len(firsts) and n - i < len(seconds))  #363 (line in Coconut source)
                return [(", ".join(filter(None, (first, second))), (*xs, *ys))  #366 (line in Coconut source)
                    for (first, xs), (second, ys) in _islice(both, _ENOUGH)]  #367 (line in Coconut source)



        if _coconut_match_check_1 is False:  #351 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _paired:', _coconut_match_args, _coconut_match_kwargs)  #351 (line in Coconut source)




if TYPE_CHECKING:  #371 (line in Coconut source)
    def _sums(found: _coconut.typing.Sequence[Samples[T.Any]]) -> Samples[T.Any]:  #371 (line in Coconut source)
        """Some from each, in turn."""  #371 (line in Coconut source)

        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 0:  #374 (line in Coconut source)
            return []  #374 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 1:  #375 (line in Coconut source)
            one = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #375 (line in Coconut source)
            return one  #375 (line in Coconut source)
        several = found  #376 (line in Coconut source)
        half = len(several) // 2  #377 (line in Coconut source)
        sides = [_sums(several[:half]), _sums(several[half:])]  #378 (line in Coconut source)
        return [side[i] for i in range(max(map(len, sides))) for side in sides if i < len(side)]  #379 (line in Coconut source)


else:  #371 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": '_coconut.typing.Sequence[Samples[T.Any]]', "return": 'Samples[T.Any]'})  #371 (line in Coconut source)
    def _sums(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #371 (line in Coconut source)
        """Some from each, in turn."""  #371 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #371 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #371 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #371 (line in Coconut source)
        if not _coconut_match_check_2:  #374 (line in Coconut source)
            if _coconut_match_args_len == 1:  #374 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #374 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 0):  #374 (line in Coconut source)
                    if not _coconut_match_kwargs:  #374 (line in Coconut source)
                        _coconut_match_check_2 = True  #374 (line in Coconut source)
            if _coconut_match_check_2:  #374 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #374 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _sums:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #374 (line in Coconut source)

                return []  #374 (line in Coconut source)

        if not _coconut_match_check_2:  #375 (line in Coconut source)
            if _coconut_match_args_len == 1:  #375 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #375 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 1):  #375 (line in Coconut source)
                    _coconut_match_set_name_one = _coconut_match_temp_11[0]  #375 (line in Coconut source)
                    if not _coconut_match_kwargs:  #375 (line in Coconut source)
                        _coconut_match_check_2 = True  #375 (line in Coconut source)
            if _coconut_match_check_2:  #375 (line in Coconut source)
                one = _coconut_match_set_name_one  #375 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #375 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _sums:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #375 (line in Coconut source)

                return one  #375 (line in Coconut source)

        if not _coconut_match_check_2:  #376 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("several" in _coconut_match_kwargs)):  #376 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("several")  #376 (line in Coconut source)
                _coconut_match_set_name_several = _coconut_match_temp_12  #376 (line in Coconut source)
                if not _coconut_match_kwargs:  #376 (line in Coconut source)
                    _coconut_match_check_2 = True  #376 (line in Coconut source)
            if _coconut_match_check_2:  #376 (line in Coconut source)
                several = _coconut_match_set_name_several  #376 (line in Coconut source)

                half = len(several) // 2  #377 (line in Coconut source)
                sides = [_sums(several[:half]), _sums(several[half:])]  #378 (line in Coconut source)
                return [side[i] for i in range(max(map(len, sides))) for side in sides if i < len(side)]  #379 (line in Coconut source)



        if _coconut_match_check_2 is False:  #371 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sums:', _coconut_match_args, _coconut_match_kwargs)  #371 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #382 (line in Coconut source)

@_coconut_tco  #382 (line in Coconut source)
def toSample(tp: TypeForm[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #382 (line in Coconut source)
    """
    toSample :: ToSample a => Proxy a -> Maybe a
    -- the first one
    """  #386 (line in Coconut source)
    _coconut_where_found_0 = toSamples(tp)  #388 (line in Coconut source)


#: noSamples :: [(Text, a)]
    if _coconut_where_found_0:  #387 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_found_0[0][1])  #387 (line in Coconut source)
    return nothing  #387 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSample)  #382 (line in Coconut source)


noSamples: Samples[T.Any] = []  #392 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #392 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #395 (line in Coconut source)

def singleSample(x: _coconut_typevar_A_3) -> Samples[_coconut_typevar_A_3]:  #395 (line in Coconut source)
    """
    singleSample :: a -> [(Text, a)]
    """  #398 (line in Coconut source)
    return [("", x),]  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleSample)  #395 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #402 (line in Coconut source)

def samples(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> Samples[_coconut_typevar_A_4]:  #402 (line in Coconut source)
    """
    samples :: [a] -> [(Text, a)]
    """  #405 (line in Coconut source)
    return [("", x) for x in xs]  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples)  #402 (line in Coconut source)


def sampleByteStrings(ctypes: ContentTypes, tp: T.Any) -> _coconut.typing.Sequence[_Body]:  #409 (line in Coconut source)
    """
    sampleByteStrings :: (ToSample a, AllMimeRender ctypes a) => Proxy ctypes -> Proxy a -> [(Text, MediaType, ByteString)]
    -- each sample in each content type
    """  #413 (line in Coconut source)
    return [  #414 (line in Coconut source)
        (about, media, b"" if (isinstance)(x, NoContent) else ctype.mimeRender(x))  #415 (line in Coconut source)
        for about, x in toSamples(tp)  #416 (line in Coconut source)
        for ctype in ctypes  #417 (line in Coconut source)
        for media in ctype.contentTypes()]  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampleByteStrings)  #409 (line in Coconut source)


def sampleByteString(ctypes: ContentTypes, tp: T.Any) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[MediaType, bytes])]:  #422 (line in Coconut source)
    """
    sampleByteString :: (ToSample a, AllMimeRender ctypes a) => Proxy ctypes -> Proxy a -> [(MediaType, ByteString)]
    -- the first sample in each content type
    """  #426 (line in Coconut source)
    return [  #427 (line in Coconut source)
        (media, b"" if (isinstance)(x, NoContent) else ctype.mimeRender(x))  #428 (line in Coconut source)
        for _, x in toSamples(tp)[:1]  #429 (line in Coconut source)
        for ctype in ctypes  #430 (line in Coconut source)
        for media in ctype.contentTypes()]  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampleByteString)  #422 (line in Coconut source)


def _sample_header(header: _A.HeaderOf[T.Any, T.Any]) -> Header:  #435 (line in Coconut source)
# (it's not worth an error if there isn't one, unlike for a body)
    return (  #437 (line in Coconut source)
        mk(header.headerName.encode()),  #438 (line in Coconut source)
        maybe(  #439 (line in Coconut source)
            b"<no header sample provided>",  #440 (line in Coconut source)
            toHeader,  #441 (line in Coconut source)
            safe_call(toSample, header.headerType).handle(  #442 (line in Coconut source)
                TypeError, const(nothing)  #443 (line in Coconut source)
            ).unwrap()))  #444 (line in Coconut source)


# From an API:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample_header)  #435 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def docs(api: Api[T.Any, T.Any]) -> API:  #452 (line in Coconut source)
    """
    docs :: HasDocs api => Proxy api -> API
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(docsWithOptions)(api, defaultDocOptions)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docs)  #452 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def docsWithOptions(api: Api[T.Any, T.Any], options: DocOptions) -> API:  #459 (line in Coconut source)
    """
    docsWithOptions :: HasDocs api => Proxy api -> DocOptions -> API
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(docsFor)(api, (defEndpoint, defAction), options)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsWithOptions)  #459 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def docsWithIntros(intros: _coconut.typing.Sequence[DocIntro], api: Api[T.Any, T.Any]) -> API:  #466 (line in Coconut source)
    """
    docsWithIntros :: HasDocs api => [DocIntro] -> Proxy api -> API
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of(docsWith)(defaultDocOptions, intros, ExtraInfo(), api)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsWithIntros)  #466 (line in Coconut source)


def docsWith(  #473 (line in Coconut source)
    options: DocOptions,  #474 (line in Coconut source)
    intros: _coconut.typing.Sequence[DocIntro],  #475 (line in Coconut source)
    extra: ExtraInfo,  #476 (line in Coconut source)
    api: Api[T.Any, T.Any]  #477 (line in Coconut source)
    ) -> API:  #478 (line in Coconut source)
    """
    docsWith :: HasDocs api => DocOptions -> [DocIntro] -> ExtraInfo api -> Proxy api -> API
    """  #481 (line in Coconut source)
    found = docsWithOptions(api, options)  #482 (line in Coconut source)
    unknown = [key for key in extra.endpoints if key not in found.apiEndpoints]  #483 (line in Coconut source)
    if unknown:  #484 (line in Coconut source)
        raise ValueError(  #485 (line in Coconut source)
            f"docsWith: there's extra information about {unknown[0]}, which isn't in the API")  #486 (line in Coconut source)
    return API(  #488 (line in Coconut source)
        (*found.apiIntros, *intros), _combined(found.apiEndpoints, extra.endpoints))  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsWith)  #473 (line in Coconut source)


def extraInfo(endpoint: Api[T.Any, T.Any], action: Action) -> ExtraInfo:  #493 (line in Coconut source)
    """
    extraInfo :: (IsIn endpoint api, HasLink endpoint, HasDocs endpoint) => Proxy endpoint -> Action -> ExtraInfo api
    -- more about a route, such as notes, which can be combined with <>
    """  #497 (line in Coconut source)
    return ExtraInfo(frozendict({  #498 (line in Coconut source)
        _endpoint_of(route): action for route in routesOf(endpoint)}))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extraInfo)  #493 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def _endpoint_of(route: _A.Route) -> Endpoint:  #503 (line in Coconut source)
    return _coconut_tail_call_of(Endpoint)(  #503 (line in Coconut source)
        tuple((name for part in route.parts for name in _in_path(part))),  #504 (line in Coconut source)
        _method_of(route.endpoint))  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_endpoint_of)  #503 (line in Coconut source)


if TYPE_CHECKING:  #509 (line in Coconut source)
    def _in_path(part: T.Any) -> _coconut.typing.Sequence[str]:  #509 (line in Coconut source)

        if _coconut.isinstance(part, str):  #511 (line in Coconut source)
            name = part  #511 (line in Coconut source)
            return [name,]  #511 (line in Coconut source)
        _coconut_case_item_8 = part  #512 (line in Coconut source)
        if _coconut.bool():  #512 (line in Coconut source)
            _coconut_case_part_0 = _coconut_sentinel  #512 (line in Coconut source)
            return [":" + _coconut_case_part_0.captureName,]  #512 (line in Coconut source)
        _coconut_case_part_1 = _coconut_sentinel  #513 (line in Coconut source)
        if (defines)(_coconut_case_part_1, "__docsFor__"):  #513 (line in Coconut source)
            return method(_coconut_case_part_1, "__docsFor__")(  #513 (line in Coconut source)
                defEndpoint, defAction, defaultDocOptions  #514 (line in Coconut source)
                )[0].path  #515 (line in Coconut source)
        return []  #516 (line in Coconut source)


else:  #509 (line in Coconut source)
    @_coconut_match_params('0 part', {"part": 'T.Any', "return": '_coconut.typing.Sequence[str]'})  #509 (line in Coconut source)
    def _in_path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #509 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #509 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #509 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #509 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #509 (line in Coconut source)
        if not _coconut_match_check_3:  #511 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #511 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #511 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #511 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, str):  #511 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_13  #511 (line in Coconut source)
                    if not _coconut_match_kwargs:  #511 (line in Coconut source)
                        _coconut_match_check_3 = True  #511 (line in Coconut source)
            if _coconut_match_check_3:  #511 (line in Coconut source)
                name = _coconut_match_set_name_name  #511 (line in Coconut source)

                return [name,]  #511 (line in Coconut source)

        if not _coconut_match_check_3:  #512 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #512 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)):  #512 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #512 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, (_A.CaptureOf, _A.CaptureAll)):  #512 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_14  #512 (line in Coconut source)
                    if not _coconut_match_kwargs:  #512 (line in Coconut source)
                        _coconut_match_check_3 = True  #512 (line in Coconut source)
            if _coconut_match_check_3:  #512 (line in Coconut source)
                part = _coconut_match_set_name_part  #512 (line in Coconut source)

                return [":" + part.captureName,]  #512 (line in Coconut source)

        if not _coconut_match_check_3:  #513 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #513 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)):  #513 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #513 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_15  #513 (line in Coconut source)
                if not _coconut_match_kwargs:  #513 (line in Coconut source)
                    _coconut_match_check_3 = True  #513 (line in Coconut source)
            if _coconut_match_check_3:  #513 (line in Coconut source)
                part = _coconut_match_set_name_part  #513 (line in Coconut source)
                if (defines)(part, "__docsFor__"):  #513 (line in Coconut source)

                    return method(part, "__docsFor__")(  #513 (line in Coconut source)
                        defEndpoint, defAction, defaultDocOptions  #514 (line in Coconut source)
                        )[0].path  #515 (line in Coconut source)
                else:  #513 (line in Coconut source)
                    _coconut_match_check_3 = False  #513 (line in Coconut source)

        if not _coconut_match_check_3:  #516 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #516 (line in Coconut source)
            if _coconut_match_args_len == 1:  #516 (line in Coconut source)
                if not _coconut_match_kwargs:  #516 (line in Coconut source)
                    _coconut_match_check_3 = True  #516 (line in Coconut source)
            if _coconut_match_check_3:  #516 (line in Coconut source)

                return []  #516 (line in Coconut source)



        if _coconut_match_check_3 is False:  #509 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_path:', _coconut_match_args, _coconut_match_kwargs)  #509 (line in Coconut source)




@_coconut_tco  #519 (line in Coconut source)
def _method_of(end: Api[T.Any, T.Any]) -> bytes:  #519 (line in Coconut source)
    if (isinstance)(end, (_A.Verb, _A.NoContentVerb, _A.UVerb, _A.StreamOf)):  #522 (line in Coconut source)
        return _coconut_tail_call_of(renderStdMethod)(end.method)  #521 (line in Coconut source)
    return b"GET"  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_method_of)  #519 (line in Coconut source)


def docsFor(api: Api[T.Any, T.Any], start: (_coconut.typing.Tuple[Endpoint, Action]), options: DocOptions) -> API:  #527 (line in Coconut source)
    """
    docsFor :: HasDocs api => Proxy api -> (Endpoint, Action) -> DocOptions -> API
    -- for an API that comes after something else
    """  #531 (line in Coconut source)
    return reduce(  #532 (line in Coconut source)
        mappend, (_docs_of(route, start, options) for route in routesOf(api)), emptyAPI)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsFor)  #527 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def _docs_of(route: _A.Route, start: (_coconut.typing.Tuple[Endpoint, Action]), options: DocOptions) -> API:  #537 (line in Coconut source)
    _coconut_where_endpoint_0, _coconut_where_action_0 = reduce(  #539 (line in Coconut source)
        lambda so_far, part: _after_part(part, *so_far, options), route.parts, start)  #540 (line in Coconut source)


    return _coconut_tail_call_of(single)(_coconut_where_endpoint_0._replace(method=_method_of(route.endpoint)), _finished(route.endpoint, _coconut_where_action_0, options))  #538 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_docs_of)  #537 (line in Coconut source)


if TYPE_CHECKING:  #544 (line in Coconut source)
    @_coconut_tco  #544 (line in Coconut source)
    def _after_part(part: T.Any, endpoint: Endpoint, action: Action, options: DocOptions) -> (_coconut.typing.Tuple[Endpoint, Action]):  #544 (line in Coconut source)

        _coconut_case_part_2 = part  #546 (line in Coconut source)
        if (defines)(_coconut_case_part_2, "__docsFor__"):  #546 (line in Coconut source)
            return method(_coconut_case_part_2, "__docsFor__")(  #546 (line in Coconut source)
                endpoint, action, options)  #547 (line in Coconut source)
        if _coconut.isinstance(part, str):  #550 (line in Coconut source)
            name = _coconut_sentinel  #549 (line in Coconut source)
            return (_adding_name(endpoint, name), action)  #554 (line in Coconut source)
        _coconut_case_item_9 = part  #555 (line in Coconut source)
        if _coconut.bool():  #556 (line in Coconut source)
            _coconut_case_part_3 = _coconut_sentinel  #555 (line in Coconut source)
            return (_adding_name(endpoint, ":" + _coconut_case_part_3.captureName),  #556 (line in Coconut source)
                _adding(action, captures=[  #557 (line in Coconut source)
                    _described(  #558 (line in Coconut source)
                        _coconut_case_part_3, options, DocCapture(_coconut_case_part_3.captureName, _type_name(_coconut_case_part_3.captureType))),]))  #559 (line in Coconut source)
        _coconut_case_part_4 = _coconut_sentinel  #563 (line in Coconut source)
        return (  #563 (line in Coconut source)
            endpoint, _about_part(_coconut_case_part_4, action, options))  #564 (line in Coconut source)


else:  #544 (line in Coconut source)
    @_coconut_tco  #544 (line in Coconut source)
    @_coconut_match_params('0 part, endpoint, action, options', {"part": 'T.Any', "endpoint": 'Endpoint', "action": 'Action', "options": 'DocOptions', "return": '(_coconut.typing.Tuple[Endpoint, Action])'})  #545 (line in Coconut source)
    def _after_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #544 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #544 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #544 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #544 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #544 (line in Coconut source)
        if not _coconut_match_check_4:  #546 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #546 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("endpoint" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("options" in _coconut_match_kwargs)):  #546 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #546 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("endpoint")  #546 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("action")  #546 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("options")  #546 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_16  #546 (line in Coconut source)
                _coconut_match_set_name_endpoint = _coconut_match_temp_17  #546 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_18  #546 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_19  #546 (line in Coconut source)
                if not _coconut_match_kwargs:  #546 (line in Coconut source)
                    _coconut_match_check_4 = True  #546 (line in Coconut source)
            if _coconut_match_check_4:  #546 (line in Coconut source)
                part = _coconut_match_set_name_part  #546 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #546 (line in Coconut source)
                action = _coconut_match_set_name_action  #546 (line in Coconut source)
                options = _coconut_match_set_name_options  #546 (line in Coconut source)
                if (defines)(part, "__docsFor__"):  #546 (line in Coconut source)

                    return _coconut_tail_call_of(method(part, "__docsFor__"))(endpoint, action, options)  #546 (line in Coconut source)
                else:  #546 (line in Coconut source)
                    _coconut_match_check_4 = False  #546 (line in Coconut source)

        if not _coconut_match_check_4:  #549 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #549 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("name" not in _coconut_match_kwargs) and ("endpoint" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #549 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #549 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #549 (line in Coconut source)
                    _coconut_match_set_name_endpoint = _coconut_match_args[1]  #549 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[2]  #549 (line in Coconut source)
                    if not _coconut_match_kwargs:  #549 (line in Coconut source)
                        _coconut_match_check_4 = True  #549 (line in Coconut source)
            if _coconut_match_check_4:  #549 (line in Coconut source)
                name = _coconut_match_set_name_name  #549 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #549 (line in Coconut source)
                action = _coconut_match_set_name_action  #549 (line in Coconut source)

                return (_adding_name(endpoint, name), action)  #554 (line in Coconut source)

        if not _coconut_match_check_4:  #555 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #555 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("endpoint" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("options" in _coconut_match_kwargs)):  #555 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #555 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("endpoint")  #555 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("action")  #555 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("options")  #555 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, (_A.CaptureOf, _A.CaptureAll)):  #555 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_20  #555 (line in Coconut source)
                    _coconut_match_set_name_endpoint = _coconut_match_temp_21  #555 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_22  #555 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_23  #555 (line in Coconut source)
                    if not _coconut_match_kwargs:  #555 (line in Coconut source)
                        _coconut_match_check_4 = True  #555 (line in Coconut source)
            if _coconut_match_check_4:  #555 (line in Coconut source)
                part = _coconut_match_set_name_part  #555 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #555 (line in Coconut source)
                action = _coconut_match_set_name_action  #555 (line in Coconut source)
                options = _coconut_match_set_name_options  #555 (line in Coconut source)

                return (_adding_name(endpoint, ":" + part.captureName),  #556 (line in Coconut source)
                    _adding(action, captures=[  #557 (line in Coconut source)
                        _described(  #558 (line in Coconut source)
                            part, options, DocCapture(part.captureName, _type_name(part.captureType))),]))  #559 (line in Coconut source)

        if not _coconut_match_check_4:  #563 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #563 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("endpoint" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("options" in _coconut_match_kwargs)):  #563 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #563 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("endpoint")  #563 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("action")  #563 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("options")  #563 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_24  #563 (line in Coconut source)
                _coconut_match_set_name_endpoint = _coconut_match_temp_25  #563 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_26  #563 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_27  #563 (line in Coconut source)
                if not _coconut_match_kwargs:  #563 (line in Coconut source)
                    _coconut_match_check_4 = True  #563 (line in Coconut source)
            if _coconut_match_check_4:  #563 (line in Coconut source)
                part = _coconut_match_set_name_part  #563 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #563 (line in Coconut source)
                action = _coconut_match_set_name_action  #563 (line in Coconut source)
                options = _coconut_match_set_name_options  #563 (line in Coconut source)

                return (endpoint, _about_part(part, action, options))  #564 (line in Coconut source)



        if _coconut_match_check_4 is False:  #544 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_part:', _coconut_match_args, _coconut_match_kwargs)  #544 (line in Coconut source)




@_coconut_tco  #568 (line in Coconut source)
def _adding_name(endpoint: Endpoint, name: str) -> Endpoint:  #568 (line in Coconut source)
    return _coconut_tail_call_of(endpoint._replace)(  #568 (line in Coconut source)
        path=(*endpoint.path, name))  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_adding_name)  #568 (line in Coconut source)


def _type_name(tp: T.Any) -> str:  #573 (line in Coconut source)
    return (str(tp) if (__coconut_none_coalesce_0__ := getattr(tp, "__name__", None)) is None else __coconut_none_coalesce_0__)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #573 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def _described(part: T.Any, options: DocOptions, default: T.Any) -> T.Any:  #576 (line in Coconut source)
    """What the options say that a part is for, whatever its modifiers are."""  #577 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #578 (line in Coconut source)
        default,  #579 (line in Coconut source)
        ident,  #580 (line in Coconut source)
        lookup(  #581 (line in Coconut source)
            _plain(part), [(_plain(known), what) for known, what in options.described]))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #576 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def _plain(part: T.Any) -> T.Any:  #587 (line in Coconut source)
    if (isinstance)(part, (_A.CaptureOf, _A.QueryParamOf)):  #588 (line in Coconut source)
        return _coconut_tail_call_of(part._replace)(mods=())  #588 (line in Coconut source)
    return part  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #587 (line in Coconut source)


if TYPE_CHECKING:  #591 (line in Coconut source)
    @_coconut_tco  #591 (line in Coconut source)
    def _about_part(part: T.Any, action: Action, options: DocOptions) -> Action:  #591 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_A.HeaderOf, _coconut.typing.cast(_A.HeaderOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #593 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_0):  #593 (line in Coconut source)
            _coconut_case_part_5 = part  #593 (line in Coconut source)
            return _adding(  #593 (line in Coconut source)
                action, headers=[_sample_header(_coconut_case_part_5),])  #594 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_A.QueryParamOf, _coconut.typing.cast(_A.QueryParamOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #596 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_1):  #596 (line in Coconut source)
            _coconut_case_part_6 = part  #596 (line in Coconut source)
            return _with_param(  #596 (line in Coconut source)
                _coconut_case_part_6,  #597 (line in Coconut source)
                action,  #598 (line in Coconut source)
                options,  #599 (line in Coconut source)
                DocQueryParam(_coconut_case_part_6.paramName, [], _type_name(_coconut_case_part_6.paramType), Normal()))  #600 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_A.QueryParams, _coconut.typing.cast(_A.QueryParams, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #602 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_2):  #602 (line in Coconut source)
            _coconut_case_part_7 = part  #602 (line in Coconut source)
            return _with_param(  #602 (line in Coconut source)
                _coconut_case_part_7,  #603 (line in Coconut source)
                action,  #604 (line in Coconut source)
                options,  #605 (line in Coconut source)
                DocQueryParam(_coconut_case_part_7.paramName, [], _type_name(_coconut_case_part_7.paramType), List()))  #606 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_A.QueryFlag, _coconut.typing.cast(_A.QueryFlag, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #608 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_3):  #608 (line in Coconut source)
            _coconut_case_part_8 = part  #608 (line in Coconut source)
            return _with_param(  #608 (line in Coconut source)
                _coconut_case_part_8, action, options, DocQueryParam(_coconut_case_part_8.paramName, [], "", Flag()))  #609 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_A.Fragment, _coconut.typing.cast(_A.Fragment, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #611 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_4):  #611 (line in Coconut source)
            _coconut_case_part_9 = part  #611 (line in Coconut source)
            return action._replace(fragment=Just(  #611 (line in Coconut source)
                _described(_coconut_case_part_9, options, DocFragment("fragment", _type_name(_coconut_case_part_9.fragmentType)))))  #612 (line in Coconut source)
        _coconut_case_item_10 = part  #614 (line in Coconut source)
        if _coconut.bool():  #614 (line in Coconut source)
            _coconut_case_part_10 = _coconut_sentinel  #614 (line in Coconut source)
            return _adding(  #614 (line in Coconut source)
                action, notes=[DocNote(_coconut_case_part_10.description, []),])  #615 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(_A.ReqBodyOf, _coconut.typing.cast(_A.ReqBodyOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #617 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_5):  #617 (line in Coconut source)
            _coconut_case_part_11 = _coconut_sentinel  #617 (line in Coconut source)
            return action._replace(  #617 (line in Coconut source)
                rqtypes=allMime(_coconut_case_part_11.contentTypes),  #618 (line in Coconut source)
                rqbody=sampleByteStrings(_coconut_case_part_11.contentTypes, _coconut_case_part_11.bodyType)[:options.maxSamples])  #619 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(_A.StreamBody, _coconut.typing.cast(_A.StreamBody, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #621 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_6):  #621 (line in Coconut source)
            _coconut_case_part_12 = _coconut_sentinel  #621 (line in Coconut source)
            return action._replace(  #621 (line in Coconut source)
                rqtypes=allMime([_coconut_case_part_12.contentType,]))  #622 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_A.BasicAuth, _coconut.typing.cast(_A.BasicAuth, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #624 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_7):  #624 (line in Coconut source)
            _coconut_case_part_13 = _coconut_sentinel  #624 (line in Coconut source)
            return _adding(action, authInfo=[_described(  #624 (line in Coconut source)
                _coconut_case_part_13,  #625 (line in Coconut source)
                options,  #626 (line in Coconut source)
                DocAuthentication(  #627 (line in Coconut source)
                    f"HTTP basic authentication, for {_coconut_case_part_13.realm}.", "A name and a password")),])  #628 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_A.AuthProtect, _coconut.typing.cast(_A.AuthProtect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #631 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_8):  #631 (line in Coconut source)
            _coconut_case_part_14 = _coconut_sentinel  #631 (line in Coconut source)
            return _adding(action, authInfo=[_described(  #631 (line in Coconut source)
                _coconut_case_part_14,  #632 (line in Coconut source)
                options,  #633 (line in Coconut source)
                DocAuthentication(  #634 (line in Coconut source)
                    f"Authentication is by {_coconut_case_part_14.tag}.", "Whatever proves who you are")),])  #635 (line in Coconut source)
        return action  #638 (line in Coconut source)


else:  #591 (line in Coconut source)
    @_coconut_tco  #591 (line in Coconut source)
    @_coconut_match_params('0 part, action, options', {"part": 'T.Any', "action": 'Action', "options": 'DocOptions', "return": 'Action'})  #592 (line in Coconut source)
    def _about_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #591 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #591 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #591 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #591 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #591 (line in Coconut source)
        if not _coconut_match_check_5:  #593 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #593 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.HeaderOf):  #593 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_args[0]  #593 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #593 (line in Coconut source)
                    if not _coconut_match_kwargs:  #593 (line in Coconut source)
                        _coconut_match_check_5 = True  #593 (line in Coconut source)
            if _coconut_match_check_5:  #593 (line in Coconut source)
                part = _coconut_match_set_name_part  #593 (line in Coconut source)
                action = _coconut_match_set_name_action  #593 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(  #593 (line in Coconut source)
                    action, headers=[_sample_header(part),])  #594 (line in Coconut source)

        if not _coconut_match_check_5:  #596 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #596 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #596 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #596 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #596 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #596 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, _A.QueryParamOf):  #596 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_28  #596 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_29  #596 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_30  #596 (line in Coconut source)
                    if not _coconut_match_kwargs:  #596 (line in Coconut source)
                        _coconut_match_check_5 = True  #596 (line in Coconut source)
            if _coconut_match_check_5:  #596 (line in Coconut source)
                part = _coconut_match_set_name_part  #596 (line in Coconut source)
                action = _coconut_match_set_name_action  #596 (line in Coconut source)
                options = _coconut_match_set_name_options  #596 (line in Coconut source)

                return _coconut_tail_call_of(_with_param)(  #596 (line in Coconut source)
                    part,  #597 (line in Coconut source)
                    action,  #598 (line in Coconut source)
                    options,  #599 (line in Coconut source)
                    DocQueryParam(part.paramName, [], _type_name(part.paramType), Normal()))  #600 (line in Coconut source)

        if not _coconut_match_check_5:  #602 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #602 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #602 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #602 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #602 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #602 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, _A.QueryParams):  #602 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_31  #602 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_32  #602 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_33  #602 (line in Coconut source)
                    if not _coconut_match_kwargs:  #602 (line in Coconut source)
                        _coconut_match_check_5 = True  #602 (line in Coconut source)
            if _coconut_match_check_5:  #602 (line in Coconut source)
                part = _coconut_match_set_name_part  #602 (line in Coconut source)
                action = _coconut_match_set_name_action  #602 (line in Coconut source)
                options = _coconut_match_set_name_options  #602 (line in Coconut source)

                return _coconut_tail_call_of(_with_param)(  #602 (line in Coconut source)
                    part,  #603 (line in Coconut source)
                    action,  #604 (line in Coconut source)
                    options,  #605 (line in Coconut source)
                    DocQueryParam(part.paramName, [], _type_name(part.paramType), List()))  #606 (line in Coconut source)

        if not _coconut_match_check_5:  #608 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #608 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #608 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #608 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #608 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #608 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, _A.QueryFlag):  #608 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_34  #608 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_35  #608 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_36  #608 (line in Coconut source)
                    if not _coconut_match_kwargs:  #608 (line in Coconut source)
                        _coconut_match_check_5 = True  #608 (line in Coconut source)
            if _coconut_match_check_5:  #608 (line in Coconut source)
                part = _coconut_match_set_name_part  #608 (line in Coconut source)
                action = _coconut_match_set_name_action  #608 (line in Coconut source)
                options = _coconut_match_set_name_options  #608 (line in Coconut source)

                return _coconut_tail_call_of(_with_param)(  #608 (line in Coconut source)
                    part, action, options, DocQueryParam(part.paramName, [], "", Flag()))  #609 (line in Coconut source)

        if not _coconut_match_check_5:  #611 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #611 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #611 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #611 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #611 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #611 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_37, _A.Fragment):  #611 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_37  #611 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_38  #611 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_39  #611 (line in Coconut source)
                    if not _coconut_match_kwargs:  #611 (line in Coconut source)
                        _coconut_match_check_5 = True  #611 (line in Coconut source)
            if _coconut_match_check_5:  #611 (line in Coconut source)
                part = _coconut_match_set_name_part  #611 (line in Coconut source)
                action = _coconut_match_set_name_action  #611 (line in Coconut source)
                options = _coconut_match_set_name_options  #611 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(fragment=Just(  #611 (line in Coconut source)
                    _described(part, options, DocFragment("fragment", _type_name(part.fragmentType)))))  #612 (line in Coconut source)

        if not _coconut_match_check_5:  #614 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #614 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #614 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (_A.Summary, _A.Description)):  #614 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_args[0]  #614 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #614 (line in Coconut source)
                    if not _coconut_match_kwargs:  #614 (line in Coconut source)
                        _coconut_match_check_5 = True  #614 (line in Coconut source)
            if _coconut_match_check_5:  #614 (line in Coconut source)
                part = _coconut_match_set_name_part  #614 (line in Coconut source)
                action = _coconut_match_set_name_action  #614 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(  #614 (line in Coconut source)
                    action, notes=[DocNote(part.description, []),])  #615 (line in Coconut source)

        if not _coconut_match_check_5:  #617 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #617 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #617 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #617 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #617 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #617 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_40, _A.ReqBodyOf):  #617 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_40  #617 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_41  #617 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_42  #617 (line in Coconut source)
                    if not _coconut_match_kwargs:  #617 (line in Coconut source)
                        _coconut_match_check_5 = True  #617 (line in Coconut source)
            if _coconut_match_check_5:  #617 (line in Coconut source)
                part = _coconut_match_set_name_part  #617 (line in Coconut source)
                action = _coconut_match_set_name_action  #617 (line in Coconut source)
                options = _coconut_match_set_name_options  #617 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(  #617 (line in Coconut source)
                    rqtypes=allMime(part.contentTypes),  #618 (line in Coconut source)
                    rqbody=sampleByteStrings(part.contentTypes, part.bodyType)[:options.maxSamples])  #619 (line in Coconut source)

        if not _coconut_match_check_5:  #621 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #621 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #621 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.StreamBody):  #621 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_args[0]  #621 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #621 (line in Coconut source)
                    if not _coconut_match_kwargs:  #621 (line in Coconut source)
                        _coconut_match_check_5 = True  #621 (line in Coconut source)
            if _coconut_match_check_5:  #621 (line in Coconut source)
                part = _coconut_match_set_name_part  #621 (line in Coconut source)
                action = _coconut_match_set_name_action  #621 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(  #621 (line in Coconut source)
                    rqtypes=allMime([part.contentType,]))  #622 (line in Coconut source)

        if not _coconut_match_check_5:  #624 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #624 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #624 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #624 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #624 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #624 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_43, _A.BasicAuth):  #624 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_43  #624 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_44  #624 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_45  #624 (line in Coconut source)
                    if not _coconut_match_kwargs:  #624 (line in Coconut source)
                        _coconut_match_check_5 = True  #624 (line in Coconut source)
            if _coconut_match_check_5:  #624 (line in Coconut source)
                part = _coconut_match_set_name_part  #624 (line in Coconut source)
                action = _coconut_match_set_name_action  #624 (line in Coconut source)
                options = _coconut_match_set_name_options  #624 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(action, authInfo=[_described(  #624 (line in Coconut source)
                    part,  #625 (line in Coconut source)
                    options,  #626 (line in Coconut source)
                    DocAuthentication(  #627 (line in Coconut source)
                        f"HTTP basic authentication, for {part.realm}.", "A name and a password")),])  #628 (line in Coconut source)

        if not _coconut_match_check_5:  #631 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #631 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #631 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #631 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #631 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #631 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, _A.AuthProtect):  #631 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_46  #631 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_47  #631 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_48  #631 (line in Coconut source)
                    if not _coconut_match_kwargs:  #631 (line in Coconut source)
                        _coconut_match_check_5 = True  #631 (line in Coconut source)
            if _coconut_match_check_5:  #631 (line in Coconut source)
                part = _coconut_match_set_name_part  #631 (line in Coconut source)
                action = _coconut_match_set_name_action  #631 (line in Coconut source)
                options = _coconut_match_set_name_options  #631 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(action, authInfo=[_described(  #631 (line in Coconut source)
                    part,  #632 (line in Coconut source)
                    options,  #633 (line in Coconut source)
                    DocAuthentication(  #634 (line in Coconut source)
                        f"Authentication is by {part.tag}.", "Whatever proves who you are")),])  #635 (line in Coconut source)

        if not _coconut_match_check_5:  #638 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #638 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("action" not in _coconut_match_kwargs):  #638 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[1]  #638 (line in Coconut source)
                if not _coconut_match_kwargs:  #638 (line in Coconut source)
                    _coconut_match_check_5 = True  #638 (line in Coconut source)
            if _coconut_match_check_5:  #638 (line in Coconut source)
                action = _coconut_match_set_name_action  #638 (line in Coconut source)

                return action  #638 (line in Coconut source)



        if _coconut_match_check_5 is False:  #591 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _about_part:', _coconut_match_args, _coconut_match_kwargs)  #591 (line in Coconut source)




@_coconut_tco  #641 (line in Coconut source)
def _with_param(  #641 (line in Coconut source)
    part: T.Any,  #642 (line in Coconut source)
    action: Action,  #643 (line in Coconut source)
    options: DocOptions,  #644 (line in Coconut source)
    default: DocQueryParam  #645 (line in Coconut source)
    ) -> Action:  #646 (line in Coconut source)
    return _coconut_tail_call_of(_adding)(action, params=[_described(part, options, default),])  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_param)  #641 (line in Coconut source)


if TYPE_CHECKING:  #650 (line in Coconut source)
    @_coconut_tco  #650 (line in Coconut source)
    def _finished(end: T.Any, action: Action, options: DocOptions) -> Action:  #650 (line in Coconut source)

        _coconut_case_instance_9 = _coconut.instance_of(_A.Verb, _coconut.typing.cast(_A.Verb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #652 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_9):  #652 (line in Coconut source)
            _coconut_case_end_0 = end  #652 (line in Coconut source)
            return _with_result(_coconut_case_end_0.status, _coconut_case_end_0.contentTypes, _coconut_case_end_0.result, action, options)  #653 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(_A.NoContentVerb, _coconut.typing.cast(_A.NoContentVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #654 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_10):  #655 (line in Coconut source)
            _coconut_case_end_1 = end  #655 (line in Coconut source)
            return action._replace(response=Response(204))  #658 (line in Coconut source)
# (Haskell's doesn't have these yet: the first result is the response, and there are notes on any others)
        _coconut_case_instance_11 = _coconut.instance_of(_A.UVerb, _coconut.typing.cast(_A.UVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #660 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_11):  #660 (line in Coconut source)
            _coconut_case_end_2 = end  #660 (line in Coconut source)
            (status, result), *others = _coconut_case_end_2.results.items()  #661 (line in Coconut source)
            return _adding(  #662 (line in Coconut source)
                _with_result(status, _coconut_case_end_2.contentTypes, result, action, options),  #663 (line in Coconut source)
                notes=[  #664 (line in Coconut source)
                    DocNote(f"Status code {code}", _examples(_coconut_case_end_2.contentTypes, tp, options))  #665 (line in Coconut source)
                    for code, tp in others])  #666 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(_A.StreamOf, _coconut.typing.cast(_A.StreamOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #669 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_12):  #669 (line in Coconut source)
            _coconut_case_end_3 = end  #669 (line in Coconut source)
            return action._replace(response=action.response._replace(  #669 (line in Coconut source)
                respStatus=_coconut_case_end_3.status, respTypes=allMime([_coconut_case_end_3.contentType,])))  #670 (line in Coconut source)
        return action  #672 (line in Coconut source)


else:  #650 (line in Coconut source)
    @_coconut_tco  #650 (line in Coconut source)
    @_coconut_match_params('0 end, action, options', {"end": 'T.Any', "action": 'Action', "options": 'DocOptions', "return": 'Action'})  #651 (line in Coconut source)
    def _finished(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #650 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #650 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #650 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #650 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #650 (line in Coconut source)
        if not _coconut_match_check_6:  #652 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #652 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #652 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #652 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #652 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #652 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, _A.Verb):  #652 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_49  #652 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_50  #652 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_51  #652 (line in Coconut source)
                    if not _coconut_match_kwargs:  #652 (line in Coconut source)
                        _coconut_match_check_6 = True  #652 (line in Coconut source)
            if _coconut_match_check_6:  #652 (line in Coconut source)
                end = _coconut_match_set_name_end  #652 (line in Coconut source)
                action = _coconut_match_set_name_action  #652 (line in Coconut source)
                options = _coconut_match_set_name_options  #652 (line in Coconut source)

                return _coconut_tail_call_of(_with_result)(end.status, end.contentTypes, end.result, action, options)  #653 (line in Coconut source)

        if not _coconut_match_check_6:  #654 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #654 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("end" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #654 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.NoContentVerb):  #654 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #654 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #654 (line in Coconut source)
                    if not _coconut_match_kwargs:  #654 (line in Coconut source)
                        _coconut_match_check_6 = True  #654 (line in Coconut source)
            if _coconut_match_check_6:  #654 (line in Coconut source)
                end = _coconut_match_set_name_end  #654 (line in Coconut source)
                action = _coconut_match_set_name_action  #654 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(response=Response(204))  #658 (line in Coconut source)


        if not _coconut_match_check_6:  #660 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #660 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #660 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #660 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #660 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #660 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_52, _A.UVerb):  #660 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_52  #660 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_53  #660 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_54  #660 (line in Coconut source)
                    if not _coconut_match_kwargs:  #660 (line in Coconut source)
                        _coconut_match_check_6 = True  #660 (line in Coconut source)
            if _coconut_match_check_6:  #660 (line in Coconut source)
                end = _coconut_match_set_name_end  #660 (line in Coconut source)
                action = _coconut_match_set_name_action  #660 (line in Coconut source)
                options = _coconut_match_set_name_options  #660 (line in Coconut source)

                (status, result), *others = end.results.items()  #661 (line in Coconut source)
                return _coconut_tail_call_of(_adding)(  #662 (line in Coconut source)
                    _with_result(status, end.contentTypes, result, action, options),  #663 (line in Coconut source)
                    notes=[  #664 (line in Coconut source)
                        DocNote(f"Status code {code}", _examples(end.contentTypes, tp, options))  #665 (line in Coconut source)
                        for code, tp in others])  #666 (line in Coconut source)

        if not _coconut_match_check_6:  #669 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #669 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("end" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #669 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.StreamOf):  #669 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #669 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #669 (line in Coconut source)
                    if not _coconut_match_kwargs:  #669 (line in Coconut source)
                        _coconut_match_check_6 = True  #669 (line in Coconut source)
            if _coconut_match_check_6:  #669 (line in Coconut source)
                end = _coconut_match_set_name_end  #669 (line in Coconut source)
                action = _coconut_match_set_name_action  #669 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(response=action.response._replace(  #669 (line in Coconut source)
                    respStatus=end.status, respTypes=allMime([end.contentType,])))  #670 (line in Coconut source)

        if not _coconut_match_check_6:  #672 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #672 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("action" not in _coconut_match_kwargs):  #672 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[1]  #672 (line in Coconut source)
                if not _coconut_match_kwargs:  #672 (line in Coconut source)
                    _coconut_match_check_6 = True  #672 (line in Coconut source)
            if _coconut_match_check_6:  #672 (line in Coconut source)
                action = _coconut_match_set_name_action  #672 (line in Coconut source)

                return action  #672 (line in Coconut source)



        if _coconut_match_check_6 is False:  #650 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished:', _coconut_match_args, _coconut_match_kwargs)  #650 (line in Coconut source)




@_coconut_tco  #675 (line in Coconut source)
def _with_result(  #675 (line in Coconut source)
    status: int,  #676 (line in Coconut source)
    ctypes: ContentTypes,  #677 (line in Coconut source)
    result: T.Any,  #678 (line in Coconut source)
    action: Action,  #679 (line in Coconut source)
    options: DocOptions  #680 (line in Coconut source)
    ) -> Action:  #681 (line in Coconut source)
    return _coconut_tail_call_of(action._replace)(response=action.response._replace(  #681 (line in Coconut source)
        respStatus=status,  #682 (line in Coconut source)
        respTypes=allMime(ctypes),  #683 (line in Coconut source)
        respBody=sampleByteStrings(ctypes, _body_type(result))[:options.maxSamples],  #684 (line in Coconut source)
        respHeaders=[  #685 (line in Coconut source)
            _sample_header(header) for header in result.headers  #686 (line in Coconut source)
        ] if (isinstance)(result, HeadersOf) else []))  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_result)  #675 (line in Coconut source)


def _body_type(result: T.Any) -> T.Any:  #691 (line in Coconut source)
    return (result.result if (isinstance)(result, HeadersOf) else result)  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_type)  #691 (line in Coconut source)


def _examples(ctypes: ContentTypes, result: T.Any, options: DocOptions) -> _coconut.typing.Sequence[str]:  #696 (line in Coconut source)
    return ["\n".join(  #697 (line in Coconut source)
            _format_bodies(  #698 (line in Coconut source)
                FirstContentType(),  #699 (line in Coconut source)
                sampleByteStrings(ctypes, _body_type(result))[:options.maxSamples])  #700 (line in Coconut source)
        ).rstrip(),]  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_examples)  #696 (line in Coconut source)


class PrettyJSON(JSON):  #706 (line in Coconut source)
    """
    data PrettyJSON
    -- JSON on several lines
    """  #710 (line in Coconut source)

    @staticmethod  #712 (line in Coconut source)
    @_coconut_tco  #713 (line in Coconut source)
    def mimeRender(x: T.Any) -> bytes:  #713 (line in Coconut source)
        return _coconut_tail_call_of(encodePretty)(x)  #713 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #713 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #713 (line in Coconut source)

@_coconut_tco  #716 (line in Coconut source)
def pretty(api: Api[T.Any, T.Any]) -> Api[T.Any, T.Any]:  #716 (line in Coconut source)
    """
    pretty :: Proxy api -> Proxy (Pretty api)
    -- the same API, whose JSON is easier to read: markdown(docs(pretty(api)))
    """  #720 (line in Coconut source)
    return _coconut_tail_call_of(Several)(tuple(  #721 (line in Coconut source)
        (Under(tuple(map(_pretty_part, route.parts)), _pretty_part(route.endpoint))  #722 (line in Coconut source)
        for route in routesOf(api))))  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretty)  #716 (line in Coconut source)


@_coconut_tco  #727 (line in Coconut source)
def _pretty_part(part: T.Any) -> T.Any:  #727 (line in Coconut source)
    if ((isinstance)(part, (_A.ReqBodyOf, _A.Verb, _A.UVerb))):  #729 (line in Coconut source)
        return _coconut_tail_call_of(part._replace)(contentTypes=[PrettyJSON if ctype is JSON else ctype for ctype in part.contentTypes])  #728 (line in Coconut source)
    return part  #730 (line in Coconut source)


# Markdown:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pretty_part)  #727 (line in Coconut source)


@deriving(Ord, Read, Enum, Bounded)  #736 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ShowContentTypes'))  #737 (line in Coconut source)
class _coconut_union_ShowContentTypes(_coconut.union_base):  #737 (line in Coconut source)
    """
    data ShowContentTypes = AllContentTypes | FirstContentType
    -- whether to say every content type that an example is the same in
    """  #741 (line in Coconut source)
    __slots__ = ()  #737 (line in Coconut source)
    if TYPE_CHECKING:  #737 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AllContentTypes], _coconut.typing.Type[FirstContentType]], ...]]'  #737 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ShowContentTypes]]'  #737 (line in Coconut source)
    else:  #737 (line in Coconut source)
        _coconut_union_variants = ('AllContentTypes', 'FirstContentType')  #737 (line in Coconut source)
class AllContentTypes(_coconut_union_ShowContentTypes, _coconut.collections.namedtuple("AllContentTypes", ()), _coconut.union_variant):  #742 (line in Coconut source)
    __slots__ = ()  #742 (line in Coconut source)
    _coconut_is_data = True  #742 (line in Coconut source)
    __match_args__ = ()  #742 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #742 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #742 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #742 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #742 (line in Coconut source)
    def __eq__(self, other):  #742 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #742 (line in Coconut source)
    def __hash__(self):  #742 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #742 (line in Coconut source)
    if not TYPE_CHECKING:  #742 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #742 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #742 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #742 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #742 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #742 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #742 (line in Coconut source)

class FirstContentType(_coconut_union_ShowContentTypes, _coconut.collections.namedtuple("FirstContentType", ()), _coconut.union_variant):  #743 (line in Coconut source)
    __slots__ = ()  #743 (line in Coconut source)
    _coconut_is_data = True  #743 (line in Coconut source)
    __match_args__ = ()  #743 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #743 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #743 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #743 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #743 (line in Coconut source)
    def __eq__(self, other):  #743 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #743 (line in Coconut source)
    def __hash__(self):  #743 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #743 (line in Coconut source)
    if not TYPE_CHECKING:  #743 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #743 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #743 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #743 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #743 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #743 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #743 (line in Coconut source)



if TYPE_CHECKING:  #737 (line in Coconut source)
    ShowContentTypes = AllContentTypes | FirstContentType  #737 (line in Coconut source)
else:  #737 (line in Coconut source)
    _coconut_union_ShowContentTypes.__union_variants__ = (AllContentTypes, FirstContentType)  #737 (line in Coconut source)
    _coconut_union_ShowContentTypes.__union__ = _coconut_union_ShowContentTypes  #737 (line in Coconut source)
    ShowContentTypes = _coconut_union_ShowContentTypes  #737 (line in Coconut source)

class RenderingOptions(_coconut.typing.NamedTuple("RenderingOptions", [("requestExamples", 'ShowContentTypes'), ("responseExamples", 'ShowContentTypes'), ("notesHeading", 'Maybe[str]'), ("renderCurlBasePath", 'Maybe[str]')])):  #746 (line in Coconut source)
    """
    data RenderingOptions = RenderingOptions {_requestExamples :: ShowContentTypes, _responseExamples :: ShowContentTypes, _notesHeading :: Maybe String, _renderCurlBasePath :: Maybe String}
    -- with a renderCurlBasePath, such as Just("http://localhost:8080"), there are
    --  commands to try
    """  #756 (line in Coconut source)


#: defRenderingOptions :: RenderingOptions
    __slots__ = ()  #746 (line in Coconut source)
    _coconut_is_data = True  #746 (line in Coconut source)
    __match_args__ = ('requestExamples', 'responseExamples', 'notesHeading', 'renderCurlBasePath')  #746 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #746 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #746 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #746 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #746 (line in Coconut source)
    def __eq__(self, other):  #746 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #746 (line in Coconut source)
    def __hash__(self):  #746 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #746 (line in Coconut source)
    if not TYPE_CHECKING:  #746 (line in Coconut source)
        requestExamples: ShowContentTypes  #746 (line in Coconut source)
        responseExamples: ShowContentTypes  #746 (line in Coconut source)
        notesHeading: Maybe[str]  #746 (line in Coconut source)
        renderCurlBasePath: Maybe[str]  #746 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #746 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #746 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #746 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #746 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #746 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requestExamples, responseExamples, notesHeading, renderCurlBasePath,) = _coconut.data_field_getters(4)  #746 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #746 (line in Coconut source)
    def __new__(cls,  #746 (line in Coconut source)
        requestExamples: ShowContentTypes=AllContentTypes(),  #747 (line in Coconut source)
        responseExamples: ShowContentTypes=AllContentTypes(),  #748 (line in Coconut source)
        notesHeading: Maybe[str]=nothing,  #749 (line in Coconut source)
        renderCurlBasePath: Maybe[str]=nothing):  #750 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (requestExamples, responseExamples, notesHeading, renderCurlBasePath))  #746 (line in Coconut source)
    if not TYPE_CHECKING:  #746 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #746 (line in Coconut source)
        _field_defaults = {"requestExamples": __new__.__defaults__[0], "responseExamples": __new__.__defaults__[1], "notesHeading": __new__.__defaults__[2], "renderCurlBasePath": __new__.__defaults__[3]}  #746 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requestExamples', 'responseExamples', 'notesHeading', 'renderCurlBasePath'))  #746 (line in Coconut source)

defRenderingOptions: RenderingOptions = RenderingOptions()  #760 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #760 (line in Coconut source)


@_coconut_tco  #763 (line in Coconut source)
def markdown(api: API) -> str:  #763 (line in Coconut source)
    """
    markdown :: API -> String
    """  #766 (line in Coconut source)
    return _coconut_tail_call_of(markdownWith)(defRenderingOptions, api)  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(markdown)  #763 (line in Coconut source)


def markdownWith(options: RenderingOptions, api: API) -> str:  #770 (line in Coconut source)
    """
    markdownWith :: RenderingOptions -> API -> String
    """  #773 (line in Coconut source)
    return "".join((line + "\n" for line in (*(  #774 (line in Coconut source)
            line  #776 (line in Coconut source)
            for intro in api.apiIntros  #777 (line in Coconut source)
            for line in _section("## " + intro.introTitle, _paragraphs(intro.introBody))), *(  #778 (line in Coconut source)
            line  #781 (line in Coconut source)
            for endpoint, action in sorted(api.apiEndpoints.items(), key=_coconut.operator.itemgetter((0)))  #782 (line in Coconut source)
            for line in _endpoint(options, endpoint, action)))))  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(markdownWith)  #770 (line in Coconut source)


def _section(title: str, lines: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #788 (line in Coconut source)
    return [title, "", *lines, ""]  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_section)  #788 (line in Coconut source)


@_coconut_tco  #791 (line in Coconut source)
def _section_of(title: str, lines: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #791 (line in Coconut source)
    """A section, if there's anything in it."""  #792 (line in Coconut source)
    if lines:  #793 (line in Coconut source)
        return _coconut_tail_call_of(_section)(title, lines)  #793 (line in Coconut source)
    return []  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_section_of)  #791 (line in Coconut source)


@_coconut_tco  #796 (line in Coconut source)
def _paragraphs(paragraphs: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #796 (line in Coconut source)
    if paragraphs:  #797 (line in Coconut source)
        return _coconut_tail_call_of("\n\n".join(paragraphs).split)("\n")  #797 (line in Coconut source)
    return []  #797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraphs)  #796 (line in Coconut source)


def _endpoint(options: RenderingOptions, endpoint: Endpoint, action: Action) -> _coconut.typing.Sequence[str]:  #801 (line in Coconut source)
    _coconut_where_verb_0 = endpoint.method.decode()  #817 (line in Coconut source)


    return [f"## {_coconut_where_verb_0} {showPath(endpoint.path)}",  #802 (line in Coconut source)
        "",  #803 (line in Coconut source)
        *_notes(options, action.notes),  #804 (line in Coconut source)
        *_auth(action.authInfo),  #805 (line in Coconut source)
        *_section_of("### Captures:", [f"- *{cap.capSymbol}*: {cap.capDesc}" for cap in action.captures]),  #806 (line in Coconut source)
        *_section_of("### Headers:", [  #807 (line in Coconut source)
            f"- This endpoint is sensitive to the value of the **{name.original.decode()}** HTTP header."  #808 (line in Coconut source)
            for name, _ in action.headers]),  #809 (line in Coconut source)
        *_section_of(f"### {_coconut_where_verb_0} Parameters:", [line for param in action.params for line in _param(_coconut_where_verb_0, param)]),  #811 (line in Coconut source)
        *maybe([], lambda frag: _section("### Fragment:", [f"- *{frag.fragSymbol}*: {frag.fragDesc}",]), action.fragment),  #812 (line in Coconut source)
        *_request(options, action),  #813 (line in Coconut source)
        *_response(options, action.response),  #814 (line in Coconut source)
        *maybe([], lambda base: _curl(base, endpoint, action), options.renderCurlBasePath)]  #815 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_endpoint)  #801 (line in Coconut source)


@_coconut_tco  #820 (line in Coconut source)
def _notes(options: RenderingOptions, notes: _coconut.typing.Sequence[DocNote]) -> _coconut.typing.Sequence[str]:  #820 (line in Coconut source)
    _coconut_where_lines_0 = lambda level: [  #823 (line in Coconut source)
        line  #824 (line in Coconut source)
        for note in notes  #825 (line in Coconut source)
        for line in _section(f"{level} {note.noteTitle}", _paragraphs(note.noteBody))]  #826 (line in Coconut source)


    return _coconut_tail_call_of(maybe)(  #820 (line in Coconut source)
        _coconut_where_lines_0("###"), lambda heading: [f"### {heading}", "", *_coconut_where_lines_0("####")] if notes else [], options.notesHeading)  #821 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_notes)  #820 (line in Coconut source)


def _auth(infos: _coconut.typing.Sequence[DocAuthentication]) -> _coconut.typing.Sequence[str]:  #830 (line in Coconut source)
    return [*_section("### Authentication", [info.authIntro for info in infos]),  #831 (line in Coconut source)
        "Clients must supply the following data",  #832 (line in Coconut source)
        "",  #833 (line in Coconut source)
        *(info.authDataRequired for info in infos),  #834 (line in Coconut source)
        ""  #835 (line in Coconut source)
        ] if infos else []  #836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_auth)  #830 (line in Coconut source)


def _param(verb: str, param: DocQueryParam) -> _coconut.typing.Sequence[str]:  #839 (line in Coconut source)
    return [f"- {param.paramName}", *(  #840 (line in Coconut source)
            [f"     - **Values**: *{', '.join(param.paramValues)}*",]  #842 (line in Coconut source)
            if param.paramValues  #843 (line in Coconut source)
            else []),  #844 (line in Coconut source)
        f"     - **Description**: {param.paramDesc}", *([  #846 (line in Coconut source)
            f"     - This parameter is a **list**. All {verb} parameters with the name {param.paramName}[]"  #848 (line in Coconut source)
            + " will forward their values in a list to the handler.",  #849 (line in Coconut source)
        ] if param.paramKind == List() else []), *([  #850 (line in Coconut source)
            "     - This parameter is a **flag**. This means no value is expected to be associated to this parameter.",  #852 (line in Coconut source)
        ] if param.paramKind == Flag() else []),  #853 (line in Coconut source)
        ""]  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param)  #839 (line in Coconut source)


def _request(options: RenderingOptions, action: Action) -> _coconut.typing.Sequence[str]:  #858 (line in Coconut source)
    return ["### Request:",  #859 (line in Coconut source)
        "",  #860 (line in Coconut source)
        *_format_types(action.rqtypes),  #861 (line in Coconut source)
        *_format_bodies(options.requestExamples, action.rqbody)  #862 (line in Coconut source)
        ] if action.rqtypes or action.rqbody else []  #863 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request)  #858 (line in Coconut source)


def _response(options: RenderingOptions, res: Response) -> _coconut.typing.Sequence[str]:  #866 (line in Coconut source)
    return ["### Response:",  #867 (line in Coconut source)
        "",  #868 (line in Coconut source)
        f"- Status code {res.respStatus}",  #869 (line in Coconut source)
        f"- Headers: {show([(name.original.decode(), given.decode()) for name, given in res.respHeaders])}",  #870 (line in Coconut source)
        "",  #871 (line in Coconut source)
        *_format_types(res.respTypes),  #872 (line in Coconut source)
        *_format_body_of(options, res.respBody)]  #873 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_response)  #866 (line in Coconut source)


if TYPE_CHECKING:  #877 (line in Coconut source)
    @_coconut_tco  #877 (line in Coconut source)
    def _format_body_of(options: RenderingOptions, bodies: _coconut.typing.Sequence[_Body]) -> _coconut.typing.Sequence[str]:  #877 (line in Coconut source)

        if _coconut.isinstance(bodies, _coconut.abc.Sequence) and not _coconut.isinstance(bodies, (_coconut.str, _coconut.bytes)) and _coconut.len(bodies) == 0:  #879 (line in Coconut source)
            return ["- No response body", ""]  #879 (line in Coconut source)
        if _coconut.isinstance(bodies, _coconut.abc.Sequence) and not _coconut.isinstance(bodies, (_coconut.str, _coconut.bytes)) and _coconut.len(bodies) == 1 and _coconut.bool():  #880 (line in Coconut source)
            _coconut_case_item_11 = bodies[0]  # pyright: ignore[reportGeneralTypeIssues]  #880 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #880 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 3  #880 (line in Coconut source)
            _coconut_case_item_12 = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #880 (line in Coconut source)
            assert _coconut_case_item_12 == ""  #880 (line in Coconut source)
            media = _coconut_case_item_11[1]  # pyright: ignore[reportGeneralTypeIssues]  #880 (line in Coconut source)
            body = _coconut_case_item_11[2]  # pyright: ignore[reportGeneralTypeIssues]  #880 (line in Coconut source)
            return ["- Response body as below.", *_contents(media, body)]  #880 (line in Coconut source)
        return _format_bodies(options.responseExamples, bodies)  #881 (line in Coconut source)


else:  #877 (line in Coconut source)
    @_coconut_tco  #877 (line in Coconut source)
    @_coconut_match_params('0 options, bodies', {"options": 'RenderingOptions', "bodies": '_coconut.typing.Sequence[_Body]', "return": '_coconut.typing.Sequence[str]'})  #878 (line in Coconut source)
    def _format_body_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #877 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #877 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #877 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #877 (line in Coconut source)
        if not _coconut_match_check_7:  #879 (line in Coconut source)
            if _coconut_match_args_len == 2:  #879 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1]  #879 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_55) == 0):  #879 (line in Coconut source)
                    if not _coconut_match_kwargs:  #879 (line in Coconut source)
                        _coconut_match_check_7 = True  #879 (line in Coconut source)
            if _coconut_match_check_7:  #879 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #879 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _format_body_of:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #879 (line in Coconut source)

                return ["- No response body", ""]  #879 (line in Coconut source)

        if not _coconut_match_check_7:  #880 (line in Coconut source)
            if _coconut_match_args_len == 2:  #880 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1]  #880 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list) or _coconut.isinstance(_coconut_match_temp_56, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_56) == 1):  #880 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_56[0]  #880 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_57) == 3) and (_coconut_match_temp_57[0] == ""):  #880 (line in Coconut source)
                        _coconut_match_set_name_media = _coconut_match_temp_57[1]  #880 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_57[2]  #880 (line in Coconut source)
                        if not _coconut_match_kwargs:  #880 (line in Coconut source)
                            _coconut_match_check_7 = True  #880 (line in Coconut source)
            if _coconut_match_check_7:  #880 (line in Coconut source)
                media = _coconut_match_set_name_media  #880 (line in Coconut source)
                body = _coconut_match_set_name_body  #880 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_56, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #880 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _format_body_of:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #880 (line in Coconut source)

                return ["- Response body as below.", *_contents(media, body)]  #880 (line in Coconut source)

        if not _coconut_match_check_7:  #881 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bodies" in _coconut_match_kwargs)):  #881 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #881 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bodies")  #881 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_58  #881 (line in Coconut source)
                _coconut_match_set_name_bodies = _coconut_match_temp_59  #881 (line in Coconut source)
                if not _coconut_match_kwargs:  #881 (line in Coconut source)
                    _coconut_match_check_7 = True  #881 (line in Coconut source)
            if _coconut_match_check_7:  #881 (line in Coconut source)
                options = _coconut_match_set_name_options  #881 (line in Coconut source)
                bodies = _coconut_match_set_name_bodies  #881 (line in Coconut source)

                return _coconut_tail_call_of(_format_bodies)(options.responseExamples, bodies)  #881 (line in Coconut source)



        if _coconut_match_check_7 is False:  #877 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_body_of:', _coconut_match_args, _coconut_match_kwargs)  #877 (line in Coconut source)




@_coconut_tco  #884 (line in Coconut source)
def _shown_media(media: MediaType) -> str:  #884 (line in Coconut source)
    return _coconut_tail_call_of(renderHeader(media).decode)()  #884 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_media)  #884 (line in Coconut source)


@_coconut_tco  #887 (line in Coconut source)
def _format_types(types: _coconut.typing.Sequence[MediaType]) -> _coconut.typing.Sequence[str]:  #887 (line in Coconut source)
    if types:  #893 (line in Coconut source)
        return _coconut_tail_call_of(_section)(  #889 (line in Coconut source)
                "- Supported content types are:",  #890 (line in Coconut source)
                [f"    - `{_shown_media(media)}`" for media in types])  #891 (line in Coconut source)
    return []  #893 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_types)  #887 (line in Coconut source)


def _format_bodies(shown: ShowContentTypes, bodies: _coconut.typing.Sequence[_Body]) -> _coconut.typing.Sequence[str]:  #898 (line in Coconut source)
    """Each example once, with all of the types that it's the same in."""  #899 (line in Coconut source)
    return [  #900 (line in Coconut source)
        line  #901 (line in Coconut source)
        for (about, body), medias in collectby(  #902 (line in Coconut source)
            lambda body: (body[0], body[2]), bodies, value_func=_coconut.operator.itemgetter((1))  #903 (line in Coconut source)
        ).items()  #904 (line in Coconut source)
        for line in (  #905 (line in Coconut source)
            "- {} ({}):".format(  #906 (line in Coconut source)
                about or "Example",  #907 (line in Coconut source)
                ", ".join((f"`{_shown_media(media)}`" for media in (  #908 (line in Coconut source)
                    medias if shown == AllContentTypes() else medias[:1])))),  #909 (line in Coconut source)
            *_contents(medias[0], body))]  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_bodies)  #898 (line in Coconut source)


_LANGUAGES = frozendict({  #917 (line in Coconut source)
    "text/html": "html",  #918 (line in Coconut source)
    "application/xml": "xml",  #919 (line in Coconut source)
    "text/xml": "xml",  #920 (line in Coconut source)
    "application/json": "json",  #921 (line in Coconut source)
    "application/javascript": "javascript",  #922 (line in Coconut source)
    "text/css": "css"})  #923 (line in Coconut source)


def _contents(media: MediaType, body: bytes) -> _coconut.typing.Sequence[str]:  #927 (line in Coconut source)
    return ["",  #928 (line in Coconut source)
        "```" + _LANGUAGES.get(_shown_media(media).split(";")[0], ""),  #929 (line in Coconut source)
        body.decode("utf-8", "replace"),  #930 (line in Coconut source)
        "```",  #931 (line in Coconut source)
        ""]  #932 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #927 (line in Coconut source)


@_coconut_tco  #936 (line in Coconut source)
def _curl(base: str, endpoint: Endpoint, action: Action) -> _coconut.typing.Sequence[str]:  #936 (line in Coconut source)
    return _coconut_tail_call_of(_section)("### Sample Request:", [  #936 (line in Coconut source)
        "```bash",  #937 (line in Coconut source)
        " \\\n".join([  #938 (line in Coconut source)
            f"curl -X{endpoint.method.decode()}", *(  #939 (line in Coconut source)
                f"  -H {_quoted(f'Content-Type: {_shown_media(media)}')}"  #941 (line in Coconut source)
                for _, media, _ in action.rqbody[:1]), *(  #942 (line in Coconut source)
                f"  -H {_quoted(f'{name.original.decode()}: {given.decode()}')}"  #945 (line in Coconut source)
                for name, given in action.headers),  #946 (line in Coconut source)
            *(f"  -d {_quoted(body.decode())}" for _, _, body in action.rqbody[:1]),  #948 (line in Coconut source)
            f"  {base}{showPath(endpoint.path)}"]),  #949 (line in Coconut source)
        "```"])  #951 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_curl)  #936 (line in Coconut source)


def _quoted(s: str) -> str:  #955 (line in Coconut source)
    return ('"' + "".join(("\\" + c if c in '"\\$`' else c for c in s)) + '"')  #956 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #955 (line in Coconut source)


__all__ = [  #960 (line in Coconut source)
    "docsFor",  #961 (line in Coconut source)
    "docs",  #962 (line in Coconut source)
    "pretty",  #963 (line in Coconut source)
    "PrettyJSON",  #964 (line in Coconut source)
    "markdown",  #965 (line in Coconut source)
    "markdownWith",  #966 (line in Coconut source)
    "RenderingOptions",  #967 (line in Coconut source)
    "defRenderingOptions",  #968 (line in Coconut source)
    "ShowContentTypes",  #969 (line in Coconut source)
    "AllContentTypes",  #970 (line in Coconut source)
    "FirstContentType",  #971 (line in Coconut source)
    "docsWith",  #972 (line in Coconut source)
    "docsWithIntros",  #973 (line in Coconut source)
    "docsWithOptions",  #974 (line in Coconut source)
    "ExtraInfo",  #975 (line in Coconut source)
    "extraInfo",  #976 (line in Coconut source)
    "DocOptions",  #977 (line in Coconut source)
    "defaultDocOptions",  #978 (line in Coconut source)
    "Samples",  #979 (line in Coconut source)
    "toSamples",  #980 (line in Coconut source)
    "toSample",  #981 (line in Coconut source)
    "noSamples",  #982 (line in Coconut source)
    "singleSample",  #983 (line in Coconut source)
    "samples",  #984 (line in Coconut source)
    "sampleByteString",  #985 (line in Coconut source)
    "sampleByteStrings",  #986 (line in Coconut source)
    "Endpoint",  #987 (line in Coconut source)
    "defEndpoint",  #988 (line in Coconut source)
    "showPath",  #989 (line in Coconut source)
    "API",  #990 (line in Coconut source)
    "emptyAPI",  #991 (line in Coconut source)
    "DocAuthentication",  #992 (line in Coconut source)
    "DocCapture",  #993 (line in Coconut source)
    "DocQueryParam",  #994 (line in Coconut source)
    "ParamKind",  #995 (line in Coconut source)
    "Normal",  #996 (line in Coconut source)
    "List",  #997 (line in Coconut source)
    "Flag",  #998 (line in Coconut source)
    "DocFragment",  #999 (line in Coconut source)
    "DocNote",  #1000 (line in Coconut source)
    "DocIntro",  #1001 (line in Coconut source)
    "Response",  #1002 (line in Coconut source)
    "combineResponse",  #1003 (line in Coconut source)
    "defResponse",  #1004 (line in Coconut source)
    "Action",  #1005 (line in Coconut source)
    "combineAction",  #1006 (line in Coconut source)
    "defAction",  #1007 (line in Coconut source)
    "single"]  #1008 (line in Coconut source)
