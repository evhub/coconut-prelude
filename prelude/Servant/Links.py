#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x98a6d186

# Compiled with Coconut version 3.4.0-post_dev142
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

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
if not TYPE_CHECKING: _coconut_union_Param = _coconut.class_named(_coconut_py_str('Param'))(_coconut_union_Param)  #25 (line in Coconut source)
class SingleParam(_coconut_union_Param, _coconut.NamedTuple("SingleParam", [("name", 'str'), ("value", 'str')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('name', 'value')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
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
class ArrayElemParam(_coconut_union_Param, _coconut.NamedTuple("ArrayElemParam", [("name", 'str'), ("value", 'str')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('name', 'value')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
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
class FlagParam(_coconut_union_Param, _coconut.NamedTuple("FlagParam", [("name", 'str')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('name',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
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
    Param: _coconut.typing.TypeAlias = SingleParam | ArrayElemParam | FlagParam  #25 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_LinkArrayElementStyle = _coconut.class_named(_coconut_py_str('LinkArrayElementStyle'))(_coconut_union_LinkArrayElementStyle)  #34 (line in Coconut source)
class LinkArrayElementBracket(_coconut_union_LinkArrayElementStyle, _coconut.collections.namedtuple("LinkArrayElementBracket", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)



if TYPE_CHECKING:  #34 (line in Coconut source)
    LinkArrayElementStyle: _coconut.typing.TypeAlias = LinkArrayElementBracket | LinkArrayElementPlain  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_LinkArrayElementStyle.__union_variants__ = (LinkArrayElementBracket, LinkArrayElementPlain)  #34 (line in Coconut source)
    _coconut_union_LinkArrayElementStyle.__union__ = _coconut_union_LinkArrayElementStyle  #34 (line in Coconut source)
    LinkArrayElementStyle = _coconut_union_LinkArrayElementStyle  #34 (line in Coconut source)

class Link(_coconut.NamedTuple("Link", [("linkSegments", 'T.Tuple[str, ...]'), ("linkQueryParams", 'T.Tuple[Param, ...]'), ("linkFragment", 'Maybe[str]')])):  #43 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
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
    _coconut_where_params_0 = [_shown_param(style, param) for param in link.linkQueryParams]  #78 (line in Coconut source)
    _coconut_where_fragment_0 = maybe("", lambda x: "#" + _escape(x), link.linkFragment)  #79 (line in Coconut source)


    return _coconut_tail_call_of(URI)(  #71 (line in Coconut source)
        "",  #72 (line in Coconut source)
        nothing,  #73 (line in Coconut source)
        "/".join(link.linkSegments),  #74 (line in Coconut source)
        "?" + "&".join(_coconut_where_params_0) if _coconut_where_params_0 else "", _coconut_where_fragment_0)  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkURI_)  #67 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def _shown_param(style: LinkArrayElementStyle, param: Param) -> str:  #82 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #82 (line in Coconut source)
            if _coconut.isinstance(param, SingleParam) or _coconut.isinstance(param, ArrayElemParam) or _coconut.isinstance(param, FlagParam):  #82 (line in Coconut source)
                pass  #82 (line in Coconut source)
            else:  #82 (line in Coconut source)
                _coconut.match_must_be_total(param)  #82 (line in Coconut source)
        if _coconut.isinstance(param, SingleParam):  #84 (line in Coconut source)
            _coconut_case_name_0 = param.name  #84 (line in Coconut source)
            _coconut_case_value_0 = param.value  #84 (line in Coconut source)
            return f"{_escape(_coconut_case_name_0)}={_escape(_coconut_case_value_0)}"  #84 (line in Coconut source)
        if _coconut.isinstance(style, LinkArrayElementBracket) and _coconut.isinstance(param,  #86 (line in Coconut source)
            ArrayElemParam):  #87 (line in Coconut source)
            _coconut_case_name_1 = param.name  #87 (line in Coconut source)
            _coconut_case_value_1 = param.value  #87 (line in Coconut source)
            return f"{_escape(_coconut_case_name_1)}[]={_escape(_coconut_case_value_1)}"  #88 (line in Coconut source)
        if _coconut.isinstance(param, ArrayElemParam):  #89 (line in Coconut source)
            _coconut_case_name_2 = param.name  #89 (line in Coconut source)
            _coconut_case_value_2 = param.value  #89 (line in Coconut source)
            return f"{_escape(_coconut_case_name_2)}={_escape(_coconut_case_value_2)}"  #89 (line in Coconut source)
        if _coconut.isinstance(param, FlagParam):  #90 (line in Coconut source)
            _coconut_case_name_3 = param.name  #90 (line in Coconut source)
            return _escape(_coconut_case_name_3)  #90 (line in Coconut source)


        raise _coconut.NotImplementedError  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('2 style, param', {"style": 'LinkArrayElementStyle', "param": 'Param', "return": 'str'})  #82 (line in Coconut source)
    def _shown_param(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 2:  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SingleParam):  #84 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is SingleParam and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, SingleParam, 'SingleParam', 2)  #84 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_1[0]  #84 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_1[1]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                name = _coconut_match_set_name_name  #84 (line in Coconut source)
                value = _coconut_match_set_name_value  #84 (line in Coconut source)

                return f"{_escape(name)}={_escape(value)}"  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 2:  #85 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #85 (line in Coconut source)
                if (  #85 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_2, LinkArrayElementBracket)) and (_coconut.isinstance(_coconut_match_temp_3, ArrayElemParam)):  #86 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is LinkArrayElementBracket and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, LinkArrayElementBracket, 'LinkArrayElementBracket', 0)  #85 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is ArrayElemParam and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, ArrayElemParam, 'ArrayElemParam', 2)  #85 (line in Coconut source)
                    if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_5 is not None):  #85 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #85 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_5[1]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                name = _coconut_match_set_name_name  #85 (line in Coconut source)
                value = _coconut_match_set_name_value  #85 (line in Coconut source)

                return f"{_escape(name)}[]={_escape(value)}"  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 2:  #89 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ArrayElemParam):  #89 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ArrayElemParam and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, ArrayElemParam, 'ArrayElemParam', 2)  #89 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #89 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_7[1]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                name = _coconut_match_set_name_name  #89 (line in Coconut source)
                value = _coconut_match_set_name_value  #89 (line in Coconut source)

                return f"{_escape(name)}={_escape(value)}"  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, FlagParam):  #90 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is FlagParam and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, FlagParam, 'FlagParam', 1)  #90 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_9[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                name = _coconut_match_set_name_name  #90 (line in Coconut source)

                return _coconut_tail_call_of(_escape)(name)  #90 (line in Coconut source)



        if _coconut_match_check_0 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_param', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




@_coconut_tco  #93 (line in Coconut source)
def _with_params(link: Link, params: _coconut.typing.Iterable[Param]) -> Link:  #93 (line in Coconut source)
    return _coconut_tail_call_of(link._replace)(  #93 (line in Coconut source)
        linkQueryParams=(*link.linkQueryParams, *params))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_params)  #93 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _with_segments(link: Link, segments: _coconut.typing.Iterable[str]) -> Link:  #98 (line in Coconut source)
    return _coconut_tail_call_of(link._replace)(linkSegments=(*link.linkSegments, *map(_escape, segments)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_segments)  #98 (line in Coconut source)


if TYPE_CHECKING:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def addToLink(part: T.Any, args: T.Tuple[T.Any, ...], link: Link) -> Link:  #102 (line in Coconut source)
        """
    What a part of a route does to a link, given its argument if it has one. For
    one of your own that has linkArgs = 1, define an __addToLink__(link, x)
    method.
    """  #102 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _A.QueryParamOf, '_A.QueryParamOf', 3)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _A.QueryParamOf, '_A.QueryParamOf', 3)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _A.QueryParams, '_A.QueryParams', 2)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _A.QueryFlag, '_A.QueryFlag', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_part_0 = part  #109 (line in Coconut source)
        if (defines)(_coconut_case_part_0, "__addToLink__"):  #113 (line in Coconut source)
            return method(_coconut_case_part_0, "__addToLink__")(link, *args)  #114 (line in Coconut source)
        if _coconut.isinstance(part, str):  #115 (line in Coconut source)
            _coconut_case_name_4 = _coconut_sentinel  #115 (line in Coconut source)
            return _with_segments(link, [_coconut_case_name_4,])  #115 (line in Coconut source)
        _coconut_case_item_0 = part  #116 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_A.CaptureOf, _coconut.typing.cast(_A.CaptureOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #116 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #116 (line in Coconut source)
        _coconut_case_item_1 = args  #116 (line in Coconut source)
        if _coconut.bool():  #116 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #116 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #116 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #116 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            return _with_segments(  #116 (line in Coconut source)
                link, [_Data.toUrlPiece(_coconut_case_x_0),])  #117 (line in Coconut source)
        _coconut_case_item_2 = part  #119 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_A.CaptureAll, _coconut.typing.cast(_A.CaptureAll, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #119 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #119 (line in Coconut source)
        _coconut_case_item_3 = args  #119 (line in Coconut source)
        if _coconut.bool():  #119 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #119 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #119 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #119 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #119 (line in Coconut source)
            return _with_segments(  #119 (line in Coconut source)
                link, map(_Data.toUrlPiece, _coconut_case_xs_0))  #120 (line in Coconut source)
        _coconut_case_item_4 = part  #122 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #122 (line in Coconut source)
        _coconut_case_item_5 = args  #122 (line in Coconut source)
        if _coconut.bool():  #122 (line in Coconut source)
            mods = _coconut_case_name_5 = _coconut_sentinel  #122 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _A.QueryParamOf)  #122 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #122 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #122 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #122 (line in Coconut source)
            if isRequired(mods):  #122 (line in Coconut source)
                return _with_params(link, [SingleParam(_coconut_case_name_5, toQueryParam(_coconut_case_x_1)),])  #123 (line in Coconut source)
        _coconut_case_item_6 = part  #124 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #124 (line in Coconut source)
        _coconut_case_item_7 = args  #124 (line in Coconut source)
        if _coconut.bool():  #124 (line in Coconut source)
            _coconut_case_name_6 = _coconut_sentinel  #124 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _A.QueryParamOf)  #124 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #124 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 1  #124 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #124 (line in Coconut source)
            return maybe(link, lambda x: _with_params(link, [SingleParam(_coconut_case_name_6, toQueryParam(x)),]), _coconut_case_x_2)  #125 (line in Coconut source)
        _coconut_case_item_8 = part  #126 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #126 (line in Coconut source)
        _coconut_case_item_9 = args  #126 (line in Coconut source)
        if _coconut.bool():  #126 (line in Coconut source)
            _coconut_case_name_7 = _coconut_sentinel  #126 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _A.QueryParams)  #126 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence)  #126 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 1  #126 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
            return _with_params(  #126 (line in Coconut source)
                link, [ArrayElemParam(_coconut_case_name_7, toQueryParam(x)) for x in _coconut_case_xs_1])  #127 (line in Coconut source)
        _coconut_case_item_10 = part  #129 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #129 (line in Coconut source)
        _coconut_case_item_11 = args  #129 (line in Coconut source)
        if _coconut.bool():  #129 (line in Coconut source)
            _coconut_case_name_8 = _coconut_sentinel  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _A.QueryFlag)  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence)  #129 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 1  #129 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            return _with_params(  #129 (line in Coconut source)
                link, [FlagParam(_coconut_case_name_8),] if _coconut_case_x_3 else [])  #130 (line in Coconut source)
        _coconut_case_item_12 = part  #132 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_A.Fragment, _coconut.typing.cast(_A.Fragment, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #132 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #132 (line in Coconut source)
        _coconut_case_item_13 = args  #132 (line in Coconut source)
        if _coconut.bool():  #132 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_12, _coconut_case_instance_2)  #132 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence)  #132 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 1  #132 (line in Coconut source)
            _coconut_case_x_4 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #132 (line in Coconut source)
            return link._replace(  #132 (line in Coconut source)
                linkFragment=Just(toQueryParam(_coconut_case_x_4)))  #133 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #135 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 0:  #135 (line in Coconut source)
            return link  #135 (line in Coconut source)
        _coconut_case_part_1 = _coconut_sentinel  #136 (line in Coconut source)
        return noInstance("HasLink", _coconut_case_part_1)  #136 (line in Coconut source)


else:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    @_coconut_match_params('0 part, args, link', {"part": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "link": 'Link', "return": 'Link'})  #102 (line in Coconut source)
    def addToLink(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
        """
    What a part of a route does to a link, given its argument if it has one. For
    one of your own that has linkArgs = 1, define an __addToLink__(link, x)
    method.
    """  #102 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #102 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #102 (line in Coconut source)
        if not TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_sentinel  #102 (line in Coconut source)
        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #109 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #109 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #109 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_11  #109 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_12  #109 (line in Coconut source)
                _coconut_match_set_name_link = _coconut_match_temp_13  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                part = _coconut_match_set_name_part  #109 (line in Coconut source)
                args = _coconut_match_set_name_args  #109 (line in Coconut source)
                link = _coconut_match_set_name_link  #109 (line in Coconut source)
                if (defines)(part, "__addToLink__"):  #113 (line in Coconut source)

                    return _coconut_tail_call_of(method(part, "__addToLink__"))(link, *args)  #114 (line in Coconut source)
                else:  #113 (line in Coconut source)
                    _coconut_match_check_1 = False  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], str):  #115 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #115 (line in Coconut source)
                    _coconut_match_set_name_link = _coconut_match_temp_14  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_1 = True  #115 (line in Coconut source)
            if _coconut_match_check_1:  #115 (line in Coconut source)
                name = _coconut_match_set_name_name  #115 (line in Coconut source)
                link = _coconut_match_set_name_link  #115 (line in Coconut source)

                return _coconut_tail_call_of(_with_segments)(link, [name,])  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.CaptureOf):  #116 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #116 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #116 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 1):  #116 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #116 (line in Coconut source)
                        _coconut_match_set_name_link = _coconut_match_temp_16  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)
                link = _coconut_match_set_name_link  #116 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #116 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_ `isinstance` _A.CaptureOf, (x,), link)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)

                return _coconut_tail_call_of(_with_segments)(  #116 (line in Coconut source)
                    link, [_Data.toUrlPiece(x),])  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.CaptureAll):  #119 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #119 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #119 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 1):  #119 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_17[0]  #119 (line in Coconut source)
                        _coconut_match_set_name_link = _coconut_match_temp_18  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #119 (line in Coconut source)
                link = _coconut_match_set_name_link  #119 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #119 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_ `isinstance` _A.CaptureAll, (xs,), link)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)

                return _coconut_tail_call_of(_with_segments)(  #119 (line in Coconut source)
                    link, map(_Data.toUrlPiece, xs))  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #122 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #122 (line in Coconut source)
                if (_coconut_isinstance(_coconut_match_temp_19, _A.QueryParamOf)) and ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 1):  #122 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_19, _A.QueryParamOf, '_A.QueryParamOf', 3)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20[0]  #122 (line in Coconut source)
                    _coconut_match_set_name_link = _coconut_match_temp_21  #122 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_mods = _coconut_match_temp_10[0]  #122 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[1]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #122 (line in Coconut source)
                        _coconut_match_check_1 = None  #122 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, _A.QueryParamOf, '_A.QueryParamOf', 3, ())  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                mods = _coconut_match_set_name_mods  #122 (line in Coconut source)
                name = _coconut_match_set_name_name  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)
                link = _coconut_match_set_name_link  #122 (line in Coconut source)
                if isRequired(mods):  #122 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #122 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_A.QueryParamOf(mods, name, _), (x,), link if isRequired(mods))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)

                    return _coconut_tail_call_of(_with_params)(link, [SingleParam(name, toQueryParam(x)),])  #123 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_1 = False  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #124 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #124 (line in Coconut source)
                if ((not TYPE_CHECKING and _coconut_match_temp_10 is _coconut_match_temp_22 or _coconut_isinstance(_coconut_match_temp_22, _A.QueryParamOf))) and ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 1):  #124 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_22, _A.QueryParamOf, '_A.QueryParamOf', 3) if TYPE_CHECKING or _coconut_match_temp_10 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #124 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23[0]  #124 (line in Coconut source)
                    _coconut_match_set_name_link = _coconut_match_temp_24  #124 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_25[1]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_1 = True  #124 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #124 (line in Coconut source)
                        _coconut_match_check_1 = None  #124 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, _A.QueryParamOf, '_A.QueryParamOf', 3, ())  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                name = _coconut_match_set_name_name  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)
                link = _coconut_match_set_name_link  #124 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #124 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_A.QueryParamOf(_, name, _), (x,), link)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(link, lambda x: _with_params(link, [SingleParam(name, toQueryParam(x)),]), x)  #125 (line in Coconut source)

        if not _coconut_match_check_1:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #126 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #126 (line in Coconut source)
                if (_coconut_isinstance(_coconut_match_temp_26, _A.QueryParams)) and ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_27) == 1):  #126 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_26, _A.QueryParams, '_A.QueryParams', 2)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_27[0]  #126 (line in Coconut source)
                    _coconut_match_set_name_link = _coconut_match_temp_28  #126 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_29[0]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_1 = True  #126 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #126 (line in Coconut source)
                        _coconut_match_check_1 = None  #126 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_26, _A.QueryParams, '_A.QueryParams', 2, ())  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                name = _coconut_match_set_name_name  #126 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #126 (line in Coconut source)
                link = _coconut_match_set_name_link  #126 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #126 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_A.QueryParams(name, _), (xs,), link)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)

                return _coconut_tail_call_of(_with_params)(  #126 (line in Coconut source)
                    link, [ArrayElemParam(name, toQueryParam(x)) for x in xs])  #127 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #129 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #129 (line in Coconut source)
                if (_coconut_isinstance(_coconut_match_temp_30, _A.QueryFlag)) and ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 1):  #129 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_30, _A.QueryFlag, '_A.QueryFlag', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31[0]  #129 (line in Coconut source)
                    _coconut_match_set_name_link = _coconut_match_temp_32  #129 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_33[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_1 = True  #129 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #129 (line in Coconut source)
                        _coconut_match_check_1 = None  #129 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_30, _A.QueryFlag, '_A.QueryFlag', 1, ())  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                name = _coconut_match_set_name_name  #129 (line in Coconut source)
                x = _coconut_match_set_name_x  #129 (line in Coconut source)
                link = _coconut_match_set_name_link  #129 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #129 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_A.QueryFlag(name), (x,), link)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                return _coconut_tail_call_of(_with_params)(  #129 (line in Coconut source)
                    link, [FlagParam(name),] if x else [])  #130 (line in Coconut source)

        if not _coconut_match_check_1:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.Fragment):  #132 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1]  #132 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #132 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 1):  #132 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[0]  #132 (line in Coconut source)
                        _coconut_match_set_name_link = _coconut_match_temp_35  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_1 = True  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                x = _coconut_match_set_name_x  #132 (line in Coconut source)
                link = _coconut_match_set_name_link  #132 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #132 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_ `isinstance` _A.Fragment, (x,), link)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)

                return _coconut_tail_call_of(link._replace)(  #132 (line in Coconut source)
                    linkFragment=Just(toQueryParam(x)))  #133 (line in Coconut source)

        if not _coconut_match_check_1:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("link" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #135 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("link")  #135 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 0):  #135 (line in Coconut source)
                    _coconut_match_set_name_link = _coconut_match_temp_37  #135 (line in Coconut source)
                    if not _coconut_match_kwargs:  #135 (line in Coconut source)
                        _coconut_match_check_1 = True  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                link = _coconut_match_set_name_link  #135 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #135 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (), link)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)

                return link  #135 (line in Coconut source)

        if not _coconut_match_check_1:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs):  #136 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_args[0]  #136 (line in Coconut source)
                if not _coconut_match_kwargs:  #136 (line in Coconut source)
                    _coconut_match_check_1 = True  #136 (line in Coconut source)
            if _coconut_match_check_1:  #136 (line in Coconut source)
                part = _coconut_match_set_name_part  #136 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasLink", part)  #136 (line in Coconut source)



        if not _coconut_match_check_1:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addToLink', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #102 (line in Coconut source)




