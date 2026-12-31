#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2641b554

# Compiled with Coconut version 3.4.0-post_dev117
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
    _coconut_header_info = ('3.4.0-post_dev117', '39', True)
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
    return "".join(("/" + name for name in path)) or "/"  #73 (line in Coconut source)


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
        if (defines)(_coconut_case_origin_0, "__toSamples__"):  #324 (line in Coconut source)
            return method(_coconut_case_origin_0, "__toSamples__")(*args)  #325 (line in Coconut source)
        if origin is None:  #326 (line in Coconut source)
            return singleSample(None)  #326 (line in Coconut source)
        _coconut_case_item_1 = origin  #327 (line in Coconut source)
        if _coconut.bool():  #327 (line in Coconut source)
            return singleSample(None)  #327 (line in Coconut source)
        _coconut_case_item_2 = origin  #328 (line in Coconut source)
        if _coconut.bool():  #328 (line in Coconut source)
            return samples([LT(), EQ(), GT()])  #328 (line in Coconut source)
        if _coconut.bool():  #329 (line in Coconut source)
            return [found for arg in args for found in inside(arg)]  #329 (line in Coconut source)
        _coconut_case_item_3 = origin  #330 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #330 (line in Coconut source)
        _coconut_case_item_4 = args  #330 (line in Coconut source)
        if _coconut.bool():  #330 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #330 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #330 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #330 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #330 (line in Coconut source)
            return _all_of(tuple, inside(_coconut_case_tp_0))  #330 (line in Coconut source)
        _coconut_case_item_6 = origin  #331 (line in Coconut source)
        if _coconut.bool():  #331 (line in Coconut source)
            return _products(  #331 (line in Coconut source)
                lambda *xs: xs, [inside(arg) for arg in args])  #332 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #334 (line in Coconut source)
        _coconut_case_item_7 = args  #334 (line in Coconut source)
        if _coconut.bool():  #334 (line in Coconut source)
            _coconut_case_origin_1 = _coconut_sentinel  #334 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #334 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 1  #334 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #334 (line in Coconut source)
            if _coconut_case_origin_1 in (list, _abc.Sequence, _abc.Iterable):  #338 (line in Coconut source)
                return _all_of(list, inside(_coconut_case_tp_1))  #339 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_case_args_0 = _coconut_sentinel  #340 (line in Coconut source)
        if constructors_of(_coconut_case_origin_2):  #340 (line in Coconut source)
            return _sums([  #340 (line in Coconut source)
                _products(  #341 (line in Coconut source)
                    con, [inside(field) for field in field_types(con, _coconut_case_args_0, _coconut_case_origin_2).values()])  #342 (line in Coconut source)
                for con in constructors_of(_coconut_case_origin_2)])  #344 (line in Coconut source)
        return noInstance("ToSample", tp)  #346 (line in Coconut source)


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
                if (defines)(origin, "__toSamples__"):  #324 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__toSamples__"))(*args)  #325 (line in Coconut source)
                else:  #324 (line in Coconut source)
                    _coconut_match_check_0 = False  #320 (line in Coconut source)

        if not _coconut_match_check_0:  #326 (line in Coconut source)
            if _coconut_match_args_len == 4:  #326 (line in Coconut source)
                if _coconut_match_args[0] is None:  #326 (line in Coconut source)
                    if not _coconut_match_kwargs:  #326 (line in Coconut source)
                        _coconut_match_check_0 = True  #326 (line in Coconut source)
            if _coconut_match_check_0:  #326 (line in Coconut source)

                return _coconut_tail_call_of(singleSample)(None)  #326 (line in Coconut source)

        if not _coconut_match_check_0:  #327 (line in Coconut source)
            if _coconut_match_args_len == 4:  #327 (line in Coconut source)
                if _coconut_match_args[0] == type(None):  #327 (line in Coconut source)
                    if not _coconut_match_kwargs:  #327 (line in Coconut source)
                        _coconut_match_check_0 = True  #327 (line in Coconut source)
            if _coconut_match_check_0:  #327 (line in Coconut source)

                return _coconut_tail_call_of(singleSample)(None)  #327 (line in Coconut source)

        if not _coconut_match_check_0:  #328 (line in Coconut source)
            if _coconut_match_args_len == 4:  #328 (line in Coconut source)
                if _coconut_match_args[0] == Ordering:  #328 (line in Coconut source)
                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                        _coconut_match_check_0 = True  #328 (line in Coconut source)
            if _coconut_match_check_0:  #328 (line in Coconut source)

                return _coconut_tail_call_of(samples)([LT(), EQ(), GT()])  #328 (line in Coconut source)

        if not _coconut_match_check_0:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #329 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #329 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #329 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_0  #329 (line in Coconut source)
                    if not _coconut_match_kwargs:  #329 (line in Coconut source)
                        _coconut_match_check_0 = True  #329 (line in Coconut source)
            if _coconut_match_check_0:  #329 (line in Coconut source)
                args = _coconut_match_set_name_args  #329 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #329 (line in Coconut source)

                return [found for arg in args for found in inside(arg)]  #329 (line in Coconut source)

        if not _coconut_match_check_0:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #330 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #330 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #330 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #330 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2) and (_coconut_match_temp_1[1] == Ellipsis):  #330 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_1[0]  #330 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_2  #330 (line in Coconut source)
                        if not _coconut_match_kwargs:  #330 (line in Coconut source)
                            _coconut_match_check_0 = True  #330 (line in Coconut source)
            if _coconut_match_check_0:  #330 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #330 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #330 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #330 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (tp, ==Ellipsis), _, inside)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #330 (line in Coconut source)

                return _coconut_tail_call_of(_all_of)(tuple, inside(tp))  #330 (line in Coconut source)

        if not _coconut_match_check_0:  #331 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #331 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #331 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #331 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #331 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #331 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_3  #331 (line in Coconut source)
                    if not _coconut_match_kwargs:  #331 (line in Coconut source)
                        _coconut_match_check_0 = True  #331 (line in Coconut source)
            if _coconut_match_check_0:  #331 (line in Coconut source)
                args = _coconut_match_set_name_args  #331 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #331 (line in Coconut source)

                return _coconut_tail_call_of(_products)(  #331 (line in Coconut source)
                    lambda *xs: xs, [inside(arg) for arg in args])  #332 (line in Coconut source)

        if not _coconut_match_check_0:  #334 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #334 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #334 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #334 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #334 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 1):  #334 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_4[0]  #334 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_5  #334 (line in Coconut source)
                    if not _coconut_match_kwargs:  #334 (line in Coconut source)
                        _coconut_match_check_0 = True  #334 (line in Coconut source)
            if _coconut_match_check_0:  #334 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #334 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #334 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #334 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #338 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #334 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (tp,), _, inside if origin in (list, _abc.Sequence, _abc.Iterable))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #334 (line in Coconut source)

                    return _coconut_tail_call_of(_all_of)(list, inside(tp))  #339 (line in Coconut source)
                else:  #338 (line in Coconut source)
                    _coconut_match_check_0 = False  #334 (line in Coconut source)

        if not _coconut_match_check_0:  #340 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #340 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("inside" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #340 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #340 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("inside")  #340 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_temp_6  #340 (line in Coconut source)
                if not _coconut_match_kwargs:  #340 (line in Coconut source)
                    _coconut_match_check_0 = True  #340 (line in Coconut source)
            if _coconut_match_check_0:  #340 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #340 (line in Coconut source)
                args = _coconut_match_set_name_args  #340 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #340 (line in Coconut source)
                if constructors_of(origin):  #340 (line in Coconut source)

                    return _coconut_tail_call_of(_sums)([  #340 (line in Coconut source)
                        _products(  #341 (line in Coconut source)
                            con, [inside(field) for field in field_types(con, args, origin).values()])  #342 (line in Coconut source)
                        for con in constructors_of(origin)])  #344 (line in Coconut source)
                else:  #340 (line in Coconut source)
                    _coconut_match_check_0 = False  #340 (line in Coconut source)

        if not _coconut_match_check_0:  #346 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #346 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #346 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #346 (line in Coconut source)
                if not _coconut_match_kwargs:  #346 (line in Coconut source)
                    _coconut_match_check_0 = True  #346 (line in Coconut source)
            if _coconut_match_check_0:  #346 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #346 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToSample", tp)  #346 (line in Coconut source)



        if _coconut_match_check_0 is False:  #312 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _samples_of', _coconut_match_args, _coconut_match_kwargs)  #312 (line in Coconut source)




@_coconut_tco  #349 (line in Coconut source)
def _all_of(make: T.Any, found: Samples[T.Any]) -> Samples[T.Any]:  #349 (line in Coconut source)
    return _coconut_tail_call_of(singleSample)(  #349 (line in Coconut source)
        make((x for _, x in found)))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #349 (line in Coconut source)


def _products(make: T.Any, fields: _coconut.typing.Sequence[Samples[T.Any]]) -> Samples[T.Any]:  #354 (line in Coconut source)
    return [(about, make(*xs)) for about, xs in _paired(fields)]  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_products)  #354 (line in Coconut source)


if TYPE_CHECKING:  #359 (line in Coconut source)
    def _paired(fields: _coconut.typing.Sequence[Samples[T.Any]]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Tuple[T.Any, ...]])]:  #359 (line in Coconut source)
        """Every way to choose one from each, starting with the first of all of them."""  #359 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((fields,)))  #362 (line in Coconut source)
        if _coconut.isinstance(fields, _coconut.abc.Sequence) and not _coconut.isinstance(fields, (_coconut.str, _coconut.bytes)) and _coconut.len(fields) == 0:  #362 (line in Coconut source)
            return [("", ()),]  #362 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((fields,)))  #363 (line in Coconut source)
        if _coconut.isinstance(fields, _coconut.abc.Sequence) and not _coconut.isinstance(fields, (_coconut.str, _coconut.bytes)) and _coconut.len(fields) == 1:  #363 (line in Coconut source)
            found = fields[0]  # pyright: ignore[reportGeneralTypeIssues]  #363 (line in Coconut source)
            return [(about, (x,)) for about, x in found]  #363 (line in Coconut source)
        half = len(fields) // 2  #365 (line in Coconut source)
        firsts, seconds = _paired(fields[:half]), _paired(fields[half:])  #366 (line in Coconut source)
        both = (  #367 (line in Coconut source)
            (firsts[i], seconds[n - i])  #368 (line in Coconut source)
            for n in range(len(firsts) + len(seconds))  #369 (line in Coconut source)
            for i in range(n + 1)  #370 (line in Coconut source)
            if i < len(firsts) and n - i < len(seconds))  #371 (line in Coconut source)
        return [  #373 (line in Coconut source)
            (", ".join(filter(None, (first, second))), (*xs, *ys))  #374 (line in Coconut source)
            for (first, xs), (second, ys) in _islice(both, _ENOUGH)]  #375 (line in Coconut source)


