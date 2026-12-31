#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2a5c5685

# Compiled with Coconut version 3.4.0-post_dev116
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
    _coconut_header_info = ('3.4.0-post_dev116', '39', True)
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
from prelude.typevars import TypeForm  #50 (line in Coconut source)
from prelude.util import field_types  #51 (line in Coconut source)
from prelude.util import type_parts  #51 (line in Coconut source)
from prelude.Web.HttpApiData import toHeader  #52 (line in Coconut source)


# What there is to say:


@deriving(Ord)  #58 (line in Coconut source)
class Endpoint(_coconut.NamedTuple("Endpoint", [("path", 'T.Tuple[str, ...]'), ("method", 'bytes')])):  #59 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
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


class DocCapture(_coconut.NamedTuple("DocCapture", [("capSymbol", 'str'), ("capDesc", 'str')])):  #79 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_ParamKind = _coconut.class_named(_coconut_py_str('ParamKind'))(_coconut_union_ParamKind)  #85 (line in Coconut source)
class Normal(_coconut_union_ParamKind, _coconut.collections.namedtuple("Normal", ()), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ()  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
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

class Flag(_coconut_union_ParamKind, _coconut.collections.namedtuple("Flag", ()), _coconut.union_variant):  #92 (line in Coconut source)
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



if TYPE_CHECKING:  #85 (line in Coconut source)
    ParamKind: _coconut.typing.TypeAlias = Normal | List | Flag  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    _coconut_union_ParamKind.__union_variants__ = (Normal, List, Flag)  #85 (line in Coconut source)
    _coconut_union_ParamKind.__union__ = _coconut_union_ParamKind  #85 (line in Coconut source)
    ParamKind = _coconut_union_ParamKind  #85 (line in Coconut source)

class DocQueryParam(_coconut.NamedTuple("DocQueryParam", [("paramName", 'str'), ("paramValues", '_coconut.typing.Sequence[str]'), ("paramDesc", 'str'), ("paramKind", 'ParamKind')])):  #95 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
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

class DocFragment(_coconut.NamedTuple("DocFragment", [("fragSymbol", 'str'), ("fragDesc", 'str')])):  #107 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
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

class DocIntro(_coconut.NamedTuple("DocIntro", [("introTitle", 'str'), ("introBody", '_coconut.typing.Sequence[str]')])):  #113 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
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

class DocAuthentication(_coconut.NamedTuple("DocAuthentication", [("authIntro", 'str'), ("authDataRequired", 'str')])):  #120 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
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

class DocNote(_coconut.NamedTuple("DocNote", [("noteTitle", 'str'), ("noteBody", '_coconut.typing.Sequence[str]')])):  #126 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #126 (line in Coconut source)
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



class Response(_coconut.NamedTuple("Response", [("respStatus", 'int'), ("respTypes", '_coconut.typing.Sequence[MediaType]'), ("respBody", '_coconut.typing.Sequence[_Body]'), ("respHeaders", '_coconut.typing.Sequence[Header]')])):  #135 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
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


class Action(_coconut.NamedTuple("Action", [("authInfo", '_coconut.typing.Sequence[DocAuthentication]'), ("captures", '_coconut.typing.Sequence[DocCapture]'), ("headers", '_coconut.typing.Sequence[Header]'), ("params", '_coconut.typing.Sequence[DocQueryParam]'), ("fragment", 'Maybe[DocFragment]'), ("notes", '_coconut.typing.Sequence[DocNote]'), ("rqtypes", '_coconut.typing.Sequence[MediaType]'), ("rqbody", '_coconut.typing.Sequence[_Body]'), ("response", 'Response')])):  #164 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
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


class API(_coconut.NamedTuple("API", [("apiIntros", '_coconut.typing.Sequence[DocIntro]'), ("apiEndpoints", '_Endpoints')])):  #217 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #217 (line in Coconut source)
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


class ExtraInfo(_coconut.NamedTuple("ExtraInfo", [("endpoints", '_Endpoints')])):  #242 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #242 (line in Coconut source)
    def __hash__(self):  #242 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #242 (line in Coconut source)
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



class DocOptions(_coconut.NamedTuple("DocOptions", [("maxSamples", 'int'), ("described", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Union[Api[T.Any, T.Any], _A.Combinator[T.Any, T.Any]], Description])]')])):  #258 (line in Coconut source)
    """
    data DocOptions = DocOptions {_maxSamples :: Int}
    -- maxSamples is how many examples there can be of each body, and described
    --  what the parts of routes are for (which Haskell has ToCapture, ToParam,
    --  ToFragment, and ToAuthInfo for)
    """  #267 (line in Coconut source)


    #: defaultDocOptions :: DocOptions
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ('maxSamples', 'described')  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #258 (line in Coconut source)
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
    def __new__(cls,  #258 (line in Coconut source)
        maxSamples: int=5,  #259 (line in Coconut source)
        described: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Union[Api[T.Any, T.Any], _A.Combinator[T.Any, T.Any]], Description])]=()):  #260 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSamples, described))  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #258 (line in Coconut source)
        _field_defaults = {"maxSamples": __new__.__defaults__[0], "described": __new__.__defaults__[1]}  #258 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSamples', 'described'))  #258 (line in Coconut source)

defaultDocOptions: DocOptions = DocOptions()  #271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #271 (line in Coconut source)


# Samples:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #277 (line in Coconut source)
if TYPE_CHECKING:  #277 (line in Coconut source)
    Samples = _coconut.TypeAliasType("Samples", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut_typevar_A_0])]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #277 (line in Coconut source)
else:  #277 (line in Coconut source)
    Samples = _coconut_type_alias('Samples', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut_typevar_A_0])]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #277 (line in Coconut source)


# more than anyone would read
_ENOUGH = 100  #280 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def toSamples(tp: TypeForm[_coconut_typevar_A_1]) -> Samples[_coconut_typevar_A_1]:  #283 (line in Coconut source)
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
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(_samples)(tp, ())  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSamples)  #283 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _samples(tp: T.Any, within: T.Tuple[T.Any, ...]) -> T.Any:  #301 (line in Coconut source)
    # (a type that's inside of itself has to end somewhere)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #308 (line in Coconut source)


    if within.count(tp) > 1:  #305 (line in Coconut source)
        return []  #305 (line in Coconut source)
    return _coconut_tail_call_of(_samples_of)(_coconut_where_origin_0, _coconut_where_args_0, tp, _coconut_complex_partial(_samples, {1: (*within, tp)}, 2, ()))  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_samples)  #301 (line in Coconut source)


if TYPE_CHECKING:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    def _samples_of(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, inside: _coconut.typing.Callable[[T.Any], Samples[T.Any]]) -> Samples[T.Any]:  #311 (line in Coconut source)

        _coconut_case_item_0 = origin  #318 (line in Coconut source)
        if _coconut.bool():  #318 (line in Coconut source)
            return samples([False, True])  #318 (line in Coconut source)
        _coconut_case_origin_0 = origin  #319 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__toSamples__"):  #323 (line in Coconut source)
            return method(_coconut_case_origin_0, "__toSamples__")(*args)  #324 (line in Coconut source)
        if origin is None:  #325 (line in Coconut source)
            return singleSample(None)  #325 (line in Coconut source)
        _coconut_case_item_1 = origin  #326 (line in Coconut source)
        if _coconut.bool():  #326 (line in Coconut source)
            return singleSample(None)  #326 (line in Coconut source)
        _coconut_case_item_2 = origin  #327 (line in Coconut source)
        if _coconut.bool():  #327 (line in Coconut source)
            return samples([LT(), EQ(), GT()])  #327 (line in Coconut source)
        if _coconut.bool():  #328 (line in Coconut source)
            return [found for arg in args for found in inside(arg)]  #328 (line in Coconut source)
        _coconut_case_item_3 = origin  #329 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #329 (line in Coconut source)
        _coconut_case_item_4 = args  #329 (line in Coconut source)
        if _coconut.bool():  #329 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #329 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #329 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #329 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #329 (line in Coconut source)
            return _all_of(tuple, inside(_coconut_case_tp_0))  #329 (line in Coconut source)
        _coconut_case_item_6 = origin  #330 (line in Coconut source)
        if _coconut.bool():  #330 (line in Coconut source)
            return _products(  #330 (line in Coconut source)
                lambda *xs: xs, [inside(arg) for arg in args])  #331 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #333 (line in Coconut source)
        _coconut_case_item_7 = args  #333 (line in Coconut source)
        if _coconut.bool():  #333 (line in Coconut source)
            _coconut_case_origin_1 = _coconut_sentinel  #333 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #333 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 1  #333 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #333 (line in Coconut source)
            if _coconut_case_origin_1 in (list, _abc.Sequence, _abc.Iterable):  #337 (line in Coconut source)
                return _all_of(list, inside(_coconut_case_tp_1))  #338 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_case_args_0 = _coconut_sentinel  #339 (line in Coconut source)
        if constructors_of(_coconut_case_origin_2):  #339 (line in Coconut source)
            return _sums([  #339 (line in Coconut source)
                _products(  #340 (line in Coconut source)
                    con, [inside(field) for field in field_types(con, _coconut_case_args_0, _coconut_case_origin_2).values()])  #341 (line in Coconut source)
                for con in constructors_of(_coconut_case_origin_2)])  #343 (line in Coconut source)
        return noInstance("ToSample", tp)  #345 (line in Coconut source)


else:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, inside', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "inside": '_coconut.typing.Callable[[T.Any], Samples[T.Any]]', "return": 'Samples[T.Any]'})  #311 (line in Coconut source)
    def _samples_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #311 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #311 (line in Coconut source)
        if not _coconut_match_check_0:  #318 (line in Coconut source)
            if _coconut_match_args_len == 4:  #318 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #318 (line in Coconut source)
                    if not _coconut_match_kwargs:  #318 (line in Coconut source)
                        _coconut_match_check_0 = True  #318 (line in Coconut source)
            if _coconut_match_check_0:  #318 (line in Coconut source)

                return _coconut_tail_call_of(samples)([False, True])  #318 (line in Coconut source)

        if not _coconut_match_check_0:  #319 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #319 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #319 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #319 (line in Coconut source)
                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                    _coconut_match_check_0 = True  #319 (line in Coconut source)
            if _coconut_match_check_0:  #319 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #319 (line in Coconut source)
                args = _coconut_match_set_name_args  #319 (line in Coconut source)
                if (defines)(origin, "__toSamples__"):  #323 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__toSamples__"))(*args)  #324 (line in Coconut source)
                else:  #323 (line in Coconut source)
                    _coconut_match_check_0 = False  #319 (line in Coconut source)

        if not _coconut_match_check_0:  #325 (line in Coconut source)
            if _coconut_match_args_len == 4:  #325 (line in Coconut source)
                if _coconut_match_args[0] is None:  #325 (line in Coconut source)
                    if not _coconut_match_kwargs:  #325 (line in Coconut source)
                        _coconut_match_check_0 = True  #325 (line in Coconut source)
            if _coconut_match_check_0:  #325 (line in Coconut source)

                return _coconut_tail_call_of(singleSample)(None)  #325 (line in Coconut source)

        if not _coconut_match_check_0:  #326 (line in Coconut source)
            if _coconut_match_args_len == 4:  #326 (line in Coconut source)
                if _coconut_match_args[0] == type(None):  #326 (line in Coconut source)
                    if not _coconut_match_kwargs:  #326 (line in Coconut source)
                        _coconut_match_check_0 = True  #326 (line in Coconut source)
            if _coconut_match_check_0:  #326 (line in Coconut source)

                return _coconut_tail_call_of(singleSample)(None)  #326 (line in Coconut source)

        if not _coconut_match_check_0:  #327 (line in Coconut source)
            if _coconut_match_args_len == 4:  #327 (line in Coconut source)
                if _coconut_match_args[0] == Ordering:  #327 (line in Coconut source)
                    if not _coconut_match_kwargs:  #327 (line in Coconut source)
                        _coconut_match_check_0 = True  #327 (line in Coconut source)
            if _coconut_match_check_0:  #327 (line in Coconut source)

                return _coconut_tail_call_of(samples)([LT(), EQ(), GT()])  #327 (line in Coconut source)

        if not _coconut_match_check_0:  #328 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #328 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #328 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #328 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #328 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #328 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_0  #328 (line in Coconut source)
                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                        _coconut_match_check_0 = True  #328 (line in Coconut source)
            if _coconut_match_check_0:  #328 (line in Coconut source)
                args = _coconut_match_set_name_args  #328 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #328 (line in Coconut source)

                return [found for arg in args for found in inside(arg)]  #328 (line in Coconut source)

        if not _coconut_match_check_0:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #329 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #329 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #329 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2) and (_coconut_match_temp_1[1] == Ellipsis):  #329 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_1[0]  #329 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_2  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_0 = True  #329 (line in Coconut source)
            if _coconut_match_check_0:  #329 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #329 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #329 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #329 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (tp, ==Ellipsis), _, inside)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #329 (line in Coconut source)

                return _coconut_tail_call_of(_all_of)(tuple, inside(tp))  #329 (line in Coconut source)

        if not _coconut_match_check_0:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #330 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #330 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #330 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #330 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_3  #330 (line in Coconut source)
                    if not _coconut_match_kwargs:  #330 (line in Coconut source)
                        _coconut_match_check_0 = True  #330 (line in Coconut source)
            if _coconut_match_check_0:  #330 (line in Coconut source)
                args = _coconut_match_set_name_args  #330 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #330 (line in Coconut source)

                return _coconut_tail_call_of(_products)(  #330 (line in Coconut source)
                    lambda *xs: xs, [inside(arg) for arg in args])  #331 (line in Coconut source)

        if not _coconut_match_check_0:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #333 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #333 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #333 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 1):  #333 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_4[0]  #333 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_5  #333 (line in Coconut source)
                    if not _coconut_match_kwargs:  #333 (line in Coconut source)
                        _coconut_match_check_0 = True  #333 (line in Coconut source)
            if _coconut_match_check_0:  #333 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #333 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #333 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #333 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #337 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #333 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (tp,), _, inside if origin in (list, _abc.Sequence, _abc.Iterable))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #333 (line in Coconut source)

                    return _coconut_tail_call_of(_all_of)(list, inside(tp))  #338 (line in Coconut source)
                else:  #337 (line in Coconut source)
                    _coconut_match_check_0 = False  #333 (line in Coconut source)

        if not _coconut_match_check_0:  #339 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #339 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #339 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #339 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #339 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_temp_6  #339 (line in Coconut source)
                if not _coconut_match_kwargs:  #339 (line in Coconut source)
                    _coconut_match_check_0 = True  #339 (line in Coconut source)
            if _coconut_match_check_0:  #339 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #339 (line in Coconut source)
                args = _coconut_match_set_name_args  #339 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #339 (line in Coconut source)
                if constructors_of(origin):  #339 (line in Coconut source)

                    return _coconut_tail_call_of(_sums)([  #339 (line in Coconut source)
                        _products(  #340 (line in Coconut source)
                            con, [inside(field) for field in field_types(con, args, origin).values()])  #341 (line in Coconut source)
                        for con in constructors_of(origin)])  #343 (line in Coconut source)
                else:  #339 (line in Coconut source)
                    _coconut_match_check_0 = False  #339 (line in Coconut source)

        if not _coconut_match_check_0:  #345 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #345 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #345 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #345 (line in Coconut source)
                if not _coconut_match_kwargs:  #345 (line in Coconut source)
                    _coconut_match_check_0 = True  #345 (line in Coconut source)
            if _coconut_match_check_0:  #345 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #345 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToSample", tp)  #345 (line in Coconut source)



        if _coconut_match_check_0 is False:  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _samples_of', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)




@_coconut_tco  #348 (line in Coconut source)
def _all_of(make: T.Any, found: Samples[T.Any]) -> Samples[T.Any]:  #348 (line in Coconut source)
    return _coconut_tail_call_of(singleSample)(  #348 (line in Coconut source)
        make((x for _, x in found)))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #348 (line in Coconut source)


def _products(make: T.Any, fields: _coconut.typing.Sequence[Samples[T.Any]]) -> Samples[T.Any]:  #353 (line in Coconut source)
    return [(about, make(*xs)) for about, xs in _paired(fields)]  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_products)  #353 (line in Coconut source)


if TYPE_CHECKING:  #358 (line in Coconut source)
    def _paired(fields: _coconut.typing.Sequence[Samples[T.Any]]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Tuple[T.Any, ...]])]:  #358 (line in Coconut source)
        """Every way to choose one from each, starting with the first of all of them."""  #358 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((fields,)))  #361 (line in Coconut source)
        if _coconut.isinstance(fields, _coconut.abc.Sequence) and not _coconut.isinstance(fields, (_coconut.str, _coconut.bytes)) and _coconut.len(fields) == 0:  #361 (line in Coconut source)
            return [("", ()),]  #361 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((fields,)))  #362 (line in Coconut source)
        if _coconut.isinstance(fields, _coconut.abc.Sequence) and not _coconut.isinstance(fields, (_coconut.str, _coconut.bytes)) and _coconut.len(fields) == 1:  #362 (line in Coconut source)
            found = fields[0]  # pyright: ignore[reportGeneralTypeIssues]  #362 (line in Coconut source)
            return [(about, (x,)) for about, x in found]  #362 (line in Coconut source)
        half = len(fields) // 2  #364 (line in Coconut source)
        firsts, seconds = _paired(fields[:half]), _paired(fields[half:])  #365 (line in Coconut source)
        both = (  #366 (line in Coconut source)
            (firsts[i], seconds[n - i])  #367 (line in Coconut source)
            for n in range(len(firsts) + len(seconds))  #368 (line in Coconut source)
            for i in range(n + 1)  #369 (line in Coconut source)
            if i < len(firsts) and n - i < len(seconds))  #370 (line in Coconut source)
        return [  #372 (line in Coconut source)
            (", ".join(filter(None, (first, second))), (*xs, *ys))  #373 (line in Coconut source)
            for (first, xs), (second, ys) in _islice(both, _ENOUGH)]  #374 (line in Coconut source)


else:  #358 (line in Coconut source)
    @_coconut_match_params('0 fields', {"fields": '_coconut.typing.Sequence[Samples[T.Any]]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Tuple[T.Any, ...]])]'})  #358 (line in Coconut source)
    def _paired(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #358 (line in Coconut source)
        """Every way to choose one from each, starting with the first of all of them."""  #358 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #358 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #358 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #358 (line in Coconut source)
        if not _coconut_match_check_1:  #361 (line in Coconut source)
            if _coconut_match_args_len == 1:  #361 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #361 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 0):  #361 (line in Coconut source)
                    if not _coconut_match_kwargs:  #361 (line in Coconut source)
                        _coconut_match_check_1 = True  #361 (line in Coconut source)
            if _coconut_match_check_1:  #361 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #361 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #361 (line in Coconut source)

                return [("", ()),]  #361 (line in Coconut source)

        if not _coconut_match_check_1:  #362 (line in Coconut source)
            if _coconut_match_args_len == 1:  #362 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #362 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 1):  #362 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_8[0]  #362 (line in Coconut source)
                    if not _coconut_match_kwargs:  #362 (line in Coconut source)
                        _coconut_match_check_1 = True  #362 (line in Coconut source)
            if _coconut_match_check_1:  #362 (line in Coconut source)
                found = _coconut_match_set_name_found  #362 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #362 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([found])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #362 (line in Coconut source)

                return [(about, (x,)) for about, x in found]  #362 (line in Coconut source)

        if not _coconut_match_check_1:  #363 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #363 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #363 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_9  #363 (line in Coconut source)
                if not _coconut_match_kwargs:  #363 (line in Coconut source)
                    _coconut_match_check_1 = True  #363 (line in Coconut source)
            if _coconut_match_check_1:  #363 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #363 (line in Coconut source)

                half = len(fields) // 2  #364 (line in Coconut source)
                firsts, seconds = _paired(fields[:half]), _paired(fields[half:])  #365 (line in Coconut source)
                both = (  #366 (line in Coconut source)
                    (firsts[i], seconds[n - i])  #367 (line in Coconut source)
                    for n in range(len(firsts) + len(seconds))  #368 (line in Coconut source)
                    for i in range(n + 1)  #369 (line in Coconut source)
                    if i < len(firsts) and n - i < len(seconds))  #370 (line in Coconut source)
                return [(", ".join(filter(None, (first, second))), (*xs, *ys))  #373 (line in Coconut source)
                    for (first, xs), (second, ys) in _islice(both, _ENOUGH)]  #374 (line in Coconut source)



        if _coconut_match_check_1 is False:  #358 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _paired', _coconut_match_args, _coconut_match_kwargs)  #358 (line in Coconut source)




if TYPE_CHECKING:  #378 (line in Coconut source)
    def _sums(found: _coconut.typing.Sequence[Samples[T.Any]]) -> Samples[T.Any]:  #378 (line in Coconut source)
        """Some from each, in turn."""  #378 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #381 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 0:  #381 (line in Coconut source)
            return []  #381 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #382 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 1:  #382 (line in Coconut source)
            one = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #382 (line in Coconut source)
            return one  #382 (line in Coconut source)
        several = found  #383 (line in Coconut source)
        half = len(several) // 2  #384 (line in Coconut source)
        sides = [_sums(several[:half]), _sums(several[half:])]  #385 (line in Coconut source)
        return [side[i] for i in range(max(map(len, sides))) for side in sides if i < len(side)]  #386 (line in Coconut source)


else:  #378 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": '_coconut.typing.Sequence[Samples[T.Any]]', "return": 'Samples[T.Any]'})  #378 (line in Coconut source)
    def _sums(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #378 (line in Coconut source)
        """Some from each, in turn."""  #378 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #378 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #378 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #378 (line in Coconut source)
        if not _coconut_match_check_2:  #381 (line in Coconut source)
            if _coconut_match_args_len == 1:  #381 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #381 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 0):  #381 (line in Coconut source)
                    if not _coconut_match_kwargs:  #381 (line in Coconut source)
                        _coconut_match_check_2 = True  #381 (line in Coconut source)
            if _coconut_match_check_2:  #381 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #381 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #381 (line in Coconut source)

                return []  #381 (line in Coconut source)

        if not _coconut_match_check_2:  #382 (line in Coconut source)
            if _coconut_match_args_len == 1:  #382 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #382 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 1):  #382 (line in Coconut source)
                    _coconut_match_set_name_one = _coconut_match_temp_11[0]  #382 (line in Coconut source)
                    if not _coconut_match_kwargs:  #382 (line in Coconut source)
                        _coconut_match_check_2 = True  #382 (line in Coconut source)
            if _coconut_match_check_2:  #382 (line in Coconut source)
                one = _coconut_match_set_name_one  #382 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #382 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([one])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #382 (line in Coconut source)

                return one  #382 (line in Coconut source)

        if not _coconut_match_check_2:  #383 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("several" in _coconut_match_kwargs)):  #383 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("several")  #383 (line in Coconut source)
                _coconut_match_set_name_several = _coconut_match_temp_12  #383 (line in Coconut source)
                if not _coconut_match_kwargs:  #383 (line in Coconut source)
                    _coconut_match_check_2 = True  #383 (line in Coconut source)
            if _coconut_match_check_2:  #383 (line in Coconut source)
                several = _coconut_match_set_name_several  #383 (line in Coconut source)

                half = len(several) // 2  #384 (line in Coconut source)
                sides = [_sums(several[:half]), _sums(several[half:])]  #385 (line in Coconut source)
                return [side[i] for i in range(max(map(len, sides))) for side in sides if i < len(side)]  #386 (line in Coconut source)



        if _coconut_match_check_2 is False:  #378 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sums', _coconut_match_args, _coconut_match_kwargs)  #378 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #393 (line in Coconut source)
def toSample(tp: TypeForm[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #389 (line in Coconut source)
    """
    toSample :: ToSample a => Proxy a -> Maybe a
    -- the first one
    """  #393 (line in Coconut source)
    _coconut_where_found_0 = toSamples(tp)  #395 (line in Coconut source)


    #: noSamples :: [(Text, a)]
    if _coconut_where_found_0:  #394 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_found_0[0][1])  #394 (line in Coconut source)
    return nothing  #394 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSample)  #389 (line in Coconut source)


noSamples: Samples[T.Any] = []  #399 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #399 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #402 (line in Coconut source)

def singleSample(x: _coconut_typevar_A_3) -> Samples[_coconut_typevar_A_3]:  #402 (line in Coconut source)
    """
    singleSample :: a -> [(Text, a)]
    """  #405 (line in Coconut source)
    return [("", x),]  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleSample)  #402 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #409 (line in Coconut source)

def samples(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> Samples[_coconut_typevar_A_4]:  #409 (line in Coconut source)
    """
    samples :: [a] -> [(Text, a)]
    """  #412 (line in Coconut source)
    return [("", x) for x in xs]  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples)  #409 (line in Coconut source)


def sampleByteStrings(ctypes: ContentTypes, tp: T.Any) -> _coconut.typing.Sequence[_Body]:  #416 (line in Coconut source)
    """
    sampleByteStrings :: (ToSample a, AllMimeRender ctypes a) => Proxy ctypes -> Proxy a -> [(Text, MediaType, ByteString)]
    -- each sample in each content type
    """  #420 (line in Coconut source)
    return [  #421 (line in Coconut source)
        (about, media, b"" if (isinstance)(x, NoContent) else ctype.mimeRender(x))  #422 (line in Coconut source)
        for about, x in toSamples(tp)  #423 (line in Coconut source)
        for ctype in ctypes  #424 (line in Coconut source)
        for media in ctype.contentTypes()]  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampleByteStrings)  #416 (line in Coconut source)


def sampleByteString(ctypes: ContentTypes, tp: T.Any) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[MediaType, bytes])]:  #429 (line in Coconut source)
    """
    sampleByteString :: (ToSample a, AllMimeRender ctypes a) => Proxy ctypes -> Proxy a -> [(MediaType, ByteString)]
    -- the first sample in each content type
    """  #433 (line in Coconut source)
    return [  #434 (line in Coconut source)
        (media, b"" if (isinstance)(x, NoContent) else ctype.mimeRender(x))  #435 (line in Coconut source)
        for _, x in toSamples(tp)[:1]  #436 (line in Coconut source)
        for ctype in ctypes  #437 (line in Coconut source)
        for media in ctype.contentTypes()]  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampleByteString)  #429 (line in Coconut source)


