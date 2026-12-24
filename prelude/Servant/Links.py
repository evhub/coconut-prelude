#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf78ed661

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../prelude-source/Servant/Links.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.Links: links to an API's routes, that can't be to anything else.

    user = "users" / Capture("id", int) / Get([JSON], User)
    api = user | ...

    toUrlPiece(safeLink(api, user)(3)) == "users/3"

A link is a function of the route's arguments, if it has any that are part of
its URL.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.instances import defines  #15 (line in Coconut source)
from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.instances import noInstance  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Network.URI import URI  #17 (line in Coconut source)
from prelude.Network.URI import escapeURIString  #17 (line in Coconut source)
from prelude.Network.URI import isUnreserved  #17 (line in Coconut source)
from prelude.Network.URI import uriToString  #17 (line in Coconut source)
import prelude.Servant.API.Internal as _A  #18 (line in Coconut source)
from prelude.Servant.API.Internal import Api  #19 (line in Coconut source)
from prelude.Servant.API.Internal import eachRoute  #19 (line in Coconut source)
from prelude.Servant.API.Internal import routesOf  #19 (line in Coconut source)
from prelude.Servant.API.Modifiers import isRequired  #20 (line in Coconut source)
from prelude.Web.HttpApiData import toQueryParam  #21 (line in Coconut source)
import prelude.Web.HttpApiData as _Data  #22 (line in Coconut source)


class _coconut_union_Param(_coconut.union_base):  #25 (line in Coconut source)
    """
    data Param = SingleParam String Text | ArrayElemParam String Text | FlagParam String
    """  #28 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SingleParam], _coconut.typing.Type[ArrayElemParam], _coconut.typing.Type[FlagParam]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Param]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('SingleParam', 'ArrayElemParam', 'FlagParam')  #25 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Param'))(_coconut_union_Param)  #25 (line in Coconut source)