else:  #359 (line in Coconut source)
    @_coconut_match_params('0 fields', {"fields": '_coconut.typing.Sequence[Samples[T.Any]]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Tuple[T.Any, ...]])]'})  #359 (line in Coconut source)
    def _paired(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #359 (line in Coconut source)
        """Every way to choose one from each, starting with the first of all of them."""  #359 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #359 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #359 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #359 (line in Coconut source)
        if not _coconut_match_check_1:  #362 (line in Coconut source)
            if _coconut_match_args_len == 1:  #362 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #362 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 0):  #362 (line in Coconut source)
                    if not _coconut_match_kwargs:  #362 (line in Coconut source)
                        _coconut_match_check_1 = True  #362 (line in Coconut source)
            if _coconut_match_check_1:  #362 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #362 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #362 (line in Coconut source)

                return [("", ()),]  #362 (line in Coconut source)

        if not _coconut_match_check_1:  #363 (line in Coconut source)
            if _coconut_match_args_len == 1:  #363 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #363 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 1):  #363 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_8[0]  #363 (line in Coconut source)
                    if not _coconut_match_kwargs:  #363 (line in Coconut source)
                        _coconut_match_check_1 = True  #363 (line in Coconut source)
            if _coconut_match_check_1:  #363 (line in Coconut source)
                found = _coconut_match_set_name_found  #363 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #363 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([found])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #363 (line in Coconut source)

                return [(about, (x,)) for about, x in found]  #363 (line in Coconut source)

        if not _coconut_match_check_1:  #364 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #364 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #364 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_9  #364 (line in Coconut source)
                if not _coconut_match_kwargs:  #364 (line in Coconut source)
                    _coconut_match_check_1 = True  #364 (line in Coconut source)
            if _coconut_match_check_1:  #364 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #364 (line in Coconut source)

                half = len(fields) // 2  #365 (line in Coconut source)
                firsts, seconds = _paired(fields[:half]), _paired(fields[half:])  #366 (line in Coconut source)
                both = (  #367 (line in Coconut source)
                    (firsts[i], seconds[n - i])  #368 (line in Coconut source)
                    for n in range(len(firsts) + len(seconds))  #369 (line in Coconut source)
                    for i in range(n + 1)  #370 (line in Coconut source)
                    if i < len(firsts) and n - i < len(seconds))  #371 (line in Coconut source)
                return [(", ".join(filter(None, (first, second))), (*xs, *ys))  #374 (line in Coconut source)
                    for (first, xs), (second, ys) in _islice(both, _ENOUGH)]  #375 (line in Coconut source)



        if _coconut_match_check_1 is False:  #359 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _paired', _coconut_match_args, _coconut_match_kwargs)  #359 (line in Coconut source)




if TYPE_CHECKING:  #379 (line in Coconut source)
    def _sums(found: _coconut.typing.Sequence[Samples[T.Any]]) -> Samples[T.Any]:  #379 (line in Coconut source)
        """Some from each, in turn."""  #379 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #382 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 0:  #382 (line in Coconut source)
            return []  #382 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #383 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 1:  #383 (line in Coconut source)
            one = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #383 (line in Coconut source)
            return one  #383 (line in Coconut source)
        several = found  #384 (line in Coconut source)
        half = len(several) // 2  #385 (line in Coconut source)
        sides = [_sums(several[:half]), _sums(several[half:])]  #386 (line in Coconut source)
        return [side[i] for i in range(max(map(len, sides))) for side in sides if i < len(side)]  #387 (line in Coconut source)


else:  #379 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": '_coconut.typing.Sequence[Samples[T.Any]]', "return": 'Samples[T.Any]'})  #379 (line in Coconut source)
    def _sums(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)
        """Some from each, in turn."""  #379 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #379 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
        if not _coconut_match_check_2:  #382 (line in Coconut source)
            if _coconut_match_args_len == 1:  #382 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #382 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 0):  #382 (line in Coconut source)
                    if not _coconut_match_kwargs:  #382 (line in Coconut source)
                        _coconut_match_check_2 = True  #382 (line in Coconut source)
            if _coconut_match_check_2:  #382 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #382 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #382 (line in Coconut source)

                return []  #382 (line in Coconut source)

        if not _coconut_match_check_2:  #383 (line in Coconut source)
            if _coconut_match_args_len == 1:  #383 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #383 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 1):  #383 (line in Coconut source)
                    _coconut_match_set_name_one = _coconut_match_temp_11[0]  #383 (line in Coconut source)
                    if not _coconut_match_kwargs:  #383 (line in Coconut source)
                        _coconut_match_check_2 = True  #383 (line in Coconut source)
            if _coconut_match_check_2:  #383 (line in Coconut source)
                one = _coconut_match_set_name_one  #383 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #383 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([one])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #383 (line in Coconut source)

                return one  #383 (line in Coconut source)

        if not _coconut_match_check_2:  #384 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("several" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("several")  #384 (line in Coconut source)
                _coconut_match_set_name_several = _coconut_match_temp_12  #384 (line in Coconut source)
                if not _coconut_match_kwargs:  #384 (line in Coconut source)
                    _coconut_match_check_2 = True  #384 (line in Coconut source)
            if _coconut_match_check_2:  #384 (line in Coconut source)
                several = _coconut_match_set_name_several  #384 (line in Coconut source)

                half = len(several) // 2  #385 (line in Coconut source)
                sides = [_sums(several[:half]), _sums(several[half:])]  #386 (line in Coconut source)
                return [side[i] for i in range(max(map(len, sides))) for side in sides if i < len(side)]  #387 (line in Coconut source)



        if _coconut_match_check_2 is False:  #379 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sums', _coconut_match_args, _coconut_match_kwargs)  #379 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #390 (line in Coconut source)

@_coconut_tco  #394 (line in Coconut source)
def toSample(tp: TypeForm[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #390 (line in Coconut source)
    """
    toSample :: ToSample a => Proxy a -> Maybe a
    -- the first one
    """  #394 (line in Coconut source)
    _coconut_where_found_0 = toSamples(tp)  #396 (line in Coconut source)


    #: noSamples :: [(Text, a)]
    if _coconut_where_found_0:  #395 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_found_0[0][1])  #395 (line in Coconut source)
    return nothing  #395 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSample)  #390 (line in Coconut source)


noSamples: Samples[T.Any] = []  #400 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #400 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #403 (line in Coconut source)

def singleSample(x: _coconut_typevar_A_3) -> Samples[_coconut_typevar_A_3]:  #403 (line in Coconut source)
    """
    singleSample :: a -> [(Text, a)]
    """  #406 (line in Coconut source)
    return [("", x),]  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleSample)  #403 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #410 (line in Coconut source)

def samples(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> Samples[_coconut_typevar_A_4]:  #410 (line in Coconut source)
    """
    samples :: [a] -> [(Text, a)]
    """  #413 (line in Coconut source)
    return [("", x) for x in xs]  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples)  #410 (line in Coconut source)


def sampleByteStrings(ctypes: ContentTypes, tp: T.Any) -> _coconut.typing.Sequence[_Body]:  #417 (line in Coconut source)
    """
    sampleByteStrings :: (ToSample a, AllMimeRender ctypes a) => Proxy ctypes -> Proxy a -> [(Text, MediaType, ByteString)]
    -- each sample in each content type
    """  #421 (line in Coconut source)
    return [  #422 (line in Coconut source)
        (about, media, b"" if (isinstance)(x, NoContent) else ctype.mimeRender(x))  #423 (line in Coconut source)
        for about, x in toSamples(tp)  #424 (line in Coconut source)
        for ctype in ctypes  #425 (line in Coconut source)
        for media in ctype.contentTypes()]  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampleByteStrings)  #417 (line in Coconut source)


def sampleByteString(ctypes: ContentTypes, tp: T.Any) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[MediaType, bytes])]:  #430 (line in Coconut source)
    """
    sampleByteString :: (ToSample a, AllMimeRender ctypes a) => Proxy ctypes -> Proxy a -> [(MediaType, ByteString)]
    -- the first sample in each content type
    """  #434 (line in Coconut source)
    return [  #435 (line in Coconut source)
        (media, b"" if (isinstance)(x, NoContent) else ctype.mimeRender(x))  #436 (line in Coconut source)
        for _, x in toSamples(tp)[:1]  #437 (line in Coconut source)
        for ctype in ctypes  #438 (line in Coconut source)
        for media in ctype.contentTypes()]  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampleByteString)  #430 (line in Coconut source)


def _sample_header(header: _A.HeaderOf[T.Any, T.Any]) -> Header:  #443 (line in Coconut source)
    # (it's not worth an error if there isn't one, unlike for a body)
    return (  #445 (line in Coconut source)
        mk(header.headerName.encode()),  #446 (line in Coconut source)
        maybe(  #447 (line in Coconut source)
            b"<no header sample provided>",  #448 (line in Coconut source)
            toHeader,  #449 (line in Coconut source)
            safe_call(toSample, header.headerType).handle(  #450 (line in Coconut source)
                TypeError, const(nothing)  #451 (line in Coconut source)
            ).unwrap()))  #452 (line in Coconut source)