def _in_url(route: _A.Route) -> T.Any:  #139 (line in Coconut source)
    """What two routes have to have in common for a link to one to be a link to the other."""  #140 (line in Coconut source)
    return (  #141 (line in Coconut source)
        [part for part in route.parts if (_coconut.isinstance)(part, str) or part.linkArgs],  #142 (line in Coconut source)
        getattr(route.endpoint, "method", None))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_url)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def safeLink(api: Api[T.Any, T.Any], endpoint: Api[T.Any, T.Any]) -> T.Any:  #147 (line in Coconut source)
    """
    safeLink :: (IsElem endpoint api, HasLink endpoint) => Proxy api -> Proxy endpoint -> MkLink endpoint Link
    -- a link to one of an API's routes (or the function that makes it, if that
    --  has arguments), or a ValueError if it isn't one of them
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(safeLink_)(ident, api, endpoint)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeLink)  #147 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def safeLink_(  #156 (line in Coconut source)
    toA: _coconut.typing.Callable[[Link], T.Any],  #157 (line in Coconut source)
    api: Api[T.Any, T.Any],  #158 (line in Coconut source)
    endpoint: Api[T.Any, T.Any]  #159 (line in Coconut source)
    ) -> T.Any:  #160 (line in Coconut source)
    """
    safeLink' :: (IsElem endpoint api, HasLink endpoint) => (Link -> a) -> Proxy api -> Proxy endpoint -> MkLink endpoint a
    """  #163 (line in Coconut source)
    known = [_in_url(route) for route in routesOf(api)]  #164 (line in Coconut source)
    if not all((_in_url(route) in known for route in routesOf(endpoint))):  #165 (line in Coconut source)
        raise ValueError(f"{endpoint} isn't in the API")  #166 (line in Coconut source)
    return _coconut_tail_call_of(allLinks_)(toA, endpoint)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeLink_)  #156 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def allLinks(api: Api[T.Any, T.Any]) -> T.Any:  #170 (line in Coconut source)
    """
    allLinks :: HasLink api => Proxy api -> MkLink api Link
    -- links to all of an API's routes, in the same shape as its client:
    --  users, user = allLinks(api)
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(allLinks_)(ident, api)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allLinks)  #170 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def allLinks_(toA: _coconut.typing.Callable[[Link], T.Any], api: Api[T.Any, T.Any]) -> T.Any:  #179 (line in Coconut source)
    """
    allLinks' :: HasLink api => (Link -> a) -> Proxy api -> MkLink api a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(eachRoute)(api, Link(), "linkArgs", False, addToLink, lambda _, link: toA(link))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allLinks_)  #179 (line in Coconut source)


__all__ = [  #186 (line in Coconut source)
    "Param",  #187 (line in Coconut source)
    "LinkArrayElementStyle",  #188 (line in Coconut source)
    "Link",  #189 (line in Coconut source)
    "linkURI",  #190 (line in Coconut source)
    "linkURI_",  #191 (line in Coconut source)
    "addToLink",  #192 (line in Coconut source)
    "safeLink",  #193 (line in Coconut source)
    "safeLink_",  #194 (line in Coconut source)
    "allLinks",  #195 (line in Coconut source)
    "allLinks_",  #196 (line in Coconut source)
    "SingleParam",  #197 (line in Coconut source)
    "ArrayElemParam",  #198 (line in Coconut source)
    "FlagParam",  #199 (line in Coconut source)
    "LinkArrayElementBracket",  #200 (line in Coconut source)
    "LinkArrayElementPlain"]  #201 (line in Coconut source)