def _sample_header(header: _A.HeaderOf[T.Any, T.Any]) -> Header:  #442 (line in Coconut source)
    # (it's not worth an error if there isn't one, unlike for a body)
    return (  #444 (line in Coconut source)
        mk(header.headerName.encode()),  #445 (line in Coconut source)
        maybe(  #446 (line in Coconut source)
            b"<no header sample provided>",  #447 (line in Coconut source)
            toHeader,  #448 (line in Coconut source)
            safe_call(toSample, header.headerType).handle(  #449 (line in Coconut source)
                TypeError, const(nothing)  #450 (line in Coconut source)
            ).unwrap()))  #451 (line in Coconut source)


# From an API:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample_header)  #442 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def docs(api: Api[T.Any, T.Any]) -> API:  #459 (line in Coconut source)
    """
    docs :: HasDocs api => Proxy api -> API
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(docsWithOptions)(api, defaultDocOptions)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docs)  #459 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def docsWithOptions(api: Api[T.Any, T.Any], options: DocOptions) -> API:  #466 (line in Coconut source)
    """
    docsWithOptions :: HasDocs api => Proxy api -> DocOptions -> API
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of(docsFor)(api, (defEndpoint, defAction), options)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsWithOptions)  #466 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def docsWithIntros(intros: _coconut.typing.Sequence[DocIntro], api: Api[T.Any, T.Any]) -> API:  #473 (line in Coconut source)
    """
    docsWithIntros :: HasDocs api => [DocIntro] -> Proxy api -> API
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(docsWith)(defaultDocOptions, intros, ExtraInfo(), api)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsWithIntros)  #473 (line in Coconut source)


def docsWith(  #480 (line in Coconut source)
    options: DocOptions,  #481 (line in Coconut source)
    intros: _coconut.typing.Sequence[DocIntro],  #482 (line in Coconut source)
    extra: ExtraInfo,  #483 (line in Coconut source)
    api: Api[T.Any, T.Any]  #484 (line in Coconut source)
    ) -> API:  #485 (line in Coconut source)
    """
    docsWith :: HasDocs api => DocOptions -> [DocIntro] -> ExtraInfo api -> Proxy api -> API
    """  #488 (line in Coconut source)
    found = docsWithOptions(api, options)  #489 (line in Coconut source)
    unknown = [key for key in extra.endpoints if key not in found.apiEndpoints]  #490 (line in Coconut source)
    if unknown:  #491 (line in Coconut source)
        raise ValueError(  #492 (line in Coconut source)
            f"docsWith: there's extra information about {unknown[0]}, which isn't in the API")  #493 (line in Coconut source)
    return API(  #495 (line in Coconut source)
        (*found.apiIntros, *intros), _combined(found.apiEndpoints, extra.endpoints))  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsWith)  #480 (line in Coconut source)


def extraInfo(endpoint: Api[T.Any, T.Any], action: Action) -> ExtraInfo:  #500 (line in Coconut source)
    """
    extraInfo :: (IsIn endpoint api, HasLink endpoint, HasDocs endpoint) => Proxy endpoint -> Action -> ExtraInfo api
    -- more about a route, such as notes, which can be combined with <>
    """  #504 (line in Coconut source)
    return ExtraInfo(frozendict({  #505 (line in Coconut source)
        _endpoint_of(route): action for route in routesOf(endpoint)}))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extraInfo)  #500 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def _endpoint_of(route: _A.Route) -> Endpoint:  #510 (line in Coconut source)
    return _coconut_tail_call_of(Endpoint)(  #510 (line in Coconut source)
        tuple((name for part in route.parts for name in _in_path(part))),  #511 (line in Coconut source)
        _method_of(route.endpoint))  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_endpoint_of)  #510 (line in Coconut source)


if TYPE_CHECKING:  #516 (line in Coconut source)
    def _in_path(part: T.Any) -> _coconut.typing.Sequence[str]:  #516 (line in Coconut source)

        if _coconut.isinstance(part, str):  #518 (line in Coconut source)
            name = part  #518 (line in Coconut source)
            return [name,]  #518 (line in Coconut source)
        _coconut_case_item_8 = part  #519 (line in Coconut source)
        if _coconut.bool():  #519 (line in Coconut source)
            _coconut_case_part_0 = _coconut_sentinel  #519 (line in Coconut source)
            return [":" + _coconut_case_part_0.captureName,]  #519 (line in Coconut source)
        _coconut_case_part_1 = _coconut_sentinel  #520 (line in Coconut source)
        if (defines)(_coconut_case_part_1, "__docsFor__"):  #520 (line in Coconut source)
            return method(_coconut_case_part_1, "__docsFor__")(  #520 (line in Coconut source)
                defEndpoint, defAction, defaultDocOptions  #521 (line in Coconut source)
                )[0].path  #522 (line in Coconut source)
        return []  #523 (line in Coconut source)


else:  #516 (line in Coconut source)
    @_coconut_match_params('0 part', {"part": 'T.Any', "return": '_coconut.typing.Sequence[str]'})  #516 (line in Coconut source)
    def _in_path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #516 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #516 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #516 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #516 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #516 (line in Coconut source)
        if not _coconut_match_check_3:  #518 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #518 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #518 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #518 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, str):  #518 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_13  #518 (line in Coconut source)
                    if not _coconut_match_kwargs:  #518 (line in Coconut source)
                        _coconut_match_check_3 = True  #518 (line in Coconut source)
            if _coconut_match_check_3:  #518 (line in Coconut source)
                name = _coconut_match_set_name_name  #518 (line in Coconut source)

                return [name,]  #518 (line in Coconut source)

        if not _coconut_match_check_3:  #519 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #519 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)):  #519 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #519 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, (_A.CaptureOf, _A.CaptureAll)):  #519 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_14  #519 (line in Coconut source)
                    if not _coconut_match_kwargs:  #519 (line in Coconut source)
                        _coconut_match_check_3 = True  #519 (line in Coconut source)
            if _coconut_match_check_3:  #519 (line in Coconut source)
                part = _coconut_match_set_name_part  #519 (line in Coconut source)

                return [":" + part.captureName,]  #519 (line in Coconut source)

        if not _coconut_match_check_3:  #520 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #520 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)):  #520 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #520 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_15  #520 (line in Coconut source)
                if not _coconut_match_kwargs:  #520 (line in Coconut source)
                    _coconut_match_check_3 = True  #520 (line in Coconut source)
            if _coconut_match_check_3:  #520 (line in Coconut source)
                part = _coconut_match_set_name_part  #520 (line in Coconut source)
                if (defines)(part, "__docsFor__"):  #520 (line in Coconut source)

                    return method(part, "__docsFor__")(  #520 (line in Coconut source)
                        defEndpoint, defAction, defaultDocOptions  #521 (line in Coconut source)
                        )[0].path  #522 (line in Coconut source)
                else:  #520 (line in Coconut source)
                    _coconut_match_check_3 = False  #520 (line in Coconut source)

        if not _coconut_match_check_3:  #523 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #523 (line in Coconut source)
            if _coconut_match_args_len == 1:  #523 (line in Coconut source)
                if not _coconut_match_kwargs:  #523 (line in Coconut source)
                    _coconut_match_check_3 = True  #523 (line in Coconut source)
            if _coconut_match_check_3:  #523 (line in Coconut source)

                return []  #523 (line in Coconut source)



        if _coconut_match_check_3 is False:  #516 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_path', _coconut_match_args, _coconut_match_kwargs)  #516 (line in Coconut source)




@_coconut_tco  #526 (line in Coconut source)
def _method_of(end: Api[T.Any, T.Any]) -> bytes:  #526 (line in Coconut source)
    if (isinstance)(end, (_A.Verb, _A.NoContentVerb, _A.UVerb, _A.StreamOf)):  #528 (line in Coconut source)
        return _coconut_tail_call_of(renderStdMethod)(end.method)  #527 (line in Coconut source)
    return b"GET"  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_method_of)  #526 (line in Coconut source)


def docsFor(  #533 (line in Coconut source)
    api: Api[T.Any, T.Any],  #534 (line in Coconut source)
    start: (_coconut.typing.Tuple[Endpoint, Action]),  #535 (line in Coconut source)
    options: DocOptions  #536 (line in Coconut source)
    ) -> API:  #537 (line in Coconut source)
    """
    docsFor :: HasDocs api => Proxy api -> (Endpoint, Action) -> DocOptions -> API
    -- for an API that comes after something else
    """  #541 (line in Coconut source)
    return reduce(  #542 (line in Coconut source)
        mappend, (_docs_of(route, start, options) for route in routesOf(api)), emptyAPI)  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsFor)  #533 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def _docs_of(route: _A.Route, start: (_coconut.typing.Tuple[Endpoint, Action]), options: DocOptions) -> API:  #547 (line in Coconut source)
    _coconut_where_endpoint_0, _coconut_where_action_0 = reduce(  #552 (line in Coconut source)
        lambda so_far, part: _after_part(part, *so_far, options), route.parts, start)  #553 (line in Coconut source)


    return _coconut_tail_call_of(single)(  #548 (line in Coconut source)
        _coconut_where_endpoint_0._replace(method=_method_of(route.endpoint)),  #549 (line in Coconut source)
        _finished(route.endpoint, _coconut_where_action_0, options))  #550 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_docs_of)  #547 (line in Coconut source)


if TYPE_CHECKING:  #557 (line in Coconut source)
    @_coconut_tco  #557 (line in Coconut source)
    def _after_part(part: T.Any, endpoint: Endpoint, action: Action, options: DocOptions) -> (_coconut.typing.Tuple[Endpoint, Action]):  #557 (line in Coconut source)

        _coconut_case_part_2 = part  #564 (line in Coconut source)
        if (defines)(_coconut_case_part_2, "__docsFor__"):  #568 (line in Coconut source)
            return method(_coconut_case_part_2, "__docsFor__")(  #569 (line in Coconut source)
                endpoint, action, options)  #570 (line in Coconut source)
        if _coconut.isinstance(part, str):  #573 (line in Coconut source)
            name = _coconut_sentinel  #572 (line in Coconut source)
            return (_adding_name(endpoint, name), action)  #577 (line in Coconut source)
        _coconut_case_item_9 = part  #578 (line in Coconut source)
        if _coconut.bool():  #579 (line in Coconut source)
            _coconut_case_part_3 = _coconut_sentinel  #578 (line in Coconut source)
            return (_adding_name(endpoint, ":" + _coconut_case_part_3.captureName),  #579 (line in Coconut source)
                _adding(action, captures=[  #580 (line in Coconut source)
                    _described(  #581 (line in Coconut source)
                        _coconut_case_part_3, options, DocCapture(_coconut_case_part_3.captureName, _type_name(_coconut_case_part_3.captureType))),]))  #582 (line in Coconut source)
        _coconut_case_part_4 = _coconut_sentinel  #586 (line in Coconut source)
        return (  #586 (line in Coconut source)
            endpoint, _about_part(_coconut_case_part_4, action, options))  #587 (line in Coconut source)


else:  #557 (line in Coconut source)
    @_coconut_tco  #557 (line in Coconut source)
    @_coconut_match_params('0 part, endpoint, action, options', {"part": 'T.Any', "endpoint": 'Endpoint', "action": 'Action', "options": 'DocOptions', "return": '(_coconut.typing.Tuple[Endpoint, Action])'})  #557 (line in Coconut source)
    def _after_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #557 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #557 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #557 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #557 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #557 (line in Coconut source)
        if not _coconut_match_check_4:  #564 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #564 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("endpoint" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("options" in _coconut_match_kwargs)):  #564 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #564 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("endpoint")  #564 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("action")  #564 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("options")  #564 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_16  #564 (line in Coconut source)
                _coconut_match_set_name_endpoint = _coconut_match_temp_17  #564 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_18  #564 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_19  #564 (line in Coconut source)
                if not _coconut_match_kwargs:  #564 (line in Coconut source)
                    _coconut_match_check_4 = True  #564 (line in Coconut source)
            if _coconut_match_check_4:  #564 (line in Coconut source)
                part = _coconut_match_set_name_part  #564 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #564 (line in Coconut source)
                action = _coconut_match_set_name_action  #564 (line in Coconut source)
                options = _coconut_match_set_name_options  #564 (line in Coconut source)
                if (defines)(part, "__docsFor__"):  #568 (line in Coconut source)

                    return _coconut_tail_call_of(method(part, "__docsFor__"))(endpoint, action, options)  #569 (line in Coconut source)
                else:  #568 (line in Coconut source)
                    _coconut_match_check_4 = False  #564 (line in Coconut source)

        if not _coconut_match_check_4:  #572 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #572 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("name" not in _coconut_match_kwargs) and ("endpoint" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #572 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #572 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #572 (line in Coconut source)
                    _coconut_match_set_name_endpoint = _coconut_match_args[1]  #572 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[2]  #572 (line in Coconut source)
                    if not _coconut_match_kwargs:  #572 (line in Coconut source)
                        _coconut_match_check_4 = True  #572 (line in Coconut source)
            if _coconut_match_check_4:  #572 (line in Coconut source)
                name = _coconut_match_set_name_name  #572 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #572 (line in Coconut source)
                action = _coconut_match_set_name_action  #572 (line in Coconut source)

                return (_adding_name(endpoint, name), action)  #577 (line in Coconut source)

        if not _coconut_match_check_4:  #578 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #578 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("endpoint" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("options" in _coconut_match_kwargs)):  #578 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #578 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("endpoint")  #578 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("action")  #578 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("options")  #578 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, (_A.CaptureOf, _A.CaptureAll)):  #578 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_20  #578 (line in Coconut source)
                    _coconut_match_set_name_endpoint = _coconut_match_temp_21  #578 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_22  #578 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_23  #578 (line in Coconut source)
                    if not _coconut_match_kwargs:  #578 (line in Coconut source)
                        _coconut_match_check_4 = True  #578 (line in Coconut source)
            if _coconut_match_check_4:  #578 (line in Coconut source)
                part = _coconut_match_set_name_part  #578 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #578 (line in Coconut source)
                action = _coconut_match_set_name_action  #578 (line in Coconut source)
                options = _coconut_match_set_name_options  #578 (line in Coconut source)

                return (_adding_name(endpoint, ":" + part.captureName),  #579 (line in Coconut source)
                    _adding(action, captures=[  #580 (line in Coconut source)
                        _described(  #581 (line in Coconut source)
                            part, options, DocCapture(part.captureName, _type_name(part.captureType))),]))  #582 (line in Coconut source)

        if not _coconut_match_check_4:  #586 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #586 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("endpoint" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("options" in _coconut_match_kwargs)):  #586 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #586 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("endpoint")  #586 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("action")  #586 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("options")  #586 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_24  #586 (line in Coconut source)
                _coconut_match_set_name_endpoint = _coconut_match_temp_25  #586 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_26  #586 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_27  #586 (line in Coconut source)
                if not _coconut_match_kwargs:  #586 (line in Coconut source)
                    _coconut_match_check_4 = True  #586 (line in Coconut source)
            if _coconut_match_check_4:  #586 (line in Coconut source)
                part = _coconut_match_set_name_part  #586 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #586 (line in Coconut source)
                action = _coconut_match_set_name_action  #586 (line in Coconut source)
                options = _coconut_match_set_name_options  #586 (line in Coconut source)

                return (endpoint, _about_part(part, action, options))  #587 (line in Coconut source)



        if _coconut_match_check_4 is False:  #557 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_part', _coconut_match_args, _coconut_match_kwargs)  #557 (line in Coconut source)




@_coconut_tco  #591 (line in Coconut source)
def _adding_name(endpoint: Endpoint, name: str) -> Endpoint:  #591 (line in Coconut source)
    return _coconut_tail_call_of(endpoint._replace)(  #591 (line in Coconut source)
        path=(*endpoint.path, name))  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_adding_name)  #591 (line in Coconut source)


def _type_name(tp: T.Any) -> str:  #596 (line in Coconut source)
    return (str(tp) if (__coconut_none_coalesce_0__ := getattr(tp, "__name__", None)) is None else __coconut_none_coalesce_0__)  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #596 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def _described(part: T.Any, options: DocOptions, default: T.Any) -> T.Any:  #599 (line in Coconut source)
    """What the options say that a part is for, whatever its modifiers are."""  #600 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #601 (line in Coconut source)
        default,  #602 (line in Coconut source)
        ident,  #603 (line in Coconut source)
        lookup(  #604 (line in Coconut source)
            _plain(part), [(_plain(known), what) for known, what in options.described]))  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #599 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def _plain(part: T.Any) -> T.Any:  #610 (line in Coconut source)
    if (isinstance)(part, (_A.CaptureOf, _A.QueryParamOf)):  #611 (line in Coconut source)
        return _coconut_tail_call_of(part._replace)(mods=())  #611 (line in Coconut source)
    return part  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #610 (line in Coconut source)


if TYPE_CHECKING:  #614 (line in Coconut source)
    @_coconut_tco  #614 (line in Coconut source)
    def _about_part(part: T.Any, action: Action, options: DocOptions) -> Action:  #614 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_A.HeaderOf, _coconut.typing.cast(_A.HeaderOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #616 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_0):  #616 (line in Coconut source)
            _coconut_case_part_5 = part  #616 (line in Coconut source)
            return _adding(  #616 (line in Coconut source)
                action, headers=[_sample_header(_coconut_case_part_5),])  #617 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_A.QueryParamOf, _coconut.typing.cast(_A.QueryParamOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #619 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_1):  #619 (line in Coconut source)
            _coconut_case_part_6 = part  #619 (line in Coconut source)
            return _with_param(  #619 (line in Coconut source)
                _coconut_case_part_6,  #620 (line in Coconut source)
                action,  #621 (line in Coconut source)
                options,  #622 (line in Coconut source)
                DocQueryParam(_coconut_case_part_6.paramName, [], _type_name(_coconut_case_part_6.paramType), Normal()))  #623 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_A.QueryParams, _coconut.typing.cast(_A.QueryParams, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #625 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_2):  #625 (line in Coconut source)
            _coconut_case_part_7 = part  #625 (line in Coconut source)
            return _with_param(  #625 (line in Coconut source)
                _coconut_case_part_7,  #626 (line in Coconut source)
                action,  #627 (line in Coconut source)
                options,  #628 (line in Coconut source)
                DocQueryParam(_coconut_case_part_7.paramName, [], _type_name(_coconut_case_part_7.paramType), List()))  #629 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_A.QueryFlag, _coconut.typing.cast(_A.QueryFlag, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #631 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_3):  #631 (line in Coconut source)
            _coconut_case_part_8 = part  #631 (line in Coconut source)
            return _with_param(  #631 (line in Coconut source)
                _coconut_case_part_8, action, options, DocQueryParam(_coconut_case_part_8.paramName, [], "", Flag()))  #632 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_A.Fragment, _coconut.typing.cast(_A.Fragment, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #634 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_4):  #634 (line in Coconut source)
            _coconut_case_part_9 = part  #634 (line in Coconut source)
            return action._replace(fragment=Just(  #634 (line in Coconut source)
                _described(_coconut_case_part_9, options, DocFragment("fragment", _type_name(_coconut_case_part_9.fragmentType)))))  #635 (line in Coconut source)
        _coconut_case_item_10 = part  #637 (line in Coconut source)
        if _coconut.bool():  #637 (line in Coconut source)
            _coconut_case_part_10 = _coconut_sentinel  #637 (line in Coconut source)
            return _adding(  #637 (line in Coconut source)
                action, notes=[DocNote(_coconut_case_part_10.description, []),])  #638 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(_A.ReqBodyOf, _coconut.typing.cast(_A.ReqBodyOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #640 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_5):  #640 (line in Coconut source)
            _coconut_case_part_11 = _coconut_sentinel  #640 (line in Coconut source)
            return action._replace(  #640 (line in Coconut source)
                rqtypes=allMime(_coconut_case_part_11.contentTypes),  #641 (line in Coconut source)
                rqbody=sampleByteStrings(_coconut_case_part_11.contentTypes, _coconut_case_part_11.bodyType)[:options.maxSamples])  #642 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(_A.StreamBody, _coconut.typing.cast(_A.StreamBody, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #644 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_6):  #644 (line in Coconut source)
            _coconut_case_part_12 = _coconut_sentinel  #644 (line in Coconut source)
            return action._replace(  #644 (line in Coconut source)
                rqtypes=allMime([_coconut_case_part_12.contentType,]))  #645 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_A.BasicAuth, _coconut.typing.cast(_A.BasicAuth, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #647 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_7):  #651 (line in Coconut source)
            _coconut_case_part_13 = _coconut_sentinel  #647 (line in Coconut source)
            return _adding(action, authInfo=[_described(  #651 (line in Coconut source)
                _coconut_case_part_13,  #652 (line in Coconut source)
                options,  #653 (line in Coconut source)
                DocAuthentication(  #654 (line in Coconut source)
                    f"HTTP basic authentication, for {_coconut_case_part_13.realm}.", "A name and a password")),])  #655 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_A.AuthProtect, _coconut.typing.cast(_A.AuthProtect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #658 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_8):  #662 (line in Coconut source)
            _coconut_case_part_14 = _coconut_sentinel  #658 (line in Coconut source)
            return _adding(action, authInfo=[_described(  #662 (line in Coconut source)
                _coconut_case_part_14,  #663 (line in Coconut source)
                options,  #664 (line in Coconut source)
                DocAuthentication(  #665 (line in Coconut source)
                    f"Authentication is by {_coconut_case_part_14.tag}.", "Whatever proves who you are")),])  #666 (line in Coconut source)
        return action  #669 (line in Coconut source)


else:  #614 (line in Coconut source)
    @_coconut_tco  #614 (line in Coconut source)
    @_coconut_match_params('0 part, action, options', {"part": 'T.Any', "action": 'Action', "options": 'DocOptions', "return": 'Action'})  #614 (line in Coconut source)
    def _about_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #614 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #614 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #614 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #614 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #614 (line in Coconut source)
        if not _coconut_match_check_5:  #616 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #616 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.HeaderOf):  #616 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_args[0]  #616 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #616 (line in Coconut source)
                    if not _coconut_match_kwargs:  #616 (line in Coconut source)
                        _coconut_match_check_5 = True  #616 (line in Coconut source)
            if _coconut_match_check_5:  #616 (line in Coconut source)
                part = _coconut_match_set_name_part  #616 (line in Coconut source)
                action = _coconut_match_set_name_action  #616 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(  #616 (line in Coconut source)
                    action, headers=[_sample_header(part),])  #617 (line in Coconut source)

        if not _coconut_match_check_5:  #619 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #619 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #619 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #619 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #619 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #619 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, _A.QueryParamOf):  #619 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_28  #619 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_29  #619 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_30  #619 (line in Coconut source)
                    if not _coconut_match_kwargs:  #619 (line in Coconut source)
                        _coconut_match_check_5 = True  #619 (line in Coconut source)
            if _coconut_match_check_5:  #619 (line in Coconut source)
                part = _coconut_match_set_name_part  #619 (line in Coconut source)
                action = _coconut_match_set_name_action  #619 (line in Coconut source)
                options = _coconut_match_set_name_options  #619 (line in Coconut source)

                return _coconut_tail_call_of(_with_param)(  #619 (line in Coconut source)
                    part,  #620 (line in Coconut source)
                    action,  #621 (line in Coconut source)
                    options,  #622 (line in Coconut source)
                    DocQueryParam(part.paramName, [], _type_name(part.paramType), Normal()))  #623 (line in Coconut source)

        if not _coconut_match_check_5:  #625 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #625 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #625 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #625 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #625 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #625 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, _A.QueryParams):  #625 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_31  #625 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_32  #625 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_33  #625 (line in Coconut source)
                    if not _coconut_match_kwargs:  #625 (line in Coconut source)
                        _coconut_match_check_5 = True  #625 (line in Coconut source)
            if _coconut_match_check_5:  #625 (line in Coconut source)
                part = _coconut_match_set_name_part  #625 (line in Coconut source)
                action = _coconut_match_set_name_action  #625 (line in Coconut source)
                options = _coconut_match_set_name_options  #625 (line in Coconut source)

                return _coconut_tail_call_of(_with_param)(  #625 (line in Coconut source)
                    part,  #626 (line in Coconut source)
                    action,  #627 (line in Coconut source)
                    options,  #628 (line in Coconut source)
                    DocQueryParam(part.paramName, [], _type_name(part.paramType), List()))  #629 (line in Coconut source)

        if not _coconut_match_check_5:  #631 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #631 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #631 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #631 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #631 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #631 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, _A.QueryFlag):  #631 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_34  #631 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_35  #631 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_36  #631 (line in Coconut source)
                    if not _coconut_match_kwargs:  #631 (line in Coconut source)
                        _coconut_match_check_5 = True  #631 (line in Coconut source)
            if _coconut_match_check_5:  #631 (line in Coconut source)
                part = _coconut_match_set_name_part  #631 (line in Coconut source)
                action = _coconut_match_set_name_action  #631 (line in Coconut source)
                options = _coconut_match_set_name_options  #631 (line in Coconut source)

                return _coconut_tail_call_of(_with_param)(  #631 (line in Coconut source)
                    part, action, options, DocQueryParam(part.paramName, [], "", Flag()))  #632 (line in Coconut source)

        if not _coconut_match_check_5:  #634 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #634 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #634 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #634 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #634 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #634 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_37, _A.Fragment):  #634 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_37  #634 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_38  #634 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_39  #634 (line in Coconut source)
                    if not _coconut_match_kwargs:  #634 (line in Coconut source)
                        _coconut_match_check_5 = True  #634 (line in Coconut source)
            if _coconut_match_check_5:  #634 (line in Coconut source)
                part = _coconut_match_set_name_part  #634 (line in Coconut source)
                action = _coconut_match_set_name_action  #634 (line in Coconut source)
                options = _coconut_match_set_name_options  #634 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(fragment=Just(  #634 (line in Coconut source)
                    _described(part, options, DocFragment("fragment", _type_name(part.fragmentType)))))  #635 (line in Coconut source)

        if not _coconut_match_check_5:  #637 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #637 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #637 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (_A.Summary, _A.Description)):  #637 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_args[0]  #637 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #637 (line in Coconut source)
                    if not _coconut_match_kwargs:  #637 (line in Coconut source)
                        _coconut_match_check_5 = True  #637 (line in Coconut source)
            if _coconut_match_check_5:  #637 (line in Coconut source)
                part = _coconut_match_set_name_part  #637 (line in Coconut source)
                action = _coconut_match_set_name_action  #637 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(  #637 (line in Coconut source)
                    action, notes=[DocNote(part.description, []),])  #638 (line in Coconut source)

        if not _coconut_match_check_5:  #640 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #640 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #640 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #640 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #640 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #640 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_40, _A.ReqBodyOf):  #640 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_40  #640 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_41  #640 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_42  #640 (line in Coconut source)
                    if not _coconut_match_kwargs:  #640 (line in Coconut source)
                        _coconut_match_check_5 = True  #640 (line in Coconut source)
            if _coconut_match_check_5:  #640 (line in Coconut source)
                part = _coconut_match_set_name_part  #640 (line in Coconut source)
                action = _coconut_match_set_name_action  #640 (line in Coconut source)
                options = _coconut_match_set_name_options  #640 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(  #640 (line in Coconut source)
                    rqtypes=allMime(part.contentTypes),  #641 (line in Coconut source)
                    rqbody=sampleByteStrings(part.contentTypes, part.bodyType)[:options.maxSamples])  #642 (line in Coconut source)

        if not _coconut_match_check_5:  #644 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #644 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #644 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.StreamBody):  #644 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_args[0]  #644 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #644 (line in Coconut source)
                    if not _coconut_match_kwargs:  #644 (line in Coconut source)
                        _coconut_match_check_5 = True  #644 (line in Coconut source)
            if _coconut_match_check_5:  #644 (line in Coconut source)
                part = _coconut_match_set_name_part  #644 (line in Coconut source)
                action = _coconut_match_set_name_action  #644 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(  #644 (line in Coconut source)
                    rqtypes=allMime([part.contentType,]))  #645 (line in Coconut source)

        if not _coconut_match_check_5:  #647 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #647 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #647 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #647 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #647 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #647 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_43, _A.BasicAuth):  #647 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_43  #647 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_44  #647 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_45  #647 (line in Coconut source)
                    if not _coconut_match_kwargs:  #647 (line in Coconut source)
                        _coconut_match_check_5 = True  #647 (line in Coconut source)
            if _coconut_match_check_5:  #647 (line in Coconut source)
                part = _coconut_match_set_name_part  #647 (line in Coconut source)
                action = _coconut_match_set_name_action  #647 (line in Coconut source)
                options = _coconut_match_set_name_options  #647 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(action, authInfo=[_described(  #651 (line in Coconut source)
                    part,  #652 (line in Coconut source)
                    options,  #653 (line in Coconut source)
                    DocAuthentication(  #654 (line in Coconut source)
                        f"HTTP basic authentication, for {part.realm}.", "A name and a password")),])  #655 (line in Coconut source)

        if not _coconut_match_check_5:  #658 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #658 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #658 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #658 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #658 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #658 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, _A.AuthProtect):  #658 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_46  #658 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_47  #658 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_48  #658 (line in Coconut source)
                    if not _coconut_match_kwargs:  #658 (line in Coconut source)
                        _coconut_match_check_5 = True  #658 (line in Coconut source)
            if _coconut_match_check_5:  #658 (line in Coconut source)
                part = _coconut_match_set_name_part  #658 (line in Coconut source)
                action = _coconut_match_set_name_action  #658 (line in Coconut source)
                options = _coconut_match_set_name_options  #658 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(action, authInfo=[_described(  #662 (line in Coconut source)
                    part,  #663 (line in Coconut source)
                    options,  #664 (line in Coconut source)
                    DocAuthentication(  #665 (line in Coconut source)
                        f"Authentication is by {part.tag}.", "Whatever proves who you are")),])  #666 (line in Coconut source)

        if not _coconut_match_check_5:  #669 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #669 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("action" not in _coconut_match_kwargs):  #669 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[1]  #669 (line in Coconut source)
                if not _coconut_match_kwargs:  #669 (line in Coconut source)
                    _coconut_match_check_5 = True  #669 (line in Coconut source)
            if _coconut_match_check_5:  #669 (line in Coconut source)
                action = _coconut_match_set_name_action  #669 (line in Coconut source)

                return action  #669 (line in Coconut source)



        if _coconut_match_check_5 is False:  #614 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _about_part', _coconut_match_args, _coconut_match_kwargs)  #614 (line in Coconut source)




@_coconut_tco  #672 (line in Coconut source)
def _with_param(  #672 (line in Coconut source)
    part: T.Any,  #673 (line in Coconut source)
    action: Action,  #674 (line in Coconut source)
    options: DocOptions,  #675 (line in Coconut source)
    default: DocQueryParam  #676 (line in Coconut source)
    ) -> Action:  #677 (line in Coconut source)
    return _coconut_tail_call_of(_adding)(action, params=[_described(part, options, default),])  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_param)  #672 (line in Coconut source)


if TYPE_CHECKING:  #681 (line in Coconut source)
    @_coconut_tco  #681 (line in Coconut source)
    def _finished(end: T.Any, action: Action, options: DocOptions) -> Action:  #681 (line in Coconut source)

        _coconut_case_instance_9 = _coconut.instance_of(_A.Verb, _coconut.typing.cast(_A.Verb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #683 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_9):  #683 (line in Coconut source)
            _coconut_case_end_0 = end  #683 (line in Coconut source)
            return _with_result(_coconut_case_end_0.status, _coconut_case_end_0.contentTypes, _coconut_case_end_0.result, action, options)  #684 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(_A.NoContentVerb, _coconut.typing.cast(_A.NoContentVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #685 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_10):  #686 (line in Coconut source)
            _coconut_case_end_1 = end  #686 (line in Coconut source)
            return action._replace(response=Response(204))  #689 (line in Coconut source)
        # (Haskell's doesn't have these yet: the first result is the response, and there are notes on any others)
        _coconut_case_instance_11 = _coconut.instance_of(_A.UVerb, _coconut.typing.cast(_A.UVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #691 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_11):  #691 (line in Coconut source)
            _coconut_case_end_2 = end  #691 (line in Coconut source)
            (status, result), *others = _coconut_case_end_2.results.items()  #692 (line in Coconut source)
            return _adding(  #693 (line in Coconut source)
                _with_result(status, _coconut_case_end_2.contentTypes, result, action, options),  #694 (line in Coconut source)
                notes=[  #695 (line in Coconut source)
                    DocNote(f"Status code {code}", _examples(_coconut_case_end_2.contentTypes, tp, options))  #696 (line in Coconut source)
                    for code, tp in others])  #697 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(_A.StreamOf, _coconut.typing.cast(_A.StreamOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #700 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_12):  #704 (line in Coconut source)
            _coconut_case_end_3 = end  #704 (line in Coconut source)
            return action._replace(response=action.response._replace(  #704 (line in Coconut source)
                respStatus=_coconut_case_end_3.status, respTypes=allMime([_coconut_case_end_3.contentType,])))  #705 (line in Coconut source)
        return action  #707 (line in Coconut source)


else:  #681 (line in Coconut source)
    @_coconut_tco  #681 (line in Coconut source)
    @_coconut_match_params('0 end, action, options', {"end": 'T.Any', "action": 'Action', "options": 'DocOptions', "return": 'Action'})  #681 (line in Coconut source)
    def _finished(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #681 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #681 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #681 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #681 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #681 (line in Coconut source)
        if not _coconut_match_check_6:  #683 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #683 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #683 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #683 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #683 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #683 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, _A.Verb):  #683 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_49  #683 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_50  #683 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_51  #683 (line in Coconut source)
                    if not _coconut_match_kwargs:  #683 (line in Coconut source)
                        _coconut_match_check_6 = True  #683 (line in Coconut source)
            if _coconut_match_check_6:  #683 (line in Coconut source)
                end = _coconut_match_set_name_end  #683 (line in Coconut source)
                action = _coconut_match_set_name_action  #683 (line in Coconut source)
                options = _coconut_match_set_name_options  #683 (line in Coconut source)

                return _coconut_tail_call_of(_with_result)(end.status, end.contentTypes, end.result, action, options)  #684 (line in Coconut source)

        if not _coconut_match_check_6:  #685 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #685 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("end" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #685 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.NoContentVerb):  #685 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #685 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #685 (line in Coconut source)
                    if not _coconut_match_kwargs:  #685 (line in Coconut source)
                        _coconut_match_check_6 = True  #685 (line in Coconut source)
            if _coconut_match_check_6:  #685 (line in Coconut source)
                end = _coconut_match_set_name_end  #685 (line in Coconut source)
                action = _coconut_match_set_name_action  #685 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(response=Response(204))  #689 (line in Coconut source)


        if not _coconut_match_check_6:  #691 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #691 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #691 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #691 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #691 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #691 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_52, _A.UVerb):  #691 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_52  #691 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_53  #691 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_54  #691 (line in Coconut source)
                    if not _coconut_match_kwargs:  #691 (line in Coconut source)
                        _coconut_match_check_6 = True  #691 (line in Coconut source)
            if _coconut_match_check_6:  #691 (line in Coconut source)
                end = _coconut_match_set_name_end  #691 (line in Coconut source)
                action = _coconut_match_set_name_action  #691 (line in Coconut source)
                options = _coconut_match_set_name_options  #691 (line in Coconut source)

                (status, result), *others = end.results.items()  #692 (line in Coconut source)
                return _coconut_tail_call_of(_adding)(  #693 (line in Coconut source)
                    _with_result(status, end.contentTypes, result, action, options),  #694 (line in Coconut source)
                    notes=[  #695 (line in Coconut source)
                        DocNote(f"Status code {code}", _examples(end.contentTypes, tp, options))  #696 (line in Coconut source)
                        for code, tp in others])  #697 (line in Coconut source)

        if not _coconut_match_check_6:  #700 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #700 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("end" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #700 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.StreamOf):  #700 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #700 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #700 (line in Coconut source)
                    if not _coconut_match_kwargs:  #700 (line in Coconut source)
                        _coconut_match_check_6 = True  #700 (line in Coconut source)
            if _coconut_match_check_6:  #700 (line in Coconut source)
                end = _coconut_match_set_name_end  #700 (line in Coconut source)
                action = _coconut_match_set_name_action  #700 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(response=action.response._replace(  #704 (line in Coconut source)
                    respStatus=end.status, respTypes=allMime([end.contentType,])))  #705 (line in Coconut source)

        if not _coconut_match_check_6:  #707 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #707 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("action" not in _coconut_match_kwargs):  #707 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[1]  #707 (line in Coconut source)
                if not _coconut_match_kwargs:  #707 (line in Coconut source)
                    _coconut_match_check_6 = True  #707 (line in Coconut source)
            if _coconut_match_check_6:  #707 (line in Coconut source)
                action = _coconut_match_set_name_action  #707 (line in Coconut source)

                return action  #707 (line in Coconut source)



        if _coconut_match_check_6 is False:  #681 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished', _coconut_match_args, _coconut_match_kwargs)  #681 (line in Coconut source)




@_coconut_tco  #710 (line in Coconut source)
def _with_result(  #710 (line in Coconut source)
    status: int,  #711 (line in Coconut source)
    ctypes: ContentTypes,  #712 (line in Coconut source)
    result: T.Any,  #713 (line in Coconut source)
    action: Action,  #714 (line in Coconut source)
    options: DocOptions  #715 (line in Coconut source)
    ) -> Action:  #716 (line in Coconut source)
    return _coconut_tail_call_of(action._replace)(response=action.response._replace(  #716 (line in Coconut source)
        respStatus=status,  #717 (line in Coconut source)
        respTypes=allMime(ctypes),  #718 (line in Coconut source)
        respBody=sampleByteStrings(ctypes, _body_type(result))[:options.maxSamples],  #719 (line in Coconut source)
        respHeaders=[  #720 (line in Coconut source)
            _sample_header(header) for header in result.headers  #721 (line in Coconut source)
        ] if (isinstance)(result, HeadersOf) else []))  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_result)  #710 (line in Coconut source)


def _body_type(result: T.Any) -> T.Any:  #726 (line in Coconut source)
    return (result.result if (isinstance)(result, HeadersOf) else result)  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_type)  #726 (line in Coconut source)


def _examples(ctypes: ContentTypes, result: T.Any, options: DocOptions) -> _coconut.typing.Sequence[str]:  #731 (line in Coconut source)
    return ["\n".join(  #732 (line in Coconut source)
            _format_bodies(  #733 (line in Coconut source)
                FirstContentType(),  #734 (line in Coconut source)
                sampleByteStrings(ctypes, _body_type(result))[:options.maxSamples])  #735 (line in Coconut source)
        ).rstrip(),]  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_examples)  #731 (line in Coconut source)


class PrettyJSON(JSON):  #741 (line in Coconut source)
    """
    data PrettyJSON
    -- JSON on several lines
    """  #745 (line in Coconut source)

    @staticmethod  #747 (line in Coconut source)
    @_coconut_tco  #748 (line in Coconut source)
    def mimeRender(x: T.Any) -> bytes:  #748 (line in Coconut source)
        return _coconut_tail_call_of(encodePretty)(x)  #748 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #748 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #748 (line in Coconut source)

@_coconut_tco  #751 (line in Coconut source)
def pretty(api: Api[T.Any, T.Any]) -> Api[T.Any, T.Any]:  #751 (line in Coconut source)
    """
    pretty :: Proxy api -> Proxy (Pretty api)
    -- the same API, whose JSON is easier to read: markdown(docs(pretty(api)))
    """  #755 (line in Coconut source)
    return _coconut_tail_call_of(Several)(tuple(  #756 (line in Coconut source)
        (Under(tuple(map(_pretty_part, route.parts)), _pretty_part(route.endpoint))  #757 (line in Coconut source)
        for route in routesOf(api))))  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretty)  #751 (line in Coconut source)


@_coconut_tco  #762 (line in Coconut source)
def _pretty_part(part: T.Any) -> T.Any:  #762 (line in Coconut source)
    if ((isinstance)(part, (_A.ReqBodyOf, _A.Verb, _A.UVerb))):  #764 (line in Coconut source)
        return _coconut_tail_call_of(part._replace)(contentTypes=[PrettyJSON if ctype is JSON else ctype for ctype in part.contentTypes])  #763 (line in Coconut source)
    return part  #765 (line in Coconut source)


# Markdown:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pretty_part)  #762 (line in Coconut source)


@deriving(Ord, Read, Enum, Bounded)  #771 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ShowContentTypes'))  #772 (line in Coconut source)
class _coconut_union_ShowContentTypes(_coconut.union_base):  #772 (line in Coconut source)
    """
    data ShowContentTypes = AllContentTypes | FirstContentType
    -- whether to say every content type that an example is the same in
    """  #776 (line in Coconut source)
    __slots__ = ()  #772 (line in Coconut source)
    if TYPE_CHECKING:  #772 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AllContentTypes], _coconut.typing.Type[FirstContentType]], ...]]'  #772 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ShowContentTypes]]'  #772 (line in Coconut source)
    else:  #772 (line in Coconut source)
        _coconut_union_variants = ('AllContentTypes', 'FirstContentType')  #772 (line in Coconut source)
class AllContentTypes(_coconut_union_ShowContentTypes, _coconut.collections.namedtuple("AllContentTypes", ()), _coconut.union_variant):  #777 (line in Coconut source)
    __slots__ = ()  #777 (line in Coconut source)
    _coconut_is_data = True  #777 (line in Coconut source)
    __match_args__ = ()  #777 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #777 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #777 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #777 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #777 (line in Coconut source)
    def __eq__(self, other):  #777 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #777 (line in Coconut source)
    def __hash__(self):  #777 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #777 (line in Coconut source)
    if not TYPE_CHECKING:  #777 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #777 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #777 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #777 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #777 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #777 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #777 (line in Coconut source)

class FirstContentType(_coconut_union_ShowContentTypes, _coconut.collections.namedtuple("FirstContentType", ()), _coconut.union_variant):  #778 (line in Coconut source)
    __slots__ = ()  #778 (line in Coconut source)
    _coconut_is_data = True  #778 (line in Coconut source)
    __match_args__ = ()  #778 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #778 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #778 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #778 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #778 (line in Coconut source)
    def __eq__(self, other):  #778 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #778 (line in Coconut source)
    def __hash__(self):  #778 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #778 (line in Coconut source)
    if not TYPE_CHECKING:  #778 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #778 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #778 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #778 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #778 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #778 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #778 (line in Coconut source)



if TYPE_CHECKING:  #772 (line in Coconut source)
    ShowContentTypes: _coconut.typing.TypeAlias = AllContentTypes | FirstContentType  #772 (line in Coconut source)
else:  #772 (line in Coconut source)
    _coconut_union_ShowContentTypes.__union_variants__ = (AllContentTypes, FirstContentType)  #772 (line in Coconut source)
    _coconut_union_ShowContentTypes.__union__ = _coconut_union_ShowContentTypes  #772 (line in Coconut source)
    ShowContentTypes = _coconut_union_ShowContentTypes  #772 (line in Coconut source)

class RenderingOptions(_coconut.NamedTuple("RenderingOptions", [("requestExamples", 'ShowContentTypes'), ("responseExamples", 'ShowContentTypes'), ("notesHeading", 'Maybe[str]'), ("renderCurlBasePath", 'Maybe[str]')])):  #781 (line in Coconut source)
    """
    data RenderingOptions = RenderingOptions {_requestExamples :: ShowContentTypes, _responseExamples :: ShowContentTypes, _notesHeading :: Maybe String, _renderCurlBasePath :: Maybe String}
    -- with a renderCurlBasePath, such as Just("http://localhost:8080"), there are
    --  commands to try
    """  #791 (line in Coconut source)


    #: defRenderingOptions :: RenderingOptions
    __slots__ = ()  #781 (line in Coconut source)
    _coconut_is_data = True  #781 (line in Coconut source)
    __match_args__ = ('requestExamples', 'responseExamples', 'notesHeading', 'renderCurlBasePath')  #781 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #781 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #781 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #781 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #781 (line in Coconut source)
    def __eq__(self, other):  #781 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #781 (line in Coconut source)
    def __hash__(self):  #781 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #781 (line in Coconut source)
    if not TYPE_CHECKING:  #781 (line in Coconut source)
        requestExamples: ShowContentTypes  #781 (line in Coconut source)
        responseExamples: ShowContentTypes  #781 (line in Coconut source)
        notesHeading: Maybe[str]  #781 (line in Coconut source)
        renderCurlBasePath: Maybe[str]  #781 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #781 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #781 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #781 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #781 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #781 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requestExamples, responseExamples, notesHeading, renderCurlBasePath,) = _coconut.data_field_getters(4)  #781 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #781 (line in Coconut source)
    def __new__(cls,  #781 (line in Coconut source)
        requestExamples: ShowContentTypes=AllContentTypes(),  #782 (line in Coconut source)
        responseExamples: ShowContentTypes=AllContentTypes(),  #783 (line in Coconut source)
        notesHeading: Maybe[str]=nothing,  #784 (line in Coconut source)
        renderCurlBasePath: Maybe[str]=nothing):  #785 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (requestExamples, responseExamples, notesHeading, renderCurlBasePath))  #781 (line in Coconut source)
    if not TYPE_CHECKING:  #781 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #781 (line in Coconut source)
        _field_defaults = {"requestExamples": __new__.__defaults__[0], "responseExamples": __new__.__defaults__[1], "notesHeading": __new__.__defaults__[2], "renderCurlBasePath": __new__.__defaults__[3]}  #781 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requestExamples', 'responseExamples', 'notesHeading', 'renderCurlBasePath'))  #781 (line in Coconut source)

defRenderingOptions: RenderingOptions = RenderingOptions()  #795 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #795 (line in Coconut source)


@_coconut_tco  #798 (line in Coconut source)
def markdown(api: API) -> str:  #798 (line in Coconut source)
    """
    markdown :: API -> String
    """  #801 (line in Coconut source)
    return _coconut_tail_call_of(markdownWith)(defRenderingOptions, api)  #802 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(markdown)  #798 (line in Coconut source)


def markdownWith(options: RenderingOptions, api: API) -> str:  #805 (line in Coconut source)
    """
    markdownWith :: RenderingOptions -> API -> String
    """  #808 (line in Coconut source)
    return "".join((line + "\n" for line in (*(  #809 (line in Coconut source)
            line  #811 (line in Coconut source)
            for intro in api.apiIntros  #812 (line in Coconut source)
            for line in _section("## " + intro.introTitle, _paragraphs(intro.introBody))), *(  #813 (line in Coconut source)
            line  #816 (line in Coconut source)
            for endpoint, action in sorted(api.apiEndpoints.items(), key=_coconut.operator.itemgetter((0)))  #817 (line in Coconut source)
            for line in _endpoint(options, endpoint, action)))))  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(markdownWith)  #805 (line in Coconut source)


def _section(title: str, lines: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #823 (line in Coconut source)
    return [title, "", *lines, ""]  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_section)  #823 (line in Coconut source)


@_coconut_tco  #826 (line in Coconut source)
def _section_of(title: str, lines: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #826 (line in Coconut source)
    """A section, if there's anything in it."""  #827 (line in Coconut source)
    if lines:  #828 (line in Coconut source)
        return _coconut_tail_call_of(_section)(title, lines)  #828 (line in Coconut source)
    return []  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_section_of)  #826 (line in Coconut source)