# From an API:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample_header)  #443 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def docs(api: Api[T.Any, T.Any]) -> API:  #460 (line in Coconut source)
    """
    docs :: HasDocs api => Proxy api -> API
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(docsWithOptions)(api, defaultDocOptions)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docs)  #460 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def docsWithOptions(api: Api[T.Any, T.Any], options: DocOptions) -> API:  #467 (line in Coconut source)
    """
    docsWithOptions :: HasDocs api => Proxy api -> DocOptions -> API
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(docsFor)(api, (defEndpoint, defAction), options)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsWithOptions)  #467 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def docsWithIntros(intros: _coconut.typing.Sequence[DocIntro], api: Api[T.Any, T.Any]) -> API:  #474 (line in Coconut source)
    """
    docsWithIntros :: HasDocs api => [DocIntro] -> Proxy api -> API
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(docsWith)(defaultDocOptions, intros, ExtraInfo(), api)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsWithIntros)  #474 (line in Coconut source)


def docsWith(  #481 (line in Coconut source)
    options: DocOptions,  #482 (line in Coconut source)
    intros: _coconut.typing.Sequence[DocIntro],  #483 (line in Coconut source)
    extra: ExtraInfo,  #484 (line in Coconut source)
    api: Api[T.Any, T.Any]  #485 (line in Coconut source)
    ) -> API:  #486 (line in Coconut source)
    """
    docsWith :: HasDocs api => DocOptions -> [DocIntro] -> ExtraInfo api -> Proxy api -> API
    """  #489 (line in Coconut source)
    found = docsWithOptions(api, options)  #490 (line in Coconut source)
    unknown = [key for key in extra.endpoints if key not in found.apiEndpoints]  #491 (line in Coconut source)
    if unknown:  #492 (line in Coconut source)
        raise ValueError(  #493 (line in Coconut source)
            f"docsWith: there's extra information about {unknown[0]}, which isn't in the API")  #494 (line in Coconut source)
    return API(  #496 (line in Coconut source)
        (*found.apiIntros, *intros), _combined(found.apiEndpoints, extra.endpoints))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsWith)  #481 (line in Coconut source)


def extraInfo(endpoint: Api[T.Any, T.Any], action: Action) -> ExtraInfo:  #501 (line in Coconut source)
    """
    extraInfo :: (IsIn endpoint api, HasLink endpoint, HasDocs endpoint) => Proxy endpoint -> Action -> ExtraInfo api
    -- more about a route, such as notes, which can be combined with <>
    """  #505 (line in Coconut source)
    return ExtraInfo(frozendict({  #506 (line in Coconut source)
        _endpoint_of(route): action for route in routesOf(endpoint)}))  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extraInfo)  #501 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def _endpoint_of(route: _A.Route) -> Endpoint:  #511 (line in Coconut source)
    return _coconut_tail_call_of(Endpoint)(  #511 (line in Coconut source)
        tuple((name for part in route.parts for name in _in_path(part))),  #512 (line in Coconut source)
        _method_of(route.endpoint))  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_endpoint_of)  #511 (line in Coconut source)


if TYPE_CHECKING:  #517 (line in Coconut source)
    def _in_path(part: T.Any) -> _coconut.typing.Sequence[str]:  #517 (line in Coconut source)

        if _coconut.isinstance(part, str):  #519 (line in Coconut source)
            name = part  #519 (line in Coconut source)
            return [name,]  #519 (line in Coconut source)
        _coconut_case_item_8 = part  #520 (line in Coconut source)
        if _coconut.bool():  #520 (line in Coconut source)
            _coconut_case_part_0 = _coconut_sentinel  #520 (line in Coconut source)
            return [":" + _coconut_case_part_0.captureName,]  #520 (line in Coconut source)
        _coconut_case_part_1 = _coconut_sentinel  #521 (line in Coconut source)
        if (defines)(_coconut_case_part_1, "__docsFor__"):  #521 (line in Coconut source)
            return method(_coconut_case_part_1, "__docsFor__")(  #521 (line in Coconut source)
                defEndpoint, defAction, defaultDocOptions  #522 (line in Coconut source)
                )[0].path  #523 (line in Coconut source)
        return []  #524 (line in Coconut source)


else:  #517 (line in Coconut source)
    @_coconut_match_params('0 part', {"part": 'T.Any', "return": '_coconut.typing.Sequence[str]'})  #517 (line in Coconut source)
    def _in_path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #517 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #517 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #517 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #517 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #517 (line in Coconut source)
        if not _coconut_match_check_3:  #519 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #519 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #519 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #519 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, str):  #519 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_13  #519 (line in Coconut source)
                    if not _coconut_match_kwargs:  #519 (line in Coconut source)
                        _coconut_match_check_3 = True  #519 (line in Coconut source)
            if _coconut_match_check_3:  #519 (line in Coconut source)
                name = _coconut_match_set_name_name  #519 (line in Coconut source)

                return [name,]  #519 (line in Coconut source)

        if not _coconut_match_check_3:  #520 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #520 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)):  #520 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #520 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, (_A.CaptureOf, _A.CaptureAll)):  #520 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_14  #520 (line in Coconut source)
                    if not _coconut_match_kwargs:  #520 (line in Coconut source)
                        _coconut_match_check_3 = True  #520 (line in Coconut source)
            if _coconut_match_check_3:  #520 (line in Coconut source)
                part = _coconut_match_set_name_part  #520 (line in Coconut source)

                return [":" + part.captureName,]  #520 (line in Coconut source)

        if not _coconut_match_check_3:  #521 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #521 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)):  #521 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #521 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_15  #521 (line in Coconut source)
                if not _coconut_match_kwargs:  #521 (line in Coconut source)
                    _coconut_match_check_3 = True  #521 (line in Coconut source)
            if _coconut_match_check_3:  #521 (line in Coconut source)
                part = _coconut_match_set_name_part  #521 (line in Coconut source)
                if (defines)(part, "__docsFor__"):  #521 (line in Coconut source)

                    return method(part, "__docsFor__")(  #521 (line in Coconut source)
                        defEndpoint, defAction, defaultDocOptions  #522 (line in Coconut source)
                        )[0].path  #523 (line in Coconut source)
                else:  #521 (line in Coconut source)
                    _coconut_match_check_3 = False  #521 (line in Coconut source)

        if not _coconut_match_check_3:  #524 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #524 (line in Coconut source)
            if _coconut_match_args_len == 1:  #524 (line in Coconut source)
                if not _coconut_match_kwargs:  #524 (line in Coconut source)
                    _coconut_match_check_3 = True  #524 (line in Coconut source)
            if _coconut_match_check_3:  #524 (line in Coconut source)

                return []  #524 (line in Coconut source)



        if _coconut_match_check_3 is False:  #517 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_path', _coconut_match_args, _coconut_match_kwargs)  #517 (line in Coconut source)




@_coconut_tco  #527 (line in Coconut source)
def _method_of(end: Api[T.Any, T.Any]) -> bytes:  #527 (line in Coconut source)
    if (isinstance)(end, (_A.Verb, _A.NoContentVerb, _A.UVerb, _A.StreamOf)):  #529 (line in Coconut source)
        return _coconut_tail_call_of(renderStdMethod)(end.method)  #528 (line in Coconut source)
    return b"GET"  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_method_of)  #527 (line in Coconut source)


def docsFor(  #534 (line in Coconut source)
    api: Api[T.Any, T.Any],  #535 (line in Coconut source)
    start: (_coconut.typing.Tuple[Endpoint, Action]),  #536 (line in Coconut source)
    options: DocOptions  #537 (line in Coconut source)
    ) -> API:  #538 (line in Coconut source)
    """
    docsFor :: HasDocs api => Proxy api -> (Endpoint, Action) -> DocOptions -> API
    -- for an API that comes after something else
    """  #542 (line in Coconut source)
    return reduce(  #543 (line in Coconut source)
        mappend, (_docs_of(route, start, options) for route in routesOf(api)), emptyAPI)  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docsFor)  #534 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def _docs_of(route: _A.Route, start: (_coconut.typing.Tuple[Endpoint, Action]), options: DocOptions) -> API:  #548 (line in Coconut source)
    _coconut_where_endpoint_0, _coconut_where_action_0 = reduce(  #553 (line in Coconut source)
        lambda so_far, part: _after_part(part, *so_far, options), route.parts, start)  #554 (line in Coconut source)


    return _coconut_tail_call_of(single)(  #549 (line in Coconut source)
        _coconut_where_endpoint_0._replace(method=_method_of(route.endpoint)),  #550 (line in Coconut source)
        _finished(route.endpoint, _coconut_where_action_0, options))  #551 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_docs_of)  #548 (line in Coconut source)


if TYPE_CHECKING:  #558 (line in Coconut source)
    @_coconut_tco  #558 (line in Coconut source)
    def _after_part(part: T.Any, endpoint: Endpoint, action: Action, options: DocOptions) -> (_coconut.typing.Tuple[Endpoint, Action]):  #558 (line in Coconut source)

        _coconut_case_part_2 = part  #565 (line in Coconut source)
        if (defines)(_coconut_case_part_2, "__docsFor__"):  #569 (line in Coconut source)
            return method(_coconut_case_part_2, "__docsFor__")(  #570 (line in Coconut source)
                endpoint, action, options)  #571 (line in Coconut source)
        if _coconut.isinstance(part, str):  #574 (line in Coconut source)
            name = _coconut_sentinel  #573 (line in Coconut source)
            return (_adding_name(endpoint, name), action)  #578 (line in Coconut source)
        _coconut_case_item_9 = part  #579 (line in Coconut source)
        if _coconut.bool():  #580 (line in Coconut source)
            _coconut_case_part_3 = _coconut_sentinel  #579 (line in Coconut source)
            return (_adding_name(endpoint, ":" + _coconut_case_part_3.captureName),  #580 (line in Coconut source)
                _adding(action, captures=[  #581 (line in Coconut source)
                    _described(  #582 (line in Coconut source)
                        _coconut_case_part_3, options, DocCapture(_coconut_case_part_3.captureName, _type_name(_coconut_case_part_3.captureType))),]))  #583 (line in Coconut source)
        _coconut_case_part_4 = _coconut_sentinel  #587 (line in Coconut source)
        return (  #587 (line in Coconut source)
            endpoint, _about_part(_coconut_case_part_4, action, options))  #588 (line in Coconut source)


else:  #558 (line in Coconut source)
    @_coconut_tco  #558 (line in Coconut source)
    @_coconut_match_params('0 part, endpoint, action, options', {"part": 'T.Any', "endpoint": 'Endpoint', "action": 'Action', "options": 'DocOptions', "return": '(_coconut.typing.Tuple[Endpoint, Action])'})  #558 (line in Coconut source)
    def _after_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #558 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #558 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #558 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #558 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #558 (line in Coconut source)
        if not _coconut_match_check_4:  #565 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #565 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("endpoint" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("options" in _coconut_match_kwargs)):  #565 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #565 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("endpoint")  #565 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("action")  #565 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("options")  #565 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_16  #565 (line in Coconut source)
                _coconut_match_set_name_endpoint = _coconut_match_temp_17  #565 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_18  #565 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_19  #565 (line in Coconut source)
                if not _coconut_match_kwargs:  #565 (line in Coconut source)
                    _coconut_match_check_4 = True  #565 (line in Coconut source)
            if _coconut_match_check_4:  #565 (line in Coconut source)
                part = _coconut_match_set_name_part  #565 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #565 (line in Coconut source)
                action = _coconut_match_set_name_action  #565 (line in Coconut source)
                options = _coconut_match_set_name_options  #565 (line in Coconut source)
                if (defines)(part, "__docsFor__"):  #569 (line in Coconut source)

                    return _coconut_tail_call_of(method(part, "__docsFor__"))(endpoint, action, options)  #570 (line in Coconut source)
                else:  #569 (line in Coconut source)
                    _coconut_match_check_4 = False  #565 (line in Coconut source)

        if not _coconut_match_check_4:  #573 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #573 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("name" not in _coconut_match_kwargs) and ("endpoint" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #573 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #573 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #573 (line in Coconut source)
                    _coconut_match_set_name_endpoint = _coconut_match_args[1]  #573 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[2]  #573 (line in Coconut source)
                    if not _coconut_match_kwargs:  #573 (line in Coconut source)
                        _coconut_match_check_4 = True  #573 (line in Coconut source)
            if _coconut_match_check_4:  #573 (line in Coconut source)
                name = _coconut_match_set_name_name  #573 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #573 (line in Coconut source)
                action = _coconut_match_set_name_action  #573 (line in Coconut source)

                return (_adding_name(endpoint, name), action)  #578 (line in Coconut source)

        if not _coconut_match_check_4:  #579 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #579 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("endpoint" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("options" in _coconut_match_kwargs)):  #579 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #579 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("endpoint")  #579 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("action")  #579 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("options")  #579 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, (_A.CaptureOf, _A.CaptureAll)):  #579 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_20  #579 (line in Coconut source)
                    _coconut_match_set_name_endpoint = _coconut_match_temp_21  #579 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_22  #579 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_23  #579 (line in Coconut source)
                    if not _coconut_match_kwargs:  #579 (line in Coconut source)
                        _coconut_match_check_4 = True  #579 (line in Coconut source)
            if _coconut_match_check_4:  #579 (line in Coconut source)
                part = _coconut_match_set_name_part  #579 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #579 (line in Coconut source)
                action = _coconut_match_set_name_action  #579 (line in Coconut source)
                options = _coconut_match_set_name_options  #579 (line in Coconut source)

                return (_adding_name(endpoint, ":" + part.captureName),  #580 (line in Coconut source)
                    _adding(action, captures=[  #581 (line in Coconut source)
                        _described(  #582 (line in Coconut source)
                            part, options, DocCapture(part.captureName, _type_name(part.captureType))),]))  #583 (line in Coconut source)

        if not _coconut_match_check_4:  #587 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #587 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("endpoint" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("options" in _coconut_match_kwargs)):  #587 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #587 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("endpoint")  #587 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("action")  #587 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("options")  #587 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_24  #587 (line in Coconut source)
                _coconut_match_set_name_endpoint = _coconut_match_temp_25  #587 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_26  #587 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_27  #587 (line in Coconut source)
                if not _coconut_match_kwargs:  #587 (line in Coconut source)
                    _coconut_match_check_4 = True  #587 (line in Coconut source)
            if _coconut_match_check_4:  #587 (line in Coconut source)
                part = _coconut_match_set_name_part  #587 (line in Coconut source)
                endpoint = _coconut_match_set_name_endpoint  #587 (line in Coconut source)
                action = _coconut_match_set_name_action  #587 (line in Coconut source)
                options = _coconut_match_set_name_options  #587 (line in Coconut source)

                return (endpoint, _about_part(part, action, options))  #588 (line in Coconut source)



        if _coconut_match_check_4 is False:  #558 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_part', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)




@_coconut_tco  #592 (line in Coconut source)
def _adding_name(endpoint: Endpoint, name: str) -> Endpoint:  #592 (line in Coconut source)
    return _coconut_tail_call_of(endpoint._replace)(  #592 (line in Coconut source)
        path=(*endpoint.path, name))  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_adding_name)  #592 (line in Coconut source)


def _type_name(tp: T.Any) -> str:  #597 (line in Coconut source)
    return (str(tp) if (__coconut_none_coalesce_0__ := getattr(tp, "__name__", None)) is None else __coconut_none_coalesce_0__)  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #597 (line in Coconut source)


@_coconut_tco  #600 (line in Coconut source)
def _described(part: T.Any, options: DocOptions, default: T.Any) -> T.Any:  #600 (line in Coconut source)
    """What the options say that a part is for, whatever its modifiers are."""  #601 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #602 (line in Coconut source)
        default,  #603 (line in Coconut source)
        ident,  #604 (line in Coconut source)
        lookup(  #605 (line in Coconut source)
            _plain(part), [(_plain(known), what) for known, what in options.described]))  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #600 (line in Coconut source)


@_coconut_tco  #611 (line in Coconut source)
def _plain(part: T.Any) -> T.Any:  #611 (line in Coconut source)
    if (isinstance)(part, (_A.CaptureOf, _A.QueryParamOf)):  #612 (line in Coconut source)
        return _coconut_tail_call_of(part._replace)(mods=())  #612 (line in Coconut source)
    return part  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #611 (line in Coconut source)


if TYPE_CHECKING:  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    def _about_part(part: T.Any, action: Action, options: DocOptions) -> Action:  #615 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_A.HeaderOf, _coconut.typing.cast(_A.HeaderOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #617 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_0):  #617 (line in Coconut source)
            _coconut_case_part_5 = part  #617 (line in Coconut source)
            return _adding(  #617 (line in Coconut source)
                action, headers=[_sample_header(_coconut_case_part_5),])  #618 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_A.QueryParamOf, _coconut.typing.cast(_A.QueryParamOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #620 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_1):  #620 (line in Coconut source)
            _coconut_case_part_6 = part  #620 (line in Coconut source)
            return _with_param(  #620 (line in Coconut source)
                _coconut_case_part_6,  #621 (line in Coconut source)
                action,  #622 (line in Coconut source)
                options,  #623 (line in Coconut source)
                DocQueryParam(_coconut_case_part_6.paramName, [], _type_name(_coconut_case_part_6.paramType), Normal()))  #624 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_A.QueryParams, _coconut.typing.cast(_A.QueryParams, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #626 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_2):  #626 (line in Coconut source)
            _coconut_case_part_7 = part  #626 (line in Coconut source)
            return _with_param(  #626 (line in Coconut source)
                _coconut_case_part_7,  #627 (line in Coconut source)
                action,  #628 (line in Coconut source)
                options,  #629 (line in Coconut source)
                DocQueryParam(_coconut_case_part_7.paramName, [], _type_name(_coconut_case_part_7.paramType), List()))  #630 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_A.QueryFlag, _coconut.typing.cast(_A.QueryFlag, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #632 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_3):  #632 (line in Coconut source)
            _coconut_case_part_8 = part  #632 (line in Coconut source)
            return _with_param(  #632 (line in Coconut source)
                _coconut_case_part_8, action, options, DocQueryParam(_coconut_case_part_8.paramName, [], "", Flag()))  #633 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_A.Fragment, _coconut.typing.cast(_A.Fragment, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #635 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_4):  #635 (line in Coconut source)
            _coconut_case_part_9 = part  #635 (line in Coconut source)
            return action._replace(fragment=Just(  #635 (line in Coconut source)
                _described(_coconut_case_part_9, options, DocFragment("fragment", _type_name(_coconut_case_part_9.fragmentType)))))  #636 (line in Coconut source)
        _coconut_case_item_10 = part  #638 (line in Coconut source)
        if _coconut.bool():  #638 (line in Coconut source)
            _coconut_case_part_10 = _coconut_sentinel  #638 (line in Coconut source)
            return _adding(  #638 (line in Coconut source)
                action, notes=[DocNote(_coconut_case_part_10.description, []),])  #639 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(_A.ReqBodyOf, _coconut.typing.cast(_A.ReqBodyOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #641 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_5):  #641 (line in Coconut source)
            _coconut_case_part_11 = _coconut_sentinel  #641 (line in Coconut source)
            return action._replace(  #641 (line in Coconut source)
                rqtypes=allMime(_coconut_case_part_11.contentTypes),  #642 (line in Coconut source)
                rqbody=sampleByteStrings(_coconut_case_part_11.contentTypes, _coconut_case_part_11.bodyType)[:options.maxSamples])  #643 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(_A.StreamBody, _coconut.typing.cast(_A.StreamBody, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #645 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_6):  #645 (line in Coconut source)
            _coconut_case_part_12 = _coconut_sentinel  #645 (line in Coconut source)
            return action._replace(  #645 (line in Coconut source)
                rqtypes=allMime([_coconut_case_part_12.contentType,]))  #646 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_A.BasicAuth, _coconut.typing.cast(_A.BasicAuth, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #648 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_7):  #652 (line in Coconut source)
            _coconut_case_part_13 = _coconut_sentinel  #648 (line in Coconut source)
            return _adding(action, authInfo=[_described(  #652 (line in Coconut source)
                _coconut_case_part_13,  #653 (line in Coconut source)
                options,  #654 (line in Coconut source)
                DocAuthentication(  #655 (line in Coconut source)
                    f"HTTP basic authentication, for {_coconut_case_part_13.realm}.", "A name and a password")),])  #656 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_A.AuthProtect, _coconut.typing.cast(_A.AuthProtect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #659 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_8):  #663 (line in Coconut source)
            _coconut_case_part_14 = _coconut_sentinel  #659 (line in Coconut source)
            return _adding(action, authInfo=[_described(  #663 (line in Coconut source)
                _coconut_case_part_14,  #664 (line in Coconut source)
                options,  #665 (line in Coconut source)
                DocAuthentication(  #666 (line in Coconut source)
                    f"Authentication is by {_coconut_case_part_14.tag}.", "Whatever proves who you are")),])  #667 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Auth, _coconut.typing.cast(Auth, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #670 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_9):  #674 (line in Coconut source)
            _coconut_case_part_15 = _coconut_sentinel  #670 (line in Coconut source)
            return _adding(action, authInfo=[_described(  #674 (line in Coconut source)
                _coconut_case_part_15, options, _about_auths([_about_auth(way) for way in _coconut_case_part_15.auths])),])  #675 (line in Coconut source)
        return action  #677 (line in Coconut source)


else:  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    @_coconut_match_params('0 part, action, options', {"part": 'T.Any', "action": 'Action', "options": 'DocOptions', "return": 'Action'})  #615 (line in Coconut source)
    def _about_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #615 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #615 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #615 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #615 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #615 (line in Coconut source)
        if not _coconut_match_check_5:  #617 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #617 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.HeaderOf):  #617 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_args[0]  #617 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #617 (line in Coconut source)
                    if not _coconut_match_kwargs:  #617 (line in Coconut source)
                        _coconut_match_check_5 = True  #617 (line in Coconut source)
            if _coconut_match_check_5:  #617 (line in Coconut source)
                part = _coconut_match_set_name_part  #617 (line in Coconut source)
                action = _coconut_match_set_name_action  #617 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(  #617 (line in Coconut source)
                    action, headers=[_sample_header(part),])  #618 (line in Coconut source)

        if not _coconut_match_check_5:  #620 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #620 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #620 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #620 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #620 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #620 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, _A.QueryParamOf):  #620 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_28  #620 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_29  #620 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_30  #620 (line in Coconut source)
                    if not _coconut_match_kwargs:  #620 (line in Coconut source)
                        _coconut_match_check_5 = True  #620 (line in Coconut source)
            if _coconut_match_check_5:  #620 (line in Coconut source)
                part = _coconut_match_set_name_part  #620 (line in Coconut source)
                action = _coconut_match_set_name_action  #620 (line in Coconut source)
                options = _coconut_match_set_name_options  #620 (line in Coconut source)

                return _coconut_tail_call_of(_with_param)(  #620 (line in Coconut source)
                    part,  #621 (line in Coconut source)
                    action,  #622 (line in Coconut source)
                    options,  #623 (line in Coconut source)
                    DocQueryParam(part.paramName, [], _type_name(part.paramType), Normal()))  #624 (line in Coconut source)

        if not _coconut_match_check_5:  #626 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #626 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #626 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #626 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #626 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #626 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, _A.QueryParams):  #626 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_31  #626 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_32  #626 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_33  #626 (line in Coconut source)
                    if not _coconut_match_kwargs:  #626 (line in Coconut source)
                        _coconut_match_check_5 = True  #626 (line in Coconut source)
            if _coconut_match_check_5:  #626 (line in Coconut source)
                part = _coconut_match_set_name_part  #626 (line in Coconut source)
                action = _coconut_match_set_name_action  #626 (line in Coconut source)
                options = _coconut_match_set_name_options  #626 (line in Coconut source)

                return _coconut_tail_call_of(_with_param)(  #626 (line in Coconut source)
                    part,  #627 (line in Coconut source)
                    action,  #628 (line in Coconut source)
                    options,  #629 (line in Coconut source)
                    DocQueryParam(part.paramName, [], _type_name(part.paramType), List()))  #630 (line in Coconut source)

        if not _coconut_match_check_5:  #632 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #632 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #632 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #632 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #632 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #632 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, _A.QueryFlag):  #632 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_34  #632 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_35  #632 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_36  #632 (line in Coconut source)
                    if not _coconut_match_kwargs:  #632 (line in Coconut source)
                        _coconut_match_check_5 = True  #632 (line in Coconut source)
            if _coconut_match_check_5:  #632 (line in Coconut source)
                part = _coconut_match_set_name_part  #632 (line in Coconut source)
                action = _coconut_match_set_name_action  #632 (line in Coconut source)
                options = _coconut_match_set_name_options  #632 (line in Coconut source)

                return _coconut_tail_call_of(_with_param)(  #632 (line in Coconut source)
                    part, action, options, DocQueryParam(part.paramName, [], "", Flag()))  #633 (line in Coconut source)

        if not _coconut_match_check_5:  #635 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #635 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #635 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #635 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #635 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #635 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_37, _A.Fragment):  #635 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_37  #635 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_38  #635 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_39  #635 (line in Coconut source)
                    if not _coconut_match_kwargs:  #635 (line in Coconut source)
                        _coconut_match_check_5 = True  #635 (line in Coconut source)
            if _coconut_match_check_5:  #635 (line in Coconut source)
                part = _coconut_match_set_name_part  #635 (line in Coconut source)
                action = _coconut_match_set_name_action  #635 (line in Coconut source)
                options = _coconut_match_set_name_options  #635 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(fragment=Just(  #635 (line in Coconut source)
                    _described(part, options, DocFragment("fragment", _type_name(part.fragmentType)))))  #636 (line in Coconut source)

        if not _coconut_match_check_5:  #638 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #638 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #638 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (_A.Summary, _A.Description)):  #638 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_args[0]  #638 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #638 (line in Coconut source)
                    if not _coconut_match_kwargs:  #638 (line in Coconut source)
                        _coconut_match_check_5 = True  #638 (line in Coconut source)
            if _coconut_match_check_5:  #638 (line in Coconut source)
                part = _coconut_match_set_name_part  #638 (line in Coconut source)
                action = _coconut_match_set_name_action  #638 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(  #638 (line in Coconut source)
                    action, notes=[DocNote(part.description, []),])  #639 (line in Coconut source)

        if not _coconut_match_check_5:  #641 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #641 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #641 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #641 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #641 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #641 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_40, _A.ReqBodyOf):  #641 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_40  #641 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_41  #641 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_42  #641 (line in Coconut source)
                    if not _coconut_match_kwargs:  #641 (line in Coconut source)
                        _coconut_match_check_5 = True  #641 (line in Coconut source)
            if _coconut_match_check_5:  #641 (line in Coconut source)
                part = _coconut_match_set_name_part  #641 (line in Coconut source)
                action = _coconut_match_set_name_action  #641 (line in Coconut source)
                options = _coconut_match_set_name_options  #641 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(  #641 (line in Coconut source)
                    rqtypes=allMime(part.contentTypes),  #642 (line in Coconut source)
                    rqbody=sampleByteStrings(part.contentTypes, part.bodyType)[:options.maxSamples])  #643 (line in Coconut source)

        if not _coconut_match_check_5:  #645 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #645 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #645 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.StreamBody):  #645 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_args[0]  #645 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #645 (line in Coconut source)
                    if not _coconut_match_kwargs:  #645 (line in Coconut source)
                        _coconut_match_check_5 = True  #645 (line in Coconut source)
            if _coconut_match_check_5:  #645 (line in Coconut source)
                part = _coconut_match_set_name_part  #645 (line in Coconut source)
                action = _coconut_match_set_name_action  #645 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(  #645 (line in Coconut source)
                    rqtypes=allMime([part.contentType,]))  #646 (line in Coconut source)

        if not _coconut_match_check_5:  #648 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #648 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #648 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #648 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #648 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #648 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_43, _A.BasicAuth):  #648 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_43  #648 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_44  #648 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_45  #648 (line in Coconut source)
                    if not _coconut_match_kwargs:  #648 (line in Coconut source)
                        _coconut_match_check_5 = True  #648 (line in Coconut source)
            if _coconut_match_check_5:  #648 (line in Coconut source)
                part = _coconut_match_set_name_part  #648 (line in Coconut source)
                action = _coconut_match_set_name_action  #648 (line in Coconut source)
                options = _coconut_match_set_name_options  #648 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(action, authInfo=[_described(  #652 (line in Coconut source)
                    part,  #653 (line in Coconut source)
                    options,  #654 (line in Coconut source)
                    DocAuthentication(  #655 (line in Coconut source)
                        f"HTTP basic authentication, for {part.realm}.", "A name and a password")),])  #656 (line in Coconut source)

        if not _coconut_match_check_5:  #659 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #659 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #659 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #659 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #659 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #659 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, _A.AuthProtect):  #659 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_46  #659 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_47  #659 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_48  #659 (line in Coconut source)
                    if not _coconut_match_kwargs:  #659 (line in Coconut source)
                        _coconut_match_check_5 = True  #659 (line in Coconut source)
            if _coconut_match_check_5:  #659 (line in Coconut source)
                part = _coconut_match_set_name_part  #659 (line in Coconut source)
                action = _coconut_match_set_name_action  #659 (line in Coconut source)
                options = _coconut_match_set_name_options  #659 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(action, authInfo=[_described(  #663 (line in Coconut source)
                    part,  #664 (line in Coconut source)
                    options,  #665 (line in Coconut source)
                    DocAuthentication(  #666 (line in Coconut source)
                        f"Authentication is by {part.tag}.", "Whatever proves who you are")),])  #667 (line in Coconut source)

        if not _coconut_match_check_5:  #670 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #670 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #670 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #670 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #670 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #670 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, Auth):  #670 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_49  #670 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_50  #670 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_51  #670 (line in Coconut source)
                    if not _coconut_match_kwargs:  #670 (line in Coconut source)
                        _coconut_match_check_5 = True  #670 (line in Coconut source)
            if _coconut_match_check_5:  #670 (line in Coconut source)
                part = _coconut_match_set_name_part  #670 (line in Coconut source)
                action = _coconut_match_set_name_action  #670 (line in Coconut source)
                options = _coconut_match_set_name_options  #670 (line in Coconut source)

                return _coconut_tail_call_of(_adding)(action, authInfo=[_described(  #674 (line in Coconut source)
                    part, options, _about_auths([_about_auth(way) for way in part.auths])),])  #675 (line in Coconut source)

        if not _coconut_match_check_5:  #677 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #677 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("action" not in _coconut_match_kwargs):  #677 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[1]  #677 (line in Coconut source)
                if not _coconut_match_kwargs:  #677 (line in Coconut source)
                    _coconut_match_check_5 = True  #677 (line in Coconut source)
            if _coconut_match_check_5:  #677 (line in Coconut source)
                action = _coconut_match_set_name_action  #677 (line in Coconut source)

                return action  #677 (line in Coconut source)



        if _coconut_match_check_5 is False:  #615 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _about_part', _coconut_match_args, _coconut_match_kwargs)  #615 (line in Coconut source)




if TYPE_CHECKING:  #680 (line in Coconut source)
    @_coconut_tco  #680 (line in Coconut source)
    def _about_auth(way: T.Any) -> (_coconut.typing.Tuple[str, str]):  #680 (line in Coconut source)
        """
    What to call one of an Auth's ways, and what it needs. For one of your own,
    define a static __authDocs__() method.
    """  #680 (line in Coconut source)

        _coconut_case_way_0 = way  #686 (line in Coconut source)
        if (defines)(_coconut_case_way_0, "__authDocs__"):  #686 (line in Coconut source)
            return method(_coconut_case_way_0, "__authDocs__")()  #686 (line in Coconut source)
        _coconut_case_way_1 = _coconut_sentinel  #687 (line in Coconut source)
        if _coconut_case_way_1 is JWT:  #687 (line in Coconut source)
            return ("JSON Web Tokens ([JWTs](https://en.wikipedia.org/wiki/JSON_Web_Token))",  #688 (line in Coconut source)
                "A JWT Token signed with this server's key")  #689 (line in Coconut source)
        _coconut_case_way_2 = _coconut_sentinel  #691 (line in Coconut source)
        if _coconut_case_way_2 is Cookie:  #691 (line in Coconut source)
            return ("[Cookies](https://en.wikipedia.org/wiki/HTTP_cookie)",  #692 (line in Coconut source)
                "Cookies automatically set by browsers, plus a header")  #693 (line in Coconut source)
        # (Haskell's says the same for this as for a Cookie)
        _coconut_case_way_3 = _coconut_sentinel  #696 (line in Coconut source)
        if _coconut_case_way_3 is BasicAuth:  #696 (line in Coconut source)
            return ("[Basic Authentication](https://en.wikipedia.org/wiki/Basic_access_authentication)",  #697 (line in Coconut source)
                "A name and a password")  #698 (line in Coconut source)
        _coconut_case_way_4 = _coconut_sentinel  #700 (line in Coconut source)
        return noInstance("OneDoc", _coconut_case_way_4)  #700 (line in Coconut source)


else:  #680 (line in Coconut source)
    @_coconut_tco  #680 (line in Coconut source)
    @_coconut_match_params('0 way', {"way": 'T.Any', "return": '(_coconut.typing.Tuple[str, str])'})  #680 (line in Coconut source)
    def _about_auth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #680 (line in Coconut source)
        """
    What to call one of an Auth's ways, and what it needs. For one of your own,
    define a static __authDocs__() method.
    """  #680 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #680 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #680 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #680 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #680 (line in Coconut source)
        if not _coconut_match_check_6:  #686 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #686 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #686 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #686 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_52  #686 (line in Coconut source)
                if not _coconut_match_kwargs:  #686 (line in Coconut source)
                    _coconut_match_check_6 = True  #686 (line in Coconut source)
            if _coconut_match_check_6:  #686 (line in Coconut source)
                way = _coconut_match_set_name_way  #686 (line in Coconut source)
                if (defines)(way, "__authDocs__"):  #686 (line in Coconut source)

                    return _coconut_tail_call_of(method(way, "__authDocs__"))()  #686 (line in Coconut source)
                else:  #686 (line in Coconut source)
                    _coconut_match_check_6 = False  #686 (line in Coconut source)

        if not _coconut_match_check_6:  #687 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #687 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #687 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #687 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_53  #687 (line in Coconut source)
                if not _coconut_match_kwargs:  #687 (line in Coconut source)
                    _coconut_match_check_6 = True  #687 (line in Coconut source)
            if _coconut_match_check_6:  #687 (line in Coconut source)
                way = _coconut_match_set_name_way  #687 (line in Coconut source)
                if way is JWT:  #687 (line in Coconut source)

                    return ("JSON Web Tokens ([JWTs](https://en.wikipedia.org/wiki/JSON_Web_Token))",  #688 (line in Coconut source)
                        "A JWT Token signed with this server's key")  #689 (line in Coconut source)
                else:  #687 (line in Coconut source)
                    _coconut_match_check_6 = False  #687 (line in Coconut source)

        if not _coconut_match_check_6:  #691 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #691 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #691 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #691 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_54  #691 (line in Coconut source)
                if not _coconut_match_kwargs:  #691 (line in Coconut source)
                    _coconut_match_check_6 = True  #691 (line in Coconut source)
            if _coconut_match_check_6:  #691 (line in Coconut source)
                way = _coconut_match_set_name_way  #691 (line in Coconut source)
                if way is Cookie:  #691 (line in Coconut source)

                    return ("[Cookies](https://en.wikipedia.org/wiki/HTTP_cookie)",  #692 (line in Coconut source)
                        "Cookies automatically set by browsers, plus a header")  #693 (line in Coconut source)

                else:  #691 (line in Coconut source)
                    _coconut_match_check_6 = False  #691 (line in Coconut source)

        if not _coconut_match_check_6:  #696 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #696 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #696 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #696 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_55  #696 (line in Coconut source)
                if not _coconut_match_kwargs:  #696 (line in Coconut source)
                    _coconut_match_check_6 = True  #696 (line in Coconut source)
            if _coconut_match_check_6:  #696 (line in Coconut source)
                way = _coconut_match_set_name_way  #696 (line in Coconut source)
                if way is BasicAuth:  #696 (line in Coconut source)

                    return ("[Basic Authentication](https://en.wikipedia.org/wiki/Basic_access_authentication)",  #697 (line in Coconut source)
                        "A name and a password")  #698 (line in Coconut source)
                else:  #696 (line in Coconut source)
                    _coconut_match_check_6 = False  #696 (line in Coconut source)

        if not _coconut_match_check_6:  #700 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #700 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #700 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #700 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_56  #700 (line in Coconut source)
                if not _coconut_match_kwargs:  #700 (line in Coconut source)
                    _coconut_match_check_6 = True  #700 (line in Coconut source)
            if _coconut_match_check_6:  #700 (line in Coconut source)
                way = _coconut_match_set_name_way  #700 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("OneDoc", way)  #700 (line in Coconut source)



        if _coconut_match_check_6 is False:  #680 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _about_auth', _coconut_match_args, _coconut_match_kwargs)  #680 (line in Coconut source)




if TYPE_CHECKING:  #703 (line in Coconut source)
    def _about_auths(ways: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> DocAuthentication:  #703 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((ways,)))  #705 (line in Coconut source)
        if _coconut.isinstance(ways, _coconut.abc.Sequence) and not _coconut.isinstance(ways, (_coconut.str, _coconut.bytes)) and _coconut.len(ways) == 1 and _coconut.bool():  #705 (line in Coconut source)
            _coconut_case_item_11 = ways[0]  # pyright: ignore[reportGeneralTypeIssues]  #705 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #705 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 2  #705 (line in Coconut source)
            _coconut_case_what_0 = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #705 (line in Coconut source)
            _coconut_case_needs_0 = _coconut_case_item_11[1]  # pyright: ignore[reportGeneralTypeIssues]  #705 (line in Coconut source)
            return DocAuthentication(  #705 (line in Coconut source)
                f"This part of the API is protected by {_coconut_case_what_0}", _coconut_case_needs_0)  #706 (line in Coconut source)
        return DocAuthentication(  #708 (line in Coconut source)
            "This part of the API is protected by the following authentication mechanisms:\n\n"  #709 (line in Coconut source)
            + " * " + "\n * ".join((what for what, _ in ways)),  #710 (line in Coconut source)
            "\nOne of the following:\n\n" + " * " + "\n * ".join((needs for _, needs in ways)))  #711 (line in Coconut source)


else:  #703 (line in Coconut source)
    @_coconut_match_params('0 ways', {"ways": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]', "return": 'DocAuthentication'})  #703 (line in Coconut source)
    def _about_auths(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #703 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #703 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #703 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #703 (line in Coconut source)
        if not _coconut_match_check_7:  #705 (line in Coconut source)
            if _coconut_match_args_len == 1:  #705 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #705 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_57) == 1):  #705 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57[0]  #705 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_58) == 2):  #705 (line in Coconut source)
                        _coconut_match_set_name_what = _coconut_match_temp_58[0]  #705 (line in Coconut source)
                        _coconut_match_set_name_needs = _coconut_match_temp_58[1]  #705 (line in Coconut source)
                        if not _coconut_match_kwargs:  #705 (line in Coconut source)
                            _coconut_match_check_7 = True  #705 (line in Coconut source)
            if _coconut_match_check_7:  #705 (line in Coconut source)
                what = _coconut_match_set_name_what  #705 (line in Coconut source)
                needs = _coconut_match_set_name_needs  #705 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #705 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(what, needs)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #705 (line in Coconut source)

                return DocAuthentication(  #705 (line in Coconut source)
                    f"This part of the API is protected by {what}", needs)  #706 (line in Coconut source)

        if not _coconut_match_check_7:  #708 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ways" in _coconut_match_kwargs)):  #708 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ways")  #708 (line in Coconut source)
                _coconut_match_set_name_ways = _coconut_match_temp_59  #708 (line in Coconut source)
                if not _coconut_match_kwargs:  #708 (line in Coconut source)
                    _coconut_match_check_7 = True  #708 (line in Coconut source)
            if _coconut_match_check_7:  #708 (line in Coconut source)
                ways = _coconut_match_set_name_ways  #708 (line in Coconut source)

                return DocAuthentication(  #708 (line in Coconut source)
                    "This part of the API is protected by the following authentication mechanisms:\n\n"  #709 (line in Coconut source)
                    + " * " + "\n * ".join((what for what, _ in ways)),  #710 (line in Coconut source)
                    "\nOne of the following:\n\n" + " * " + "\n * ".join((needs for _, needs in ways)))  #711 (line in Coconut source)



        if _coconut_match_check_7 is False:  #703 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _about_auths', _coconut_match_args, _coconut_match_kwargs)  #703 (line in Coconut source)




@_coconut_tco  #715 (line in Coconut source)
def _with_param(  #715 (line in Coconut source)
    part: T.Any,  #716 (line in Coconut source)
    action: Action,  #717 (line in Coconut source)
    options: DocOptions,  #718 (line in Coconut source)
    default: DocQueryParam  #719 (line in Coconut source)
    ) -> Action:  #720 (line in Coconut source)
    return _coconut_tail_call_of(_adding)(action, params=[_described(part, options, default),])  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_param)  #715 (line in Coconut source)


if TYPE_CHECKING:  #724 (line in Coconut source)
    @_coconut_tco  #724 (line in Coconut source)
    def _finished(end: T.Any, action: Action, options: DocOptions) -> Action:  #724 (line in Coconut source)

        _coconut_case_instance_10 = _coconut.instance_of(_A.Verb, _coconut.typing.cast(_A.Verb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #726 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_10):  #726 (line in Coconut source)
            _coconut_case_end_0 = end  #726 (line in Coconut source)
            return _with_result(_coconut_case_end_0.status, _coconut_case_end_0.contentTypes, _coconut_case_end_0.result, action, options)  #727 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(_A.NoContentVerb, _coconut.typing.cast(_A.NoContentVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #728 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_11):  #729 (line in Coconut source)
            _coconut_case_end_1 = end  #729 (line in Coconut source)
            return action._replace(response=Response(204))  #732 (line in Coconut source)
        # (Haskell's doesn't have these yet: the first result is the response, and there are notes on any others)
        _coconut_case_instance_12 = _coconut.instance_of(_A.UVerb, _coconut.typing.cast(_A.UVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #734 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_12):  #734 (line in Coconut source)
            _coconut_case_end_2 = end  #734 (line in Coconut source)
            (status, result), *others = _coconut_case_end_2.results.items()  #735 (line in Coconut source)
            return _adding(  #736 (line in Coconut source)
                _with_result(status, _coconut_case_end_2.contentTypes, result, action, options),  #737 (line in Coconut source)
                notes=[  #738 (line in Coconut source)
                    DocNote(f"Status code {code}", _examples(_coconut_case_end_2.contentTypes, tp, options))  #739 (line in Coconut source)
                    for code, tp in others])  #740 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(_A.StreamOf, _coconut.typing.cast(_A.StreamOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #743 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_13):  #747 (line in Coconut source)
            _coconut_case_end_3 = end  #747 (line in Coconut source)
            return action._replace(response=action.response._replace(  #747 (line in Coconut source)
                respStatus=_coconut_case_end_3.status, respTypes=allMime([_coconut_case_end_3.contentType,])))  #748 (line in Coconut source)
        return action  #750 (line in Coconut source)


else:  #724 (line in Coconut source)
    @_coconut_tco  #724 (line in Coconut source)
    @_coconut_match_params('0 end, action, options', {"end": 'T.Any', "action": 'Action', "options": 'DocOptions', "return": 'Action'})  #724 (line in Coconut source)
    def _finished(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #724 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #724 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #724 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #724 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #724 (line in Coconut source)
        if not _coconut_match_check_8:  #726 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #726 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #726 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #726 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #726 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #726 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_60, _A.Verb):  #726 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_60  #726 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_61  #726 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_62  #726 (line in Coconut source)
                    if not _coconut_match_kwargs:  #726 (line in Coconut source)
                        _coconut_match_check_8 = True  #726 (line in Coconut source)
            if _coconut_match_check_8:  #726 (line in Coconut source)
                end = _coconut_match_set_name_end  #726 (line in Coconut source)
                action = _coconut_match_set_name_action  #726 (line in Coconut source)
                options = _coconut_match_set_name_options  #726 (line in Coconut source)

                return _coconut_tail_call_of(_with_result)(end.status, end.contentTypes, end.result, action, options)  #727 (line in Coconut source)

        if not _coconut_match_check_8:  #728 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #728 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("end" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #728 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.NoContentVerb):  #728 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #728 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #728 (line in Coconut source)
                    if not _coconut_match_kwargs:  #728 (line in Coconut source)
                        _coconut_match_check_8 = True  #728 (line in Coconut source)
            if _coconut_match_check_8:  #728 (line in Coconut source)
                end = _coconut_match_set_name_end  #728 (line in Coconut source)
                action = _coconut_match_set_name_action  #728 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(response=Response(204))  #732 (line in Coconut source)


        if not _coconut_match_check_8:  #734 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #734 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("options" in _coconut_match_kwargs)):  #734 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #734 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #734 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("options")  #734 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_63, _A.UVerb):  #734 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_63  #734 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_64  #734 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_65  #734 (line in Coconut source)
                    if not _coconut_match_kwargs:  #734 (line in Coconut source)
                        _coconut_match_check_8 = True  #734 (line in Coconut source)
            if _coconut_match_check_8:  #734 (line in Coconut source)
                end = _coconut_match_set_name_end  #734 (line in Coconut source)
                action = _coconut_match_set_name_action  #734 (line in Coconut source)
                options = _coconut_match_set_name_options  #734 (line in Coconut source)

                (status, result), *others = end.results.items()  #735 (line in Coconut source)
                return _coconut_tail_call_of(_adding)(  #736 (line in Coconut source)
                    _with_result(status, end.contentTypes, result, action, options),  #737 (line in Coconut source)
                    notes=[  #738 (line in Coconut source)
                        DocNote(f"Status code {code}", _examples(end.contentTypes, tp, options))  #739 (line in Coconut source)
                        for code, tp in others])  #740 (line in Coconut source)

        if not _coconut_match_check_8:  #743 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #743 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("end" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs):  #743 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.StreamOf):  #743 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #743 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_args[1]  #743 (line in Coconut source)
                    if not _coconut_match_kwargs:  #743 (line in Coconut source)
                        _coconut_match_check_8 = True  #743 (line in Coconut source)
            if _coconut_match_check_8:  #743 (line in Coconut source)
                end = _coconut_match_set_name_end  #743 (line in Coconut source)
                action = _coconut_match_set_name_action  #743 (line in Coconut source)

                return _coconut_tail_call_of(action._replace)(response=action.response._replace(  #747 (line in Coconut source)
                    respStatus=end.status, respTypes=allMime([end.contentType,])))  #748 (line in Coconut source)

        if not _coconut_match_check_8:  #750 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #750 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("action" not in _coconut_match_kwargs):  #750 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[1]  #750 (line in Coconut source)
                if not _coconut_match_kwargs:  #750 (line in Coconut source)
                    _coconut_match_check_8 = True  #750 (line in Coconut source)
            if _coconut_match_check_8:  #750 (line in Coconut source)
                action = _coconut_match_set_name_action  #750 (line in Coconut source)

                return action  #750 (line in Coconut source)



        if _coconut_match_check_8 is False:  #724 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished', _coconut_match_args, _coconut_match_kwargs)  #724 (line in Coconut source)




@_coconut_tco  #753 (line in Coconut source)
def _with_result(  #753 (line in Coconut source)
    status: int,  #754 (line in Coconut source)
    ctypes: ContentTypes,  #755 (line in Coconut source)
    result: T.Any,  #756 (line in Coconut source)
    action: Action,  #757 (line in Coconut source)
    options: DocOptions  #758 (line in Coconut source)
    ) -> Action:  #759 (line in Coconut source)
    return _coconut_tail_call_of(action._replace)(response=action.response._replace(  #759 (line in Coconut source)
        respStatus=status,  #760 (line in Coconut source)
        respTypes=allMime(ctypes),  #761 (line in Coconut source)
        respBody=sampleByteStrings(ctypes, _body_type(result))[:options.maxSamples],  #762 (line in Coconut source)
        respHeaders=[  #763 (line in Coconut source)
            _sample_header(header) for header in result.headers  #764 (line in Coconut source)
        ] if (isinstance)(result, HeadersOf) else []))  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_result)  #753 (line in Coconut source)


def _body_type(result: T.Any) -> T.Any:  #769 (line in Coconut source)
    return (result.result if (isinstance)(result, HeadersOf) else result)  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_type)  #769 (line in Coconut source)


def _examples(ctypes: ContentTypes, result: T.Any, options: DocOptions) -> _coconut.typing.Sequence[str]:  #774 (line in Coconut source)
    return ["\n".join(  #775 (line in Coconut source)
            _format_bodies(  #776 (line in Coconut source)
                FirstContentType(),  #777 (line in Coconut source)
                sampleByteStrings(ctypes, _body_type(result))[:options.maxSamples])  #778 (line in Coconut source)
        ).rstrip(),]  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_examples)  #774 (line in Coconut source)


class PrettyJSON(JSON):  #784 (line in Coconut source)
    """
    data PrettyJSON
    -- JSON on several lines
    """  #788 (line in Coconut source)

    @staticmethod  #790 (line in Coconut source)
    @_coconut_tco  #791 (line in Coconut source)
    def mimeRender(x: T.Any) -> bytes:  #791 (line in Coconut source)
        return _coconut_tail_call_of(encodePretty)(x)  #791 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #791 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #791 (line in Coconut source)

@_coconut_tco  #794 (line in Coconut source)
def pretty(api: Api[T.Any, T.Any]) -> Api[T.Any, T.Any]:  #794 (line in Coconut source)
    """
    pretty :: Proxy api -> Proxy (Pretty api)
    -- the same API, whose JSON is easier to read: markdown(docs(pretty(api)))
    """  #798 (line in Coconut source)
    return _coconut_tail_call_of(Several)(tuple(  #799 (line in Coconut source)
        (Under(tuple(map(_pretty_part, route.parts)), _pretty_part(route.endpoint))  #800 (line in Coconut source)
        for route in routesOf(api))))  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretty)  #794 (line in Coconut source)


@_coconut_tco  #805 (line in Coconut source)
def _pretty_part(part: T.Any) -> T.Any:  #805 (line in Coconut source)
    if ((isinstance)(part, (_A.ReqBodyOf, _A.Verb, _A.UVerb))):  #807 (line in Coconut source)
        return _coconut_tail_call_of(part._replace)(contentTypes=[PrettyJSON if ctype is JSON else ctype for ctype in part.contentTypes])  #806 (line in Coconut source)
    return part  #808 (line in Coconut source)


# Markdown:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pretty_part)  #805 (line in Coconut source)


@deriving(Ord, Read, Enum, Bounded)  #814 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ShowContentTypes'))  #815 (line in Coconut source)
class _coconut_union_ShowContentTypes(_coconut.union_base):  #815 (line in Coconut source)
    """
    data ShowContentTypes = AllContentTypes | FirstContentType
    -- whether to say every content type that an example is the same in
    """  #819 (line in Coconut source)
    __slots__ = ()  #815 (line in Coconut source)
    if TYPE_CHECKING:  #815 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AllContentTypes], _coconut.typing.Type[FirstContentType]], ...]]'  #815 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ShowContentTypes]]'  #815 (line in Coconut source)
    else:  #815 (line in Coconut source)
        _coconut_union_variants = ('AllContentTypes', 'FirstContentType')  #815 (line in Coconut source)
class AllContentTypes(_coconut_union_ShowContentTypes, _coconut.collections.namedtuple("AllContentTypes", ()), _coconut.union_variant):  #820 (line in Coconut source)
    __slots__ = ()  #820 (line in Coconut source)
    _coconut_is_data = True  #820 (line in Coconut source)
    __match_args__ = ()  #820 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #820 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #820 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #820 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #820 (line in Coconut source)
    def __eq__(self, other):  #820 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #820 (line in Coconut source)
    def __hash__(self):  #820 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #820 (line in Coconut source)
    if not TYPE_CHECKING:  #820 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #820 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #820 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #820 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #820 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #820 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #820 (line in Coconut source)

class FirstContentType(_coconut_union_ShowContentTypes, _coconut.collections.namedtuple("FirstContentType", ()), _coconut.union_variant):  #821 (line in Coconut source)
    __slots__ = ()  #821 (line in Coconut source)
    _coconut_is_data = True  #821 (line in Coconut source)
    __match_args__ = ()  #821 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #821 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #821 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #821 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #821 (line in Coconut source)
    def __eq__(self, other):  #821 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #821 (line in Coconut source)
    def __hash__(self):  #821 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #821 (line in Coconut source)
    if not TYPE_CHECKING:  #821 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #821 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #821 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #821 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #821 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #821 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #821 (line in Coconut source)



if TYPE_CHECKING:  #815 (line in Coconut source)
    ShowContentTypes: _coconut.typing.TypeAlias = AllContentTypes | FirstContentType  #815 (line in Coconut source)
else:  #815 (line in Coconut source)
    _coconut_union_ShowContentTypes.__union_variants__ = (AllContentTypes, FirstContentType)  #815 (line in Coconut source)
    _coconut_union_ShowContentTypes.__union__ = _coconut_union_ShowContentTypes  #815 (line in Coconut source)
    ShowContentTypes = _coconut_union_ShowContentTypes  #815 (line in Coconut source)

class RenderingOptions(_coconut.NamedTuple("RenderingOptions", [("requestExamples", 'ShowContentTypes'), ("responseExamples", 'ShowContentTypes'), ("notesHeading", 'Maybe[str]'), ("renderCurlBasePath", 'Maybe[str]')])):  #824 (line in Coconut source)
    """
    data RenderingOptions = RenderingOptions {_requestExamples :: ShowContentTypes, _responseExamples :: ShowContentTypes, _notesHeading :: Maybe String, _renderCurlBasePath :: Maybe String}
    -- with a renderCurlBasePath, such as Just("http://localhost:8080"), there are
    --  commands to try
    """  #834 (line in Coconut source)


    #: defRenderingOptions :: RenderingOptions
    __slots__ = ()  #824 (line in Coconut source)
    _coconut_is_data = True  #824 (line in Coconut source)
    __match_args__ = ('requestExamples', 'responseExamples', 'notesHeading', 'renderCurlBasePath')  #824 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #824 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #824 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #824 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #824 (line in Coconut source)
    def __eq__(self, other):  #824 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #824 (line in Coconut source)
    def __hash__(self):  #824 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #824 (line in Coconut source)
    if not TYPE_CHECKING:  #824 (line in Coconut source)
        requestExamples: ShowContentTypes  #824 (line in Coconut source)
        responseExamples: ShowContentTypes  #824 (line in Coconut source)
        notesHeading: Maybe[str]  #824 (line in Coconut source)
        renderCurlBasePath: Maybe[str]  #824 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #824 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #824 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #824 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #824 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #824 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requestExamples, responseExamples, notesHeading, renderCurlBasePath,) = _coconut.data_field_getters(4)  #824 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #824 (line in Coconut source)
    def __new__(cls,  #824 (line in Coconut source)
        requestExamples: ShowContentTypes=AllContentTypes(),  #825 (line in Coconut source)
        responseExamples: ShowContentTypes=AllContentTypes(),  #826 (line in Coconut source)
        notesHeading: Maybe[str]=nothing,  #827 (line in Coconut source)
        renderCurlBasePath: Maybe[str]=nothing):  #828 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (requestExamples, responseExamples, notesHeading, renderCurlBasePath))  #824 (line in Coconut source)
    if not TYPE_CHECKING:  #824 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #824 (line in Coconut source)
        _field_defaults = {"requestExamples": __new__.__defaults__[0], "responseExamples": __new__.__defaults__[1], "notesHeading": __new__.__defaults__[2], "renderCurlBasePath": __new__.__defaults__[3]}  #824 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requestExamples', 'responseExamples', 'notesHeading', 'renderCurlBasePath'))  #824 (line in Coconut source)

defRenderingOptions: RenderingOptions = RenderingOptions()  #838 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #838 (line in Coconut source)


@_coconut_tco  #841 (line in Coconut source)
def markdown(api: API) -> str:  #841 (line in Coconut source)
    """
    markdown :: API -> String
    """  #844 (line in Coconut source)
    return _coconut_tail_call_of(markdownWith)(defRenderingOptions, api)  #845 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(markdown)  #841 (line in Coconut source)


def markdownWith(options: RenderingOptions, api: API) -> str:  #848 (line in Coconut source)
    """
    markdownWith :: RenderingOptions -> API -> String
    """  #851 (line in Coconut source)
    return "".join((line + "\n" for line in (*(  #852 (line in Coconut source)
            line  #854 (line in Coconut source)
            for intro in api.apiIntros  #855 (line in Coconut source)
            for line in _section("## " + intro.introTitle, _paragraphs(intro.introBody))), *(  #856 (line in Coconut source)
            line  #859 (line in Coconut source)
            for endpoint, action in sorted(api.apiEndpoints.items(), key=_coconut.operator.itemgetter((0)))  #860 (line in Coconut source)
            for line in _endpoint(options, endpoint, action)))))  #861 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(markdownWith)  #848 (line in Coconut source)


def _section(title: str, lines: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #866 (line in Coconut source)
    return [title, "", *lines, ""]  #866 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_section)  #866 (line in Coconut source)


@_coconut_tco  #869 (line in Coconut source)
def _section_of(title: str, lines: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #869 (line in Coconut source)
    """A section, if there's anything in it."""  #870 (line in Coconut source)
    if lines:  #871 (line in Coconut source)
        return _coconut_tail_call_of(_section)(title, lines)  #871 (line in Coconut source)
    return []  #871 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_section_of)  #869 (line in Coconut source)