class SingleParam(_coconut_union_Param, _coconut.typing.NamedTuple("SingleParam", [("name", 'str'), ("value", 'str')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('name', 'value')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        name: str  #29 (line in Coconut source)
        value: str  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #29 (line in Coconut source)
class ArrayElemParam(_coconut_union_Param, _coconut.typing.NamedTuple("ArrayElemParam", [("name", 'str'), ("value", 'str')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('name', 'value')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        name: str  #30 (line in Coconut source)
        value: str  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #30 (line in Coconut source)
class FlagParam(_coconut_union_Param, _coconut.typing.NamedTuple("FlagParam", [("name", 'str')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('name',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        name: str  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #31 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    Param = SingleParam | ArrayElemParam | FlagParam  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_Param.__union_variants__ = (SingleParam, ArrayElemParam, FlagParam)  #25 (line in Coconut source)
    _coconut_union_Param.__union__ = _coconut_union_Param  #25 (line in Coconut source)
    Param = _coconut_union_Param  #25 (line in Coconut source)

class _coconut_union_LinkArrayElementStyle(_coconut.union_base):  #34 (line in Coconut source)
    """
    data LinkArrayElementStyle = LinkArrayElementBracket | LinkArrayElementPlain
    -- foo[]=1&foo[]=2, or foo=1&foo=2
    """  #38 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LinkArrayElementBracket], _coconut.typing.Type[LinkArrayElementPlain]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LinkArrayElementStyle]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('LinkArrayElementBracket', 'LinkArrayElementPlain')  #34 (line in Coconut source)
_coconut.class_named(_coconut_py_str('LinkArrayElementStyle'))(_coconut_union_LinkArrayElementStyle)  #34 (line in Coconut source)
class LinkArrayElementBracket(_coconut_union_LinkArrayElementStyle, _coconut.collections.namedtuple("LinkArrayElementBracket", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class LinkArrayElementPlain(_coconut_union_LinkArrayElementStyle, _coconut.collections.namedtuple("LinkArrayElementPlain", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)



if TYPE_CHECKING:  #34 (line in Coconut source)
    LinkArrayElementStyle = LinkArrayElementBracket | LinkArrayElementPlain  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_LinkArrayElementStyle.__union_variants__ = (LinkArrayElementBracket, LinkArrayElementPlain)  #34 (line in Coconut source)
    _coconut_union_LinkArrayElementStyle.__union__ = _coconut_union_LinkArrayElementStyle  #34 (line in Coconut source)
    LinkArrayElementStyle = _coconut_union_LinkArrayElementStyle  #34 (line in Coconut source)

class Link(_coconut.typing.NamedTuple("Link", [("linkSegments", 'T.Tuple[str, ...]'), ("linkQueryParams", 'T.Tuple[Param, ...]'), ("linkFragment", 'Maybe[str]')])):  #43 (line in Coconut source)
    """
    data Link = Link {linkSegments :: [String], linkQueryParams :: [Param], linkFragment :: Maybe String}
    -- a link that starts from where the API is. toUrlPiece and toHeader turn it
    --  into text, and linkURI into a URI. (Its segments are already escaped.)
    """  #52 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('linkSegments', 'linkQueryParams', 'linkFragment')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        linkSegments: T.Tuple[str, ...]  #43 (line in Coconut source)
        linkQueryParams: T.Tuple[Param, ...]  #43 (line in Coconut source)
        linkFragment: Maybe[str]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (linkSegments, linkQueryParams, linkFragment,) = _coconut.data_field_getters(3)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    def __new__(cls,  #43 (line in Coconut source)
        linkSegments: T.Tuple[str, ...]=(),  #44 (line in Coconut source)
        linkQueryParams: T.Tuple[Param, ...]=(),  #45 (line in Coconut source)
        linkFragment: Maybe[str]=nothing):  #46 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (linkSegments, linkQueryParams, linkFragment))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #43 (line in Coconut source)
        _field_defaults = {"linkSegments": __new__.__defaults__[0], "linkQueryParams": __new__.__defaults__[1], "linkFragment": __new__.__defaults__[2]}  #43 (line in Coconut source)

    @_coconut_tco  #54 (line in Coconut source)
    def __toUrlPiece__(self) -> str:  #54 (line in Coconut source)
        return _coconut_tail_call_of(uriToString(ident, linkURI(self)))("")  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('linkSegments', 'linkQueryParams', 'linkFragment'))  #54 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def _escape(s: str) -> str:  #57 (line in Coconut source)
    return _coconut_tail_call_of(escapeURIString)(isUnreserved, s)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escape)  #57 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def linkURI(link: Link) -> URI:  #60 (line in Coconut source)
    """
    linkURI :: Link -> URI
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(linkURI_)(LinkArrayElementBracket(), link)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkURI)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def linkURI_(style: LinkArrayElementStyle, link: Link) -> URI:  #67 (line in Coconut source)
    """
    linkURI' :: LinkArrayElementStyle -> Link -> URI
    """  #70 (line in Coconut source)
    _coconut_where_params_0 = [_shown_param(style, param) for param in link.linkQueryParams]  #72 (line in Coconut source)
    _coconut_where_fragment_0 = maybe("", lambda x: "#" + _escape(x), link.linkFragment)  #73 (line in Coconut source)


    return _coconut_tail_call_of(URI)("", nothing, "/".join(link.linkSegments), "?" + "&".join(_coconut_where_params_0) if _coconut_where_params_0 else "", _coconut_where_fragment_0)  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkURI_)  #67 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def _shown_param(style: LinkArrayElementStyle, param: Param) -> str:  #76 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #76 (line in Coconut source)
            if _coconut.isinstance(param, SingleParam) or _coconut.isinstance(param, ArrayElemParam) or _coconut.isinstance(param, FlagParam):  #76 (line in Coconut source)
                pass  #76 (line in Coconut source)
            else:  #76 (line in Coconut source)
                _coconut.match_must_be_total(param)  #76 (line in Coconut source)
        if _coconut.isinstance(param, SingleParam):  #78 (line in Coconut source)
            _coconut_case_name_0 = param.name  #78 (line in Coconut source)
            _coconut_case_value_0 = param.value  #78 (line in Coconut source)
            return f"{_escape(_coconut_case_name_0)}={_escape(_coconut_case_value_0)}"  #78 (line in Coconut source)
        if _coconut.isinstance(style, LinkArrayElementBracket) and _coconut.isinstance(param,  #80 (line in Coconut source)
            ArrayElemParam):  #81 (line in Coconut source)
            _coconut_case_name_1 = param.name  #81 (line in Coconut source)
            _coconut_case_value_1 = param.value  #81 (line in Coconut source)
            return f"{_escape(_coconut_case_name_1)}[]={_escape(_coconut_case_value_1)}"  #82 (line in Coconut source)
        if _coconut.isinstance(param, ArrayElemParam):  #83 (line in Coconut source)
            _coconut_case_name_2 = param.name  #83 (line in Coconut source)
            _coconut_case_value_2 = param.value  #83 (line in Coconut source)
            return f"{_escape(_coconut_case_name_2)}={_escape(_coconut_case_value_2)}"  #83 (line in Coconut source)
        if _coconut.isinstance(param, FlagParam):  #84 (line in Coconut source)
            _coconut_case_name_3 = param.name  #84 (line in Coconut source)
            return _escape(_coconut_case_name_3)  #84 (line in Coconut source)


        raise _coconut.NotImplementedError  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('2 style, param', {"style": 'LinkArrayElementStyle', "param": 'Param', "return": 'str'})  #77 (line in Coconut source)
    def _shown_param(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if _coconut_match_args_len == 2:  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SingleParam):  #78 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is SingleParam and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, SingleParam, 'SingleParam', 2)  #78 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_1[0]  #78 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_1[1]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                name = _coconut_match_set_name_name  #78 (line in Coconut source)
                value = _coconut_match_set_name_value  #78 (line in Coconut source)

                return f"{_escape(name)}={_escape(value)}"  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 2:  #79 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #79 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #79 (line in Coconut source)
                if (  #79 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_2, LinkArrayElementBracket)) and (_coconut.isinstance(_coconut_match_temp_3, ArrayElemParam)):  #80 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is LinkArrayElementBracket and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, LinkArrayElementBracket, 'LinkArrayElementBracket', 0)  #79 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is ArrayElemParam and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, ArrayElemParam, 'ArrayElemParam', 2)  #79 (line in Coconut source)
                    if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_5 is not None):  #79 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #79 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_5[1]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                name = _coconut_match_set_name_name  #79 (line in Coconut source)
                value = _coconut_match_set_name_value  #79 (line in Coconut source)

                return f"{_escape(name)}[]={_escape(value)}"  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ArrayElemParam):  #83 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ArrayElemParam and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, ArrayElemParam, 'ArrayElemParam', 2)  #83 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #83 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_7[1]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                name = _coconut_match_set_name_name  #83 (line in Coconut source)
                value = _coconut_match_set_name_value  #83 (line in Coconut source)

                return f"{_escape(name)}={_escape(value)}"  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 2:  #84 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, FlagParam):  #84 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is FlagParam and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, FlagParam, 'FlagParam', 1)  #84 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_9[0]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                name = _coconut_match_set_name_name  #84 (line in Coconut source)

                return _coconut_tail_call_of(_escape)(name)  #84 (line in Coconut source)



        if _coconut_match_check_0 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_param:', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




@_coconut_tco  #87 (line in Coconut source)
def _with_params(link: Link, params: _coconut.typing.Iterable[Param]) -> Link:  #87 (line in Coconut source)
    return _coconut_tail_call_of(link._replace)(  #87 (line in Coconut source)
        linkQueryParams=(*link.linkQueryParams, *params))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_params)  #87 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _with_segments(link: Link, segments: _coconut.typing.Iterable[str]) -> Link:  #92 (line in Coconut source)
    return _coconut_tail_call_of(link._replace)(linkSegments=(*link.linkSegments, *map(_escape, segments)))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_segments)  #92 (line in Coconut source)


if TYPE_CHECKING:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def addToLink(part: T.Any, args: T.Tuple[T.Any, ...], link: Link) -> Link:  #96 (line in Coconut source)
        """
    What a part of a route does to a link, given its argument if it has one. For
    one of your own that has linkArgs = 1, define an __addToLink__(link, x)
    method.
    """  #96 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _A.QueryParamOf, '_A.QueryParamOf', 3)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _A.QueryParamOf, '_A.QueryParamOf', 3)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _A.QueryParams, '_A.QueryParams', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _A.QueryFlag, '_A.QueryFlag', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        _coconut_case_part_0 = part  #103 (line in Coconut source)
        if (defines)(_coconut_case_part_0, "__addToLink__"):  #106 (line in Coconut source)
            return method(_coconut_case_part_0, "__addToLink__")(link, *args)  #107 (line in Coconut source)
        if _coconut.isinstance(part, str):  #108 (line in Coconut source)
            _coconut_case_name_4 = _coconut_sentinel  #108 (line in Coconut source)
            return _with_segments(link, [_coconut_case_name_4,])  #108 (line in Coconut source)
        _coconut_case_item_0 = part  #109 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_A.CaptureOf, _coconut.typing.cast(_A.CaptureOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #109 (line in Coconut source)
        _coconut_case_item_1 = args  #109 (line in Coconut source)
        if _coconut.bool():  #109 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #109 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #109 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #109 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
            return _with_segments(  #109 (line in Coconut source)
                link, [_Data.toUrlPiece(_coconut_case_x_0),])  #110 (line in Coconut source)
        _coconut_case_item_2 = part  #112 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_A.CaptureAll, _coconut.typing.cast(_A.CaptureAll, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #112 (line in Coconut source)
        _coconut_case_item_3 = args  #112 (line in Coconut source)
        if _coconut.bool():  #112 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #112 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #112 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #112 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #112 (line in Coconut source)
            return _with_segments(  #112 (line in Coconut source)
                link, map(_Data.toUrlPiece, _coconut_case_xs_0))  #113 (line in Coconut source)
        _coconut_case_item_4 = part  #115 (line in Coconut source)
        _coconut_case_item_5 = args  #115 (line in Coconut source)
        if _coconut.bool():  #115 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _A.QueryParamOf)  #115 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #115 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #115 (line in Coconut source)
            mods = _coconut.fields_of(_A.QueryParamOf)(_coconut_case_item_4)[0]  #115 (line in Coconut source)
            _coconut_case_name_5 = _coconut.fields_of(_A.QueryParamOf)(_coconut_case_item_4)[1]  #115 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #115 (line in Coconut source)
            if isRequired(mods):  #115 (line in Coconut source)
                return _with_params(link, [SingleParam(_coconut_case_name_5, toQueryParam(_coconut_case_x_1)),])  #116 (line in Coconut source)
        _coconut_case_item_6 = part  #117 (line in Coconut source)
        _coconut_case_item_7 = args  #117 (line in Coconut source)
        if _coconut.bool():  #117 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _A.QueryParamOf)  #117 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #117 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 1  #117 (line in Coconut source)
            _coconut_case_name_6 = _coconut.fields_of(_A.QueryParamOf)(_coconut_case_item_6)[1]  #117 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #117 (line in Coconut source)
            return maybe(link, lambda x: _with_params(link, [SingleParam(_coconut_case_name_6, toQueryParam(x)),]), _coconut_case_x_2)  #118 (line in Coconut source)
        _coconut_case_item_8 = part  #119 (line in Coconut source)
        _coconut_case_item_9 = args  #119 (line in Coconut source)
        if _coconut.bool():  #119 (line in Coconut source)
            _coconut_case_name_7 = _coconut_sentinel  #119 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _A.QueryParams)  #119 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence)  #119 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 1  #119 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #119 (line in Coconut source)
            return _with_params(  #119 (line in Coconut source)
                link, [ArrayElemParam(_coconut_case_name_7, toQueryParam(x)) for x in _coconut_case_xs_1])  #120 (line in Coconut source)
        _coconut_case_item_10 = part  #122 (line in Coconut source)
        _coconut_case_item_11 = args  #122 (line in Coconut source)
        if _coconut.bool():  #122 (line in Coconut source)
            _coconut_case_name_8 = _coconut_sentinel  #122 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _A.QueryFlag)  #122 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence)  #122 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 1  #122 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #122 (line in Coconut source)
            return _with_params(  #122 (line in Coconut source)
                link, [FlagParam(_coconut_case_name_8),] if _coconut_case_x_3 else [])  #123 (line in Coconut source)
        _coconut_case_item_12 = part  #125 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_A.Fragment, _coconut.typing.cast(_A.Fragment, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #125 (line in Coconut source)
        _coconut_case_item_13 = args  #125 (line in Coconut source)
        if _coconut.bool():  #125 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_12, _coconut_case_instance_2)  #125 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence)  #125 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 1  #125 (line in Coconut source)
            _coconut_case_x_4 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #125 (line in Coconut source)
            return link._replace(  #125 (line in Coconut source)
                linkFragment=Just(toQueryParam(_coconut_case_x_4)))  #126 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 0:  #128 (line in Coconut source)
            return link  #128 (line in Coconut source)
        _coconut_case_part_1 = _coconut_sentinel  #129 (line in Coconut source)
        return noInstance("HasLink", _coconut_case_part_1)  #129 (line in Coconut source)


else:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_match_params('0 part, args, link', {"part": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "link": 'Link', "return": 'Link'})  #101 (line in Coconut source)
    def addToLink(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
        """
    What a part of a route does to a link, given its argument if it has one. For
    one of your own that has linkArgs = 1, define an __addToLink__(link, x)
    method.
    """  #96 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #96 (line in Coconut source)
        if not _coconut_match_check_1:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #103 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #103 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #103 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_10  #103 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_11  #103 (line in Coconut source)
                _coconut_match_set_name_link = _coconut_match_temp_12  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                part = _coconut_match_set_name_part  #103 (line in Coconut source)
                args = _coconut_match_set_name_args  #103 (line in Coconut source)
                link = _coconut_match_set_name_link  #103 (line in Coconut source)
                if (defines)(part, "__addToLink__"):  #106 (line in Coconut source)

                    return _coconut_tail_call_of(method(part, "__addToLink__"))(link, *args)  #107 (line in Coconut source)
                else:  #106 (line in Coconut source)
                    _coconut_match_check_1 = False  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #108 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #108 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #108 (line in Coconut source)
                    _coconut_match_set_name_link = _coconut_match_temp_13  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_match_check_1:  #108 (line in Coconut source)
                name = _coconut_match_set_name_name  #108 (line in Coconut source)
                link = _coconut_match_set_name_link  #108 (line in Coconut source)

                return _coconut_tail_call_of(_with_segments)(link, [name,])  #108 (line in Coconut source)

        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.CaptureOf):  #109 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #109 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #109 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 1):  #109 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[0]  #109 (line in Coconut source)
                        _coconut_match_set_name_link = _coconut_match_temp_15  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)
                link = _coconut_match_set_name_link  #109 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #109 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToLink:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)

                return _coconut_tail_call_of(_with_segments)(  #109 (line in Coconut source)
                    link, [_Data.toUrlPiece(x),])  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.CaptureAll):  #112 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #112 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #112 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 1):  #112 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_16[0]  #112 (line in Coconut source)
                        _coconut_match_set_name_link = _coconut_match_temp_17  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #112 (line in Coconut source)
                link = _coconut_match_set_name_link  #112 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #112 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToLink:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)

                return _coconut_tail_call_of(_with_segments)(  #112 (line in Coconut source)
                    link, map(_Data.toUrlPiece, xs))  #113 (line in Coconut source)

        if not _coconut_match_check_1:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #115 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #115 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, _A.QueryParamOf)) and ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 1):  #115 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_18, _A.QueryParamOf, '_A.QueryParamOf', 3)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_19[0]  #115 (line in Coconut source)
                    _coconut_match_set_name_link = _coconut_match_temp_20  #115 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_mods = _coconut_match_temp_21[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_21[1]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_1 = True  #115 (line in Coconut source)
            if _coconut_match_check_1:  #115 (line in Coconut source)
                mods = _coconut_match_set_name_mods  #115 (line in Coconut source)
                name = _coconut_match_set_name_name  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)
                link = _coconut_match_set_name_link  #115 (line in Coconut source)
                if isRequired(mods):  #115 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #115 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToLink:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

                    return _coconut_tail_call_of(_with_params)(link, [SingleParam(name, toQueryParam(x)),])  #116 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut_match_check_1 = False  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #117 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #117 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #117 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_22, _A.QueryParamOf)) and ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 1):  #117 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_22, _A.QueryParamOf, '_A.QueryParamOf', 3)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23[0]  #117 (line in Coconut source)
                    _coconut_match_set_name_link = _coconut_match_temp_24  #117 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_25[1]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_1 = True  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                name = _coconut_match_set_name_name  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)
                link = _coconut_match_set_name_link  #117 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #117 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToLink:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(link, lambda x: _with_params(link, [SingleParam(name, toQueryParam(x)),]), x)  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #119 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #119 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_26, _A.QueryParams)) and ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 1):  #119 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_26, _A.QueryParams, '_A.QueryParams', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_27[0]  #119 (line in Coconut source)
                    _coconut_match_set_name_link = _coconut_match_temp_28  #119 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_29[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                name = _coconut_match_set_name_name  #119 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #119 (line in Coconut source)
                link = _coconut_match_set_name_link  #119 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #119 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToLink:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)

                return _coconut_tail_call_of(_with_params)(  #119 (line in Coconut source)
                    link, [ArrayElemParam(name, toQueryParam(x)) for x in xs])  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #122 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #122 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_30, _A.QueryFlag)) and ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 1):  #122 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_30, _A.QueryFlag, '_A.QueryFlag', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31[0]  #122 (line in Coconut source)
                    _coconut_match_set_name_link = _coconut_match_temp_32  #122 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_33[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                name = _coconut_match_set_name_name  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)
                link = _coconut_match_set_name_link  #122 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #122 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToLink:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)

                return _coconut_tail_call_of(_with_params)(  #122 (line in Coconut source)
                    link, [FlagParam(name),] if x else [])  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.Fragment):  #125 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1]  #125 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #125 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 1):  #125 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[0]  #125 (line in Coconut source)
                        _coconut_match_set_name_link = _coconut_match_temp_35  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_1 = True  #125 (line in Coconut source)
            if _coconut_match_check_1:  #125 (line in Coconut source)
                x = _coconut_match_set_name_x  #125 (line in Coconut source)
                link = _coconut_match_set_name_link  #125 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #125 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToLink:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)

                return _coconut_tail_call_of(link._replace)(  #125 (line in Coconut source)
                    linkFragment=Just(toQueryParam(x)))  #126 (line in Coconut source)

        if not _coconut_match_check_1:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #128 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #128 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_36) == 0):  #128 (line in Coconut source)
                    _coconut_match_set_name_link = _coconut_match_temp_37  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_1 = True  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)
                link = _coconut_match_set_name_link  #128 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #128 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToLink:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)

                return link  #128 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_args[0]  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                part = _coconut_match_set_name_part  #129 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasLink", part)  #129 (line in Coconut source)



        if _coconut_match_check_1 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addToLink:', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




def _in_url(route: _A.Route) -> T.Any:  #132 (line in Coconut source)
    """What two routes have to have in common for a link to one to be a link to the other."""  #133 (line in Coconut source)
    return (  #134 (line in Coconut source)
        [part for part in route.parts if (isinstance)(part, str) or part.linkArgs],  #135 (line in Coconut source)
        getattr(route.endpoint, "method", None))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_url)  #132 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def safeLink(api: Api[T.Any, T.Any], endpoint: Api[T.Any, T.Any]) -> T.Any:  #140 (line in Coconut source)
    """
    safeLink :: (IsElem endpoint api, HasLink endpoint) => Proxy api -> Proxy endpoint -> MkLink endpoint Link
    -- a link to one of an API's routes (or the function that makes it, if that
    --  has arguments), or a ValueError if it isn't one of them
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(safeLink_)(ident, api, endpoint)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeLink)  #140 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def safeLink_(  #149 (line in Coconut source)
    toA: _coconut.typing.Callable[[Link], T.Any],  #150 (line in Coconut source)
    api: Api[T.Any, T.Any],  #151 (line in Coconut source)
    endpoint: Api[T.Any, T.Any]  #152 (line in Coconut source)
    ) -> T.Any:  #153 (line in Coconut source)
    """
    safeLink' :: (IsElem endpoint api, HasLink endpoint) => (Link -> a) -> Proxy api -> Proxy endpoint -> MkLink endpoint a
    """  #156 (line in Coconut source)
    known = [_in_url(route) for route in routesOf(api)]  #157 (line in Coconut source)
    if not all((_in_url(route) in known for route in routesOf(endpoint))):  #158 (line in Coconut source)
        raise ValueError(f"{endpoint} isn't in the API")  #159 (line in Coconut source)
    return _coconut_tail_call_of(allLinks_)(toA, endpoint)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeLink_)  #149 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def allLinks(api: Api[T.Any, T.Any]) -> T.Any:  #163 (line in Coconut source)
    """
    allLinks :: HasLink api => Proxy api -> MkLink api Link
    -- links to all of an API's routes, in the same shape as its client:
    --  users, user = allLinks(api)
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(allLinks_)(ident, api)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allLinks)  #163 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def allLinks_(toA: _coconut.typing.Callable[[Link], T.Any], api: Api[T.Any, T.Any]) -> T.Any:  #172 (line in Coconut source)
    """
    allLinks' :: HasLink api => (Link -> a) -> Proxy api -> MkLink api a
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(eachRoute)(api, Link(), "linkArgs", False, addToLink, lambda _, link: toA(link))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allLinks_)  #172 (line in Coconut source)


__all__ = [  #179 (line in Coconut source)
    "Param",  #180 (line in Coconut source)
    "LinkArrayElementStyle",  #181 (line in Coconut source)
    "Link",  #182 (line in Coconut source)
    "linkURI",  #183 (line in Coconut source)
    "linkURI_",  #184 (line in Coconut source)
    "addToLink",  #185 (line in Coconut source)
    "safeLink",  #186 (line in Coconut source)
    "safeLink_",  #187 (line in Coconut source)
    "allLinks",  #188 (line in Coconut source)
    "allLinks_",  #189 (line in Coconut source)
    "SingleParam",  #190 (line in Coconut source)
    "ArrayElemParam",  #191 (line in Coconut source)
    "FlagParam",  #192 (line in Coconut source)
    "LinkArrayElementBracket",  #193 (line in Coconut source)
    "LinkArrayElementPlain"]  #194 (line in Coconut source)