@_coconut_tco  #831 (line in Coconut source)
def _paragraphs(paragraphs: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #831 (line in Coconut source)
    if paragraphs:  #832 (line in Coconut source)
        return _coconut_tail_call_of("\n\n".join(paragraphs).split)("\n")  #832 (line in Coconut source)
    return []  #832 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraphs)  #831 (line in Coconut source)


def _endpoint(options: RenderingOptions, endpoint: Endpoint, action: Action) -> _coconut.typing.Sequence[str]:  #836 (line in Coconut source)
    _coconut_where_verb_0 = endpoint.method.decode()  #862 (line in Coconut source)


    return [f"## {_coconut_where_verb_0} {showPath(endpoint.path)}",  #837 (line in Coconut source)
        "",  #838 (line in Coconut source)
        *_notes(options, action.notes),  #839 (line in Coconut source)
        *_auth(action.authInfo),  #840 (line in Coconut source)
        *_section_of(  #841 (line in Coconut source)
            "### Captures:",  #842 (line in Coconut source)
            [f"- *{cap.capSymbol}*: {cap.capDesc}" for cap in action.captures]),  #843 (line in Coconut source)
        *_section_of("### Headers:", [  #845 (line in Coconut source)
            f"- This endpoint is sensitive to the value of the **{name.original.decode()}** HTTP header."  #846 (line in Coconut source)
            for name, _ in action.headers]),  #847 (line in Coconut source)
        *_section_of(  #849 (line in Coconut source)
            f"### {_coconut_where_verb_0} Parameters:",  #850 (line in Coconut source)
            [line for param in action.params for line in _param(_coconut_where_verb_0, param)]),  #851 (line in Coconut source)
        *maybe([],  #853 (line in Coconut source)
            lambda frag: _section("### Fragment:", [f"- *{frag.fragSymbol}*: {frag.fragDesc}",]),  #855 (line in Coconut source)
            action.fragment),  #856 (line in Coconut source)
        *_request(options, action),  #858 (line in Coconut source)
        *_response(options, action.response),  #859 (line in Coconut source)
        *maybe([], lambda base: _curl(base, endpoint, action), options.renderCurlBasePath)]  #860 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_endpoint)  #836 (line in Coconut source)


@_coconut_tco  #865 (line in Coconut source)
def _notes(options: RenderingOptions, notes: _coconut.typing.Sequence[DocNote]) -> _coconut.typing.Sequence[str]:  #865 (line in Coconut source)
    _coconut_where_lines_0 = lambda level: [  #870 (line in Coconut source)
        line  #871 (line in Coconut source)
        for note in notes  #872 (line in Coconut source)
        for line in _section(f"{level} {note.noteTitle}", _paragraphs(note.noteBody))]  #873 (line in Coconut source)


    return _coconut_tail_call_of(maybe)(  #865 (line in Coconut source)
        _coconut_where_lines_0("###"),  #866 (line in Coconut source)
        lambda heading: [f"### {heading}", "", *_coconut_where_lines_0("####")] if notes else [],  #867 (line in Coconut source)
        options.notesHeading)  #868 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_notes)  #865 (line in Coconut source)


def _auth(infos: _coconut.typing.Sequence[DocAuthentication]) -> _coconut.typing.Sequence[str]:  #877 (line in Coconut source)
    return [*_section("### Authentication", [info.authIntro for info in infos]),  #878 (line in Coconut source)
        "Clients must supply the following data",  #879 (line in Coconut source)
        "",  #880 (line in Coconut source)
        *(info.authDataRequired for info in infos),  #881 (line in Coconut source)
        ""  #882 (line in Coconut source)
        ] if infos else []  #883 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_auth)  #877 (line in Coconut source)


def _param(verb: str, param: DocQueryParam) -> _coconut.typing.Sequence[str]:  #886 (line in Coconut source)
    return [f"- {param.paramName}", *(  #887 (line in Coconut source)
            [f"     - **Values**: *{', '.join(param.paramValues)}*",]  #889 (line in Coconut source)
            if param.paramValues  #890 (line in Coconut source)
            else []),  #891 (line in Coconut source)
        f"     - **Description**: {param.paramDesc}", *([  #893 (line in Coconut source)
            f"     - This parameter is a **list**. All {verb} parameters with the name {param.paramName}[]"  #895 (line in Coconut source)
            + " will forward their values in a list to the handler.",  #896 (line in Coconut source)
        ] if param.paramKind == List() else []), *([  #897 (line in Coconut source)
            "     - This parameter is a **flag**. This means no value is expected to be associated to this parameter.",  #899 (line in Coconut source)
        ] if param.paramKind == Flag() else []),  #900 (line in Coconut source)
        ""]  #901 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param)  #886 (line in Coconut source)


def _request(options: RenderingOptions, action: Action) -> _coconut.typing.Sequence[str]:  #905 (line in Coconut source)
    return ["### Request:",  #906 (line in Coconut source)
        "",  #907 (line in Coconut source)
        *_format_types(action.rqtypes),  #908 (line in Coconut source)
        *_format_bodies(options.requestExamples, action.rqbody)  #909 (line in Coconut source)
        ] if action.rqtypes or action.rqbody else []  #910 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request)  #905 (line in Coconut source)


def _response(options: RenderingOptions, res: Response) -> _coconut.typing.Sequence[str]:  #913 (line in Coconut source)
    return ["### Response:",  #914 (line in Coconut source)
        "",  #915 (line in Coconut source)
        f"- Status code {res.respStatus}",  #916 (line in Coconut source)
        fr"- Headers: {show([(name.original.decode(), given.decode()) for name, given in res.respHeaders])}",  #917 (line in Coconut source)
        "",  #918 (line in Coconut source)
        *_format_types(res.respTypes),  #919 (line in Coconut source)
        *_format_body_of(options, res.respBody)]  #920 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_response)  #913 (line in Coconut source)


if TYPE_CHECKING:  #924 (line in Coconut source)
    @_coconut_tco  #924 (line in Coconut source)
    def _format_body_of(options: RenderingOptions, bodies: _coconut.typing.Sequence[_Body]) -> _coconut.typing.Sequence[str]:  #924 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((bodies,)))  #926 (line in Coconut source)
        if _coconut.isinstance(bodies, _coconut.abc.Sequence) and not _coconut.isinstance(bodies, (_coconut.str, _coconut.bytes)) and _coconut.len(bodies) == 0:  #926 (line in Coconut source)
            return ["- No response body", ""]  #926 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bodies,)))  #927 (line in Coconut source)
        if _coconut.isinstance(bodies, _coconut.abc.Sequence) and not _coconut.isinstance(bodies, (_coconut.str, _coconut.bytes)) and _coconut.len(bodies) == 1 and _coconut.bool():  #927 (line in Coconut source)
            _coconut_case_item_11 = bodies[0]  # pyright: ignore[reportGeneralTypeIssues]  #927 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #927 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 3  #927 (line in Coconut source)
            _coconut_case_item_12 = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #927 (line in Coconut source)
            assert _coconut_case_item_12 == ""  #927 (line in Coconut source)
            media = _coconut_case_item_11[1]  # pyright: ignore[reportGeneralTypeIssues]  #927 (line in Coconut source)
            body = _coconut_case_item_11[2]  # pyright: ignore[reportGeneralTypeIssues]  #927 (line in Coconut source)
            return ["- Response body as below.", *_contents(media, body)]  #927 (line in Coconut source)
        return _format_bodies(options.responseExamples, bodies)  #928 (line in Coconut source)


else:  #924 (line in Coconut source)
    @_coconut_tco  #924 (line in Coconut source)
    @_coconut_match_params('0 options, bodies', {"options": 'RenderingOptions', "bodies": '_coconut.typing.Sequence[_Body]', "return": '_coconut.typing.Sequence[str]'})  #924 (line in Coconut source)
    def _format_body_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #924 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #924 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #924 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #924 (line in Coconut source)
        if not _coconut_match_check_7:  #926 (line in Coconut source)
            if _coconut_match_args_len == 2:  #926 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1]  #926 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_55) == 0):  #926 (line in Coconut source)
                    if not _coconut_match_kwargs:  #926 (line in Coconut source)
                        _coconut_match_check_7 = True  #926 (line in Coconut source)
            if _coconut_match_check_7:  #926 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #926 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #926 (line in Coconut source)

                return ["- No response body", ""]  #926 (line in Coconut source)

        if not _coconut_match_check_7:  #927 (line in Coconut source)
            if _coconut_match_args_len == 2:  #927 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1]  #927 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list) or _coconut.isinstance(_coconut_match_temp_56, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_56) == 1):  #927 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_56[0]  #927 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_57) == 3) and (_coconut_match_temp_57[0] == ""):  #927 (line in Coconut source)
                        _coconut_match_set_name_media = _coconut_match_temp_57[1]  #927 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_57[2]  #927 (line in Coconut source)
                        if not _coconut_match_kwargs:  #927 (line in Coconut source)
                            _coconut_match_check_7 = True  #927 (line in Coconut source)
            if _coconut_match_check_7:  #927 (line in Coconut source)
                media = _coconut_match_set_name_media  #927 (line in Coconut source)
                body = _coconut_match_set_name_body  #927 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_56, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #927 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [("", media, body)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #927 (line in Coconut source)

                return ["- Response body as below.", *_contents(media, body)]  #927 (line in Coconut source)

        if not _coconut_match_check_7:  #928 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bodies" in _coconut_match_kwargs)):  #928 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #928 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bodies")  #928 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_58  #928 (line in Coconut source)
                _coconut_match_set_name_bodies = _coconut_match_temp_59  #928 (line in Coconut source)
                if not _coconut_match_kwargs:  #928 (line in Coconut source)
                    _coconut_match_check_7 = True  #928 (line in Coconut source)
            if _coconut_match_check_7:  #928 (line in Coconut source)
                options = _coconut_match_set_name_options  #928 (line in Coconut source)
                bodies = _coconut_match_set_name_bodies  #928 (line in Coconut source)

                return _coconut_tail_call_of(_format_bodies)(options.responseExamples, bodies)  #928 (line in Coconut source)



        if _coconut_match_check_7 is False:  #924 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_body_of', _coconut_match_args, _coconut_match_kwargs)  #924 (line in Coconut source)




@_coconut_tco  #931 (line in Coconut source)
def _shown_media(media: MediaType) -> str:  #931 (line in Coconut source)
    return _coconut_tail_call_of(renderHeader(media).decode)()  #931 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_media)  #931 (line in Coconut source)


@_coconut_tco  #934 (line in Coconut source)
def _format_types(types: _coconut.typing.Sequence[MediaType]) -> _coconut.typing.Sequence[str]:  #934 (line in Coconut source)
    if types:  #939 (line in Coconut source)
        return _coconut_tail_call_of(_section)(  #935 (line in Coconut source)
                "- Supported content types are:",  #936 (line in Coconut source)
                [f"    - `{_shown_media(media)}`" for media in types])  #937 (line in Coconut source)
    return []  #939 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_types)  #934 (line in Coconut source)


def _format_bodies(shown: ShowContentTypes, bodies: _coconut.typing.Sequence[_Body]) -> _coconut.typing.Sequence[str]:  #944 (line in Coconut source)
    """Each example once, with all of the types that it's the same in."""  #945 (line in Coconut source)
    return [  #946 (line in Coconut source)
        line  #947 (line in Coconut source)
        for (about, body), medias in collectby(  #948 (line in Coconut source)
            lambda body: (body[0], body[2]), bodies, value_func=_coconut.operator.itemgetter((1))  #949 (line in Coconut source)
        ).items()  #950 (line in Coconut source)
        for line in (  #951 (line in Coconut source)
            "- {} ({}):".format(  #952 (line in Coconut source)
                about or "Example",  #953 (line in Coconut source)
                ", ".join((f"`{_shown_media(media)}`" for media in (  #954 (line in Coconut source)
                    medias if shown == AllContentTypes() else medias[:1])))),  #955 (line in Coconut source)
            *_contents(medias[0], body))]  #958 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_bodies)  #944 (line in Coconut source)


_LANGUAGES = frozendict({  #963 (line in Coconut source)
    "text/html": "html",  #964 (line in Coconut source)
    "application/xml": "xml",  #965 (line in Coconut source)
    "text/xml": "xml",  #966 (line in Coconut source)
    "application/json": "json",  #967 (line in Coconut source)
    "application/javascript": "javascript",  #968 (line in Coconut source)
    "text/css": "css"})  #969 (line in Coconut source)


def _contents(media: MediaType, body: bytes) -> _coconut.typing.Sequence[str]:  #973 (line in Coconut source)
    return ["",  #974 (line in Coconut source)
        "```" + _LANGUAGES.get(_shown_media(media).split(";")[0], ""),  #975 (line in Coconut source)
        body.decode("utf-8", "replace"),  #976 (line in Coconut source)
        "```",  #977 (line in Coconut source)
        ""]  #978 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #973 (line in Coconut source)


@_coconut_tco  #982 (line in Coconut source)
def _curl(  #982 (line in Coconut source)
    base: str,  #983 (line in Coconut source)
    endpoint: Endpoint,  #984 (line in Coconut source)
    action: Action) -> _coconut.typing.Sequence[str]:  #985 (line in Coconut source)
    return _coconut_tail_call_of(_section)("### Sample Request:", [  #986 (line in Coconut source)
        "```bash",  #987 (line in Coconut source)
        " \\\n".join([  #988 (line in Coconut source)
            f"curl -X{endpoint.method.decode()}", *(  #989 (line in Coconut source)
                f"  -H {_quoted(f'Content-Type: {_shown_media(media)}')}"  #991 (line in Coconut source)
                for _, media, _ in action.rqbody[:1]), *(  #992 (line in Coconut source)
                f"  -H {_quoted(f'{name.original.decode()}: {given.decode()}')}"  #995 (line in Coconut source)
                for name, given in action.headers),  #996 (line in Coconut source)
            *(f"  -d {_quoted(body.decode())}" for _, _, body in action.rqbody[:1]),  #998 (line in Coconut source)
            f"  {base}{showPath(endpoint.path)}"]),  #999 (line in Coconut source)
        "```"])  #1001 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_curl)  #982 (line in Coconut source)


def _quoted(s: str) -> str:  #1005 (line in Coconut source)
    return ('"' + "".join(("\\" + c if c in '"\\$`' else c for c in s)) + '"')  #1006 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #1005 (line in Coconut source)


__all__ = [  #1010 (line in Coconut source)
    "docsFor",  #1011 (line in Coconut source)
    "docs",  #1012 (line in Coconut source)
    "pretty",  #1013 (line in Coconut source)
    "PrettyJSON",  #1014 (line in Coconut source)
    "markdown",  #1015 (line in Coconut source)
    "markdownWith",  #1016 (line in Coconut source)
    "RenderingOptions",  #1017 (line in Coconut source)
    "defRenderingOptions",  #1018 (line in Coconut source)
    "ShowContentTypes",  #1019 (line in Coconut source)
    "AllContentTypes",  #1020 (line in Coconut source)
    "FirstContentType",  #1021 (line in Coconut source)
    "docsWith",  #1022 (line in Coconut source)
    "docsWithIntros",  #1023 (line in Coconut source)
    "docsWithOptions",  #1024 (line in Coconut source)
    "ExtraInfo",  #1025 (line in Coconut source)
    "extraInfo",  #1026 (line in Coconut source)
    "DocOptions",  #1027 (line in Coconut source)
    "defaultDocOptions",  #1028 (line in Coconut source)
    "Samples",  #1029 (line in Coconut source)
    "toSamples",  #1030 (line in Coconut source)
    "toSample",  #1031 (line in Coconut source)
    "noSamples",  #1032 (line in Coconut source)
    "singleSample",  #1033 (line in Coconut source)
    "samples",  #1034 (line in Coconut source)
    "sampleByteString",  #1035 (line in Coconut source)
    "sampleByteStrings",  #1036 (line in Coconut source)
    "Endpoint",  #1037 (line in Coconut source)
    "defEndpoint",  #1038 (line in Coconut source)
    "showPath",  #1039 (line in Coconut source)
    "API",  #1040 (line in Coconut source)
    "emptyAPI",  #1041 (line in Coconut source)
    "DocAuthentication",  #1042 (line in Coconut source)
    "DocCapture",  #1043 (line in Coconut source)
    "DocQueryParam",  #1044 (line in Coconut source)
    "ParamKind",  #1045 (line in Coconut source)
    "Normal",  #1046 (line in Coconut source)
    "List",  #1047 (line in Coconut source)
    "Flag",  #1048 (line in Coconut source)
    "DocFragment",  #1049 (line in Coconut source)
    "DocNote",  #1050 (line in Coconut source)
    "DocIntro",  #1051 (line in Coconut source)
    "Response",  #1052 (line in Coconut source)
    "combineResponse",  #1053 (line in Coconut source)
    "defResponse",  #1054 (line in Coconut source)
    "Action",  #1055 (line in Coconut source)
    "combineAction",  #1056 (line in Coconut source)
    "defAction",  #1057 (line in Coconut source)
    "single"]  #1058 (line in Coconut source)