@_coconut_tco  #874 (line in Coconut source)
def _paragraphs(paragraphs: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #874 (line in Coconut source)
    if paragraphs:  #875 (line in Coconut source)
        return _coconut_tail_call_of("\n\n".join(paragraphs).split)("\n")  #875 (line in Coconut source)
    return []  #875 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraphs)  #874 (line in Coconut source)


def _endpoint(options: RenderingOptions, endpoint: Endpoint, action: Action) -> _coconut.typing.Sequence[str]:  #879 (line in Coconut source)
    _coconut_where_verb_0 = endpoint.method.decode()  #905 (line in Coconut source)


    return [f"## {_coconut_where_verb_0} {showPath(endpoint.path)}",  #880 (line in Coconut source)
        "",  #881 (line in Coconut source)
        *_notes(options, action.notes),  #882 (line in Coconut source)
        *_auth(action.authInfo),  #883 (line in Coconut source)
        *_section_of(  #884 (line in Coconut source)
            "### Captures:",  #885 (line in Coconut source)
            [f"- *{cap.capSymbol}*: {cap.capDesc}" for cap in action.captures]),  #886 (line in Coconut source)
        *_section_of("### Headers:", [  #888 (line in Coconut source)
            f"- This endpoint is sensitive to the value of the **{name.original.decode()}** HTTP header."  #889 (line in Coconut source)
            for name, _ in action.headers]),  #890 (line in Coconut source)
        *_section_of(  #892 (line in Coconut source)
            f"### {_coconut_where_verb_0} Parameters:",  #893 (line in Coconut source)
            [line for param in action.params for line in _param(_coconut_where_verb_0, param)]),  #894 (line in Coconut source)
        *maybe([],  #896 (line in Coconut source)
            lambda frag: _section("### Fragment:", [f"- *{frag.fragSymbol}*: {frag.fragDesc}",]),  #898 (line in Coconut source)
            action.fragment),  #899 (line in Coconut source)
        *_request(options, action),  #901 (line in Coconut source)
        *_response(options, action.response),  #902 (line in Coconut source)
        *maybe([], lambda base: _curl(base, endpoint, action), options.renderCurlBasePath)]  #903 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_endpoint)  #879 (line in Coconut source)


@_coconut_tco  #908 (line in Coconut source)
def _notes(options: RenderingOptions, notes: _coconut.typing.Sequence[DocNote]) -> _coconut.typing.Sequence[str]:  #908 (line in Coconut source)
    _coconut_where_lines_0 = lambda level: [  #913 (line in Coconut source)
        line  #914 (line in Coconut source)
        for note in notes  #915 (line in Coconut source)
        for line in _section(f"{level} {note.noteTitle}", _paragraphs(note.noteBody))]  #916 (line in Coconut source)


    return _coconut_tail_call_of(maybe)(  #908 (line in Coconut source)
        _coconut_where_lines_0("###"),  #909 (line in Coconut source)
        lambda heading: [f"### {heading}", "", *_coconut_where_lines_0("####")] if notes else [],  #910 (line in Coconut source)
        options.notesHeading)  #911 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_notes)  #908 (line in Coconut source)


def _auth(infos: _coconut.typing.Sequence[DocAuthentication]) -> _coconut.typing.Sequence[str]:  #920 (line in Coconut source)
    return [*_section("### Authentication", [info.authIntro for info in infos]),  #921 (line in Coconut source)
        "Clients must supply the following data",  #922 (line in Coconut source)
        "",  #923 (line in Coconut source)
        *(info.authDataRequired for info in infos),  #924 (line in Coconut source)
        ""  #925 (line in Coconut source)
        ] if infos else []  #926 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_auth)  #920 (line in Coconut source)


def _param(verb: str, param: DocQueryParam) -> _coconut.typing.Sequence[str]:  #929 (line in Coconut source)
    return [f"- {param.paramName}", *(  #930 (line in Coconut source)
            [f"     - **Values**: *{', '.join(param.paramValues)}*",]  #932 (line in Coconut source)
            if param.paramValues  #933 (line in Coconut source)
            else []),  #934 (line in Coconut source)
        f"     - **Description**: {param.paramDesc}", *([  #936 (line in Coconut source)
            f"     - This parameter is a **list**. All {verb} parameters with the name {param.paramName}[]"  #938 (line in Coconut source)
            + " will forward their values in a list to the handler.",  #939 (line in Coconut source)
        ] if param.paramKind == List() else []), *([  #940 (line in Coconut source)
            "     - This parameter is a **flag**. This means no value is expected to be associated to this parameter.",  #942 (line in Coconut source)
        ] if param.paramKind == Flag() else []),  #943 (line in Coconut source)
        ""]  #944 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param)  #929 (line in Coconut source)


def _request(options: RenderingOptions, action: Action) -> _coconut.typing.Sequence[str]:  #948 (line in Coconut source)
    return ["### Request:",  #949 (line in Coconut source)
        "",  #950 (line in Coconut source)
        *_format_types(action.rqtypes),  #951 (line in Coconut source)
        *_format_bodies(options.requestExamples, action.rqbody)  #952 (line in Coconut source)
        ] if action.rqtypes or action.rqbody else []  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request)  #948 (line in Coconut source)


def _response(options: RenderingOptions, res: Response) -> _coconut.typing.Sequence[str]:  #956 (line in Coconut source)
    return ["### Response:",  #957 (line in Coconut source)
        "",  #958 (line in Coconut source)
        f"- Status code {res.respStatus}",  #959 (line in Coconut source)
        fr"- Headers: {show([(name.original.decode(), given.decode()) for name, given in res.respHeaders])}",  #960 (line in Coconut source)
        "",  #961 (line in Coconut source)
        *_format_types(res.respTypes),  #962 (line in Coconut source)
        *_format_body_of(options, res.respBody)]  #963 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_response)  #956 (line in Coconut source)


if TYPE_CHECKING:  #967 (line in Coconut source)
    @_coconut_tco  #967 (line in Coconut source)
    def _format_body_of(options: RenderingOptions, bodies: _coconut.typing.Sequence[_Body]) -> _coconut.typing.Sequence[str]:  #967 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((bodies,)))  #969 (line in Coconut source)
        if _coconut.isinstance(bodies, _coconut.abc.Sequence) and not _coconut.isinstance(bodies, (_coconut.str, _coconut.bytes)) and _coconut.len(bodies) == 0:  #969 (line in Coconut source)
            return ["- No response body", ""]  #969 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bodies,)))  #970 (line in Coconut source)
        if _coconut.isinstance(bodies, _coconut.abc.Sequence) and not _coconut.isinstance(bodies, (_coconut.str, _coconut.bytes)) and _coconut.len(bodies) == 1 and _coconut.bool():  #970 (line in Coconut source)
            _coconut_case_item_12 = bodies[0]  # pyright: ignore[reportGeneralTypeIssues]  #970 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #970 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 3  #970 (line in Coconut source)
            _coconut_case_item_13 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #970 (line in Coconut source)
            assert _coconut_case_item_13 == ""  #970 (line in Coconut source)
            media = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #970 (line in Coconut source)
            body = _coconut_case_item_12[2]  # pyright: ignore[reportGeneralTypeIssues]  #970 (line in Coconut source)
            return ["- Response body as below.", *_contents(media, body)]  #970 (line in Coconut source)
        return _format_bodies(options.responseExamples, bodies)  #971 (line in Coconut source)


else:  #967 (line in Coconut source)
    @_coconut_tco  #967 (line in Coconut source)
    @_coconut_match_params('0 options, bodies', {"options": 'RenderingOptions', "bodies": '_coconut.typing.Sequence[_Body]', "return": '_coconut.typing.Sequence[str]'})  #967 (line in Coconut source)
    def _format_body_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #967 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #967 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #967 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #967 (line in Coconut source)
        if not _coconut_match_check_9:  #969 (line in Coconut source)
            if _coconut_match_args_len == 2:  #969 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1]  #969 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list) or _coconut.isinstance(_coconut_match_temp_66, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_66) == 0):  #969 (line in Coconut source)
                    if not _coconut_match_kwargs:  #969 (line in Coconut source)
                        _coconut_match_check_9 = True  #969 (line in Coconut source)
            if _coconut_match_check_9:  #969 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_66, _coconut.str_like_types)):  #969 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #969 (line in Coconut source)

                return ["- No response body", ""]  #969 (line in Coconut source)

        if not _coconut_match_check_9:  #970 (line in Coconut source)
            if _coconut_match_args_len == 2:  #970 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1]  #970 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) == 1):  #970 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_temp_67[0]  #970 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) == 3) and (_coconut_match_temp_68[0] == ""):  #970 (line in Coconut source)
                        _coconut_match_set_name_media = _coconut_match_temp_68[1]  #970 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_68[2]  #970 (line in Coconut source)
                        if not _coconut_match_kwargs:  #970 (line in Coconut source)
                            _coconut_match_check_9 = True  #970 (line in Coconut source)
            if _coconut_match_check_9:  #970 (line in Coconut source)
                media = _coconut_match_set_name_media  #970 (line in Coconut source)
                body = _coconut_match_set_name_body  #970 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #970 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [("", media, body)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #970 (line in Coconut source)

                return ["- Response body as below.", *_contents(media, body)]  #970 (line in Coconut source)

        if not _coconut_match_check_9:  #971 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bodies" in _coconut_match_kwargs)):  #971 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #971 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bodies")  #971 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_69  #971 (line in Coconut source)
                _coconut_match_set_name_bodies = _coconut_match_temp_70  #971 (line in Coconut source)
                if not _coconut_match_kwargs:  #971 (line in Coconut source)
                    _coconut_match_check_9 = True  #971 (line in Coconut source)
            if _coconut_match_check_9:  #971 (line in Coconut source)
                options = _coconut_match_set_name_options  #971 (line in Coconut source)
                bodies = _coconut_match_set_name_bodies  #971 (line in Coconut source)

                return _coconut_tail_call_of(_format_bodies)(options.responseExamples, bodies)  #971 (line in Coconut source)



        if _coconut_match_check_9 is False:  #967 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_body_of', _coconut_match_args, _coconut_match_kwargs)  #967 (line in Coconut source)




@_coconut_tco  #974 (line in Coconut source)
def _shown_media(media: MediaType) -> str:  #974 (line in Coconut source)
    return _coconut_tail_call_of(renderHeader(media).decode)()  #974 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_media)  #974 (line in Coconut source)


@_coconut_tco  #977 (line in Coconut source)
def _format_types(types: _coconut.typing.Sequence[MediaType]) -> _coconut.typing.Sequence[str]:  #977 (line in Coconut source)
    if types:  #982 (line in Coconut source)
        return _coconut_tail_call_of(_section)(  #978 (line in Coconut source)
                "- Supported content types are:",  #979 (line in Coconut source)
                [f"    - `{_shown_media(media)}`" for media in types])  #980 (line in Coconut source)
    return []  #982 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_types)  #977 (line in Coconut source)


def _format_bodies(shown: ShowContentTypes, bodies: _coconut.typing.Sequence[_Body]) -> _coconut.typing.Sequence[str]:  #987 (line in Coconut source)
    """Each example once, with all of the types that it's the same in."""  #988 (line in Coconut source)
    return [  #989 (line in Coconut source)
        line  #990 (line in Coconut source)
        for (about, body), medias in collectby(  #991 (line in Coconut source)
            lambda body: (body[0], body[2]), bodies, value_func=_coconut.operator.itemgetter((1))  #992 (line in Coconut source)
        ).items()  #993 (line in Coconut source)
        for line in (  #994 (line in Coconut source)
            "- {} ({}):".format(  #995 (line in Coconut source)
                about or "Example",  #996 (line in Coconut source)
                ", ".join((f"`{_shown_media(media)}`" for media in (  #997 (line in Coconut source)
                    medias if shown == AllContentTypes() else medias[:1])))),  #998 (line in Coconut source)
            *_contents(medias[0], body))]  #1001 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_bodies)  #987 (line in Coconut source)


_LANGUAGES = frozendict({  #1006 (line in Coconut source)
    "text/html": "html",  #1007 (line in Coconut source)
    "application/xml": "xml",  #1008 (line in Coconut source)
    "text/xml": "xml",  #1009 (line in Coconut source)
    "application/json": "json",  #1010 (line in Coconut source)
    "application/javascript": "javascript",  #1011 (line in Coconut source)
    "text/css": "css"})  #1012 (line in Coconut source)


def _contents(media: MediaType, body: bytes) -> _coconut.typing.Sequence[str]:  #1016 (line in Coconut source)
    return ["",  #1017 (line in Coconut source)
        "```" + _LANGUAGES.get(_shown_media(media).split(";")[0], ""),  #1018 (line in Coconut source)
        body.decode("utf-8", "replace"),  #1019 (line in Coconut source)
        "```",  #1020 (line in Coconut source)
        ""]  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #1016 (line in Coconut source)


@_coconut_tco  #1025 (line in Coconut source)
def _curl(  #1025 (line in Coconut source)
    base: str,  #1026 (line in Coconut source)
    endpoint: Endpoint,  #1027 (line in Coconut source)
    action: Action) -> _coconut.typing.Sequence[str]:  #1028 (line in Coconut source)
    return _coconut_tail_call_of(_section)("### Sample Request:", [  #1029 (line in Coconut source)
        "```bash",  #1030 (line in Coconut source)
        " \\\n".join([  #1031 (line in Coconut source)
            f"curl -X{endpoint.method.decode()}", *(  #1032 (line in Coconut source)
                f"  -H {_quoted(f'Content-Type: {_shown_media(media)}')}"  #1034 (line in Coconut source)
                for _, media, _ in action.rqbody[:1]), *(  #1035 (line in Coconut source)
                f"  -H {_quoted(f'{name.original.decode()}: {given.decode()}')}"  #1038 (line in Coconut source)
                for name, given in action.headers),  #1039 (line in Coconut source)
            *(f"  -d {_quoted(body.decode())}" for _, _, body in action.rqbody[:1]),  #1041 (line in Coconut source)
            f"  {base}{showPath(endpoint.path)}"]),  #1042 (line in Coconut source)
        "```"])  #1044 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_curl)  #1025 (line in Coconut source)


def _quoted(s: str) -> str:  #1048 (line in Coconut source)
    return ('"' + "".join(("\\" + c if c in '"\\$`' else c for c in s)) + '"')  #1049 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #1048 (line in Coconut source)


__all__ = [  #1053 (line in Coconut source)
    "docsFor",  #1054 (line in Coconut source)
    "docs",  #1055 (line in Coconut source)
    "pretty",  #1056 (line in Coconut source)
    "PrettyJSON",  #1057 (line in Coconut source)
    "markdown",  #1058 (line in Coconut source)
    "markdownWith",  #1059 (line in Coconut source)
    "RenderingOptions",  #1060 (line in Coconut source)
    "defRenderingOptions",  #1061 (line in Coconut source)
    "ShowContentTypes",  #1062 (line in Coconut source)
    "AllContentTypes",  #1063 (line in Coconut source)
    "FirstContentType",  #1064 (line in Coconut source)
    "docsWith",  #1065 (line in Coconut source)
    "docsWithIntros",  #1066 (line in Coconut source)
    "docsWithOptions",  #1067 (line in Coconut source)
    "ExtraInfo",  #1068 (line in Coconut source)
    "extraInfo",  #1069 (line in Coconut source)
    "DocOptions",  #1070 (line in Coconut source)
    "defaultDocOptions",  #1071 (line in Coconut source)
    "Samples",  #1072 (line in Coconut source)
    "toSamples",  #1073 (line in Coconut source)
    "toSample",  #1074 (line in Coconut source)
    "noSamples",  #1075 (line in Coconut source)
    "singleSample",  #1076 (line in Coconut source)
    "samples",  #1077 (line in Coconut source)
    "sampleByteString",  #1078 (line in Coconut source)
    "sampleByteStrings",  #1079 (line in Coconut source)
    "Endpoint",  #1080 (line in Coconut source)
    "defEndpoint",  #1081 (line in Coconut source)
    "showPath",  #1082 (line in Coconut source)
    "API",  #1083 (line in Coconut source)
    "emptyAPI",  #1084 (line in Coconut source)
    "DocAuthentication",  #1085 (line in Coconut source)
    "DocCapture",  #1086 (line in Coconut source)
    "DocQueryParam",  #1087 (line in Coconut source)
    "ParamKind",  #1088 (line in Coconut source)
    "Normal",  #1089 (line in Coconut source)
    "List",  #1090 (line in Coconut source)
    "Flag",  #1091 (line in Coconut source)
    "DocFragment",  #1092 (line in Coconut source)
    "DocNote",  #1093 (line in Coconut source)
    "DocIntro",  #1094 (line in Coconut source)
    "Response",  #1095 (line in Coconut source)
    "combineResponse",  #1096 (line in Coconut source)
    "defResponse",  #1097 (line in Coconut source)
    "Action",  #1098 (line in Coconut source)
    "combineAction",  #1099 (line in Coconut source)
    "defAction",  #1100 (line in Coconut source)
    "single"]  #1101 (line in Coconut source)
