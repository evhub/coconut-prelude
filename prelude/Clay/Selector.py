#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdeb45f74

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Clay/Selector.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Selector (from the clay package): which elements a style is for. Haskell's

    a # hover ? css         is  (a & hover)(css)
    a ** b, a |> b          is  a ** b, a >> b      (b inside of a, or directly inside)
    a |+ b, a |~ b          is  a |+ b, a |~ b      (right after, or somewhere after)
    a <> b                  is  a <> b              (either)
    "#main" ? css           is  (star & "#main")(css), or selectorFromText("#main")(css)
    "href" ^= "x"           is  href `attrBegins` "x"

A str can be given in place of a selector or a refinement (such as ".active",
"#main", ":hover", or "@href").
"""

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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.deriving import deriving  #17 (line in Coconut source)
from prelude.base.deriving import Ord  #17 (line in Coconut source)


@deriving(Ord)  #20 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Predicate'))  #21 (line in Coconut source)
class _coconut_union_Predicate(_coconut.union_base):  #21 (line in Coconut source)
    """
    data Predicate
    -- one thing that has to be true of an element. (In Haskell's order, in which they're shown)
    """  #25 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Id], _coconut.typing.Type[Class], _coconut.typing.Type[Attr], _coconut.typing.Type[AttrVal], _coconut.typing.Type[AttrBegins], _coconut.typing.Type[AttrEnds], _coconut.typing.Type[AttrContains], _coconut.typing.Type[AttrSpace], _coconut.typing.Type[AttrHyph], _coconut.typing.Type[Pseudo], _coconut.typing.Type[PseudoFunc], _coconut.typing.Type[PseudoElem]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Predicate]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('Id', 'Class', 'Attr', 'AttrVal', 'AttrBegins', 'AttrEnds', 'AttrContains', 'AttrSpace', 'AttrHyph', 'Pseudo', 'PseudoFunc', 'PseudoElem')  #21 (line in Coconut source)
class Id(_coconut_union_Predicate, _coconut.NamedTuple("Id", [("name", 'str')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('name',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        name: str  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #26 (line in Coconut source)
class Class(_coconut_union_Predicate, _coconut.NamedTuple("Class", [("name", 'str')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('name',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        name: str  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #27 (line in Coconut source)
class Attr(_coconut_union_Predicate, _coconut.NamedTuple("Attr", [("name", 'str')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('name',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        name: str  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #28 (line in Coconut source)
class AttrVal(_coconut_union_Predicate, _coconut.NamedTuple("AttrVal", [("name", 'str'), ("val", 'str')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('name', 'val')  #29 (line in Coconut source)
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
        val: str  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, val,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'val'))  #29 (line in Coconut source)
class AttrBegins(_coconut_union_Predicate, _coconut.NamedTuple("AttrBegins", [("name", 'str'), ("val", 'str')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('name', 'val')  #30 (line in Coconut source)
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
        val: str  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, val,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'val'))  #30 (line in Coconut source)
class AttrEnds(_coconut_union_Predicate, _coconut.NamedTuple("AttrEnds", [("name", 'str'), ("val", 'str')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('name', 'val')  #31 (line in Coconut source)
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
        val: str  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, val,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'val'))  #31 (line in Coconut source)
class AttrContains(_coconut_union_Predicate, _coconut.NamedTuple("AttrContains", [("name", 'str'), ("val", 'str')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('name', 'val')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        name: str  #32 (line in Coconut source)
        val: str  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, val,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'val'))  #32 (line in Coconut source)
class AttrSpace(_coconut_union_Predicate, _coconut.NamedTuple("AttrSpace", [("name", 'str'), ("val", 'str')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('name', 'val')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        name: str  #33 (line in Coconut source)
        val: str  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, val,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'val'))  #33 (line in Coconut source)
class AttrHyph(_coconut_union_Predicate, _coconut.NamedTuple("AttrHyph", [("name", 'str'), ("val", 'str')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('name', 'val')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        name: str  #34 (line in Coconut source)
        val: str  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, val,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'val'))  #34 (line in Coconut source)
class Pseudo(_coconut_union_Predicate, _coconut.NamedTuple("Pseudo", [("name", 'str')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('name',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        name: str  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #35 (line in Coconut source)
class PseudoFunc(_coconut_union_Predicate, _coconut.NamedTuple("PseudoFunc", [("name", 'str'), ("args", '_coconut.typing.Sequence[str]')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('name', 'args')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        name: str  #36 (line in Coconut source)
        args: _coconut.typing.Sequence[str]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, args,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'args'))  #36 (line in Coconut source)
class PseudoElem(_coconut_union_Predicate, _coconut.NamedTuple("PseudoElem", [("name", 'str')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('name',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        name: str  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #37 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    Predicate: _coconut.typing.TypeAlias = Id | Class | Attr | AttrVal | AttrBegins | AttrEnds | AttrContains | AttrSpace | AttrHyph | Pseudo | PseudoFunc | PseudoElem  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_Predicate.__union_variants__ = (Id, Class, Attr, AttrVal, AttrBegins, AttrEnds, AttrContains, AttrSpace, AttrHyph, Pseudo, PseudoFunc, PseudoElem)  #21 (line in Coconut source)
    _coconut_union_Predicate.__union__ = _coconut_union_Predicate  #21 (line in Coconut source)
    Predicate = _coconut_union_Predicate  #21 (line in Coconut source)

class Refinement(_coconut.NamedTuple("Refinement", [("unFilter", 'T.Tuple[Predicate, ...]')])):  #40 (line in Coconut source)
    """
    newtype Refinement = Refinement { unFilter :: [Predicate] }
    -- what has to be true of an element. For a style that's inside of another one, hover(css) is
    --  Haskell's hover & css: what's outside, when it's hovered over
    """  #45 (line in Coconut source)

    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('unFilter',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        unFilter: T.Tuple[Predicate, ...]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unFilter,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    def __new__(cls, unFilter: T.Tuple[Predicate, ...]=()):  #40 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unFilter,))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #40 (line in Coconut source)
        _field_defaults = {"unFilter": __new__.__defaults__[0]}  #40 (line in Coconut source)

    @staticmethod  #47 (line in Coconut source)
    def __mempty__() -> Refinement:  #48 (line in Coconut source)
        return Refinement()  #48 (line in Coconut source)


    def __mappend__(self, other: Refined) -> Refinement:  #50 (line in Coconut source)
        return Refinement(  #50 (line in Coconut source)
            self.unFilter + refinement(other).unFilter)  #51 (line in Coconut source)


    __and__ = __mappend__  #54 (line in Coconut source)

    @_coconut_tco  #56 (line in Coconut source)
    def __call__(self, *css: T.Any) -> T.Any:  #56 (line in Coconut source)
        from prelude.Clay.Stylesheet import nested  #57 (line in Coconut source)
        from prelude.Clay.Stylesheet import Self  #57 (line in Coconut source)
        return _coconut_tail_call_of(nested)(Self(self), css)  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unFilter',))  #58 (line in Coconut source)

class _coconut_union_Path(_coconut.union_base):  #61 (line in Coconut source)
    """
    data Path f
    """  #64 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    if TYPE_CHECKING:  #61 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Star], _coconut.typing.Type[Elem], _coconut.typing.Type[Child], _coconut.typing.Type[Deep], _coconut.typing.Type[Adjacent], _coconut.typing.Type[Sibling], _coconut.typing.Type[Combined]], ...]]'  #61 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Path]]'  #61 (line in Coconut source)
    else:  #61 (line in Coconut source)
        _coconut_union_variants = ('Star', 'Elem', 'Child', 'Deep', 'Adjacent', 'Sibling', 'Combined')  #61 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Path = _coconut.class_named(_coconut_py_str('Path'))(_coconut_union_Path)  #61 (line in Coconut source)
class Star(_coconut_union_Path, _coconut.collections.namedtuple("Star", ()), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ()  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)

class Elem(_coconut_union_Path, _coconut.NamedTuple("Elem", [("name", 'str')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('name',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        name: str  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #66 (line in Coconut source)
class Child(_coconut_union_Path, _coconut.NamedTuple("Child", [("outer", 'Selector'), ("inner", 'Selector')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('outer', 'inner')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        outer: Selector  #67 (line in Coconut source)
        inner: Selector  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outer, inner,) = _coconut.data_field_getters(2)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outer', 'inner'))  #67 (line in Coconut source)
class Deep(_coconut_union_Path, _coconut.NamedTuple("Deep", [("outer", 'Selector'), ("inner", 'Selector')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('outer', 'inner')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        outer: Selector  #68 (line in Coconut source)
        inner: Selector  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outer, inner,) = _coconut.data_field_getters(2)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outer', 'inner'))  #68 (line in Coconut source)
class Adjacent(_coconut_union_Path, _coconut.NamedTuple("Adjacent", [("before", 'Selector'), ("after", 'Selector')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('before', 'after')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        before: Selector  #69 (line in Coconut source)
        after: Selector  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after'))  #69 (line in Coconut source)
class Sibling(_coconut_union_Path, _coconut.NamedTuple("Sibling", [("before", 'Selector'), ("after", 'Selector')]), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('before', 'after')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        before: Selector  #70 (line in Coconut source)
        after: Selector  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after,) = _coconut.data_field_getters(2)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after'))  #70 (line in Coconut source)
class Combined(_coconut_union_Path, _coconut.NamedTuple("Combined", [("left", 'Selector'), ("right", 'Selector')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('left', 'right')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        left: Selector  #71 (line in Coconut source)
        right: Selector  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #71 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    Path: _coconut.typing.TypeAlias = Star | Elem | Child | Deep | Adjacent | Sibling | Combined  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    _coconut_union_Path.__union_variants__ = (Star, Elem, Child, Deep, Adjacent, Sibling, Combined)  #61 (line in Coconut source)
    _coconut_union_Path.__union__ = _coconut_union_Path  #61 (line in Coconut source)
    Path = _coconut_union_Path  #61 (line in Coconut source)

class Selector(_coconut.NamedTuple("Selector", [("refinement", 'Refinement'), ("path", 'Path')])):  #74 (line in Coconut source)
    """
    type Selector = Fix SelectorF
    -- called with styles, it's Haskell's selector ? css
    """  #78 (line in Coconut source)

    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('refinement', 'path')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        refinement: Refinement  #74 (line in Coconut source)
        path: Path  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (refinement, path,) = _coconut.data_field_getters(2)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)

    @_coconut_tco  #80 (line in Coconut source)
    def __mappend__(self, other: Selected) -> Selector:  #80 (line in Coconut source)
        return _coconut_tail_call_of(_at)(  #80 (line in Coconut source)
            Combined(self, selector(other)))  #81 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __pow__(self, inner: Selected) -> Selector:  #84 (line in Coconut source)
        return _coconut_tail_call_of(deep)(self, inner)  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __rpow__(self, outer: Selected) -> Selector:  #86 (line in Coconut source)
        return _coconut_tail_call_of(deep)(outer, self)  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __rshift__(self, inner: Selected) -> Selector:  #88 (line in Coconut source)
        return _coconut_tail_call_of(child)(self, inner)  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __rrshift__(self, outer: Selected) -> Selector:  #90 (line in Coconut source)
        return _coconut_tail_call_of(child)(outer, self)  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __and__(self, more: Refined) -> Selector:  #92 (line in Coconut source)
        return _coconut_tail_call_of(with_)(self, more)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __call__(self, *css: T.Any) -> T.Any:  #94 (line in Coconut source)
        from prelude.Clay.Stylesheet import nested  #95 (line in Coconut source)
        from prelude.Clay.Stylesheet import Sub  #95 (line in Coconut source)
        return _coconut_tail_call_of(nested)(Sub(self), css)  #96 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('refinement', 'path'))  #96 (line in Coconut source)

if TYPE_CHECKING:  #99 (line in Coconut source)
    Selected = _coconut.TypeAliasType("Selected", '_coconut.typing.Union[Selector, str]')  # type: _coconut.typing.TypeAlias  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    Selected = _coconut_type_alias('Selected', '_coconut.typing.Union[Selector, str]', _coconut.globals())  #99 (line in Coconut source)

if TYPE_CHECKING:  #100 (line in Coconut source)
    Refined = _coconut.TypeAliasType("Refined", '_coconut.typing.Union[Refinement, Selector, str]')  # type: _coconut.typing.TypeAlias  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    Refined = _coconut_type_alias('Refined', '_coconut.typing.Union[Refinement, Selector, str]', _coconut.globals())  #100 (line in Coconut source)



def _at(path: Path) -> Selector:  #103 (line in Coconut source)
    return Selector(Refinement(), path)  #103 (line in Coconut source)


#: star :: Selector
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #103 (line in Coconut source)


star = _at(Star())  #107 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def element(name: str) -> Selector:  #110 (line in Coconut source)
    """
    element :: Text -> Selector
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(_at)(Elem(name))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(element)  #110 (line in Coconut source)


if TYPE_CHECKING:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def refinementFromText(s: str) -> Refinement:  #117 (line in Coconut source)
        """
    refinementFromText :: Text -> Refinement
    -- from "#id", ".class", ":pseudo", "::pseudo-element", "@attribute", or "attribute"
    """  #117 (line in Coconut source)

        _coconut_case_item_0 = s  #123 (line in Coconut source)
        if _coconut.bool():  #123 (line in Coconut source)
            _coconut_case_name_0 = _coconut_sentinel  #123 (line in Coconut source)
            return byId(_coconut_case_name_0)  #123 (line in Coconut source)
        _coconut_case_item_1 = s  #124 (line in Coconut source)
        if _coconut.bool():  #124 (line in Coconut source)
            _coconut_case_name_1 = _coconut_sentinel  #124 (line in Coconut source)
            return byClass(_coconut_case_name_1)  #124 (line in Coconut source)
        _coconut_case_item_2 = s  #125 (line in Coconut source)
        if _coconut.bool():  #125 (line in Coconut source)
            _coconut_case_name_2 = _coconut_sentinel  #125 (line in Coconut source)
            return Refinement((PseudoElem(_coconut_case_name_2),))  #125 (line in Coconut source)
        _coconut_case_item_3 = s  #126 (line in Coconut source)
        if _coconut.bool():  #126 (line in Coconut source)
            _coconut_case_name_3 = _coconut_sentinel  #126 (line in Coconut source)
            return pseudo(_coconut_case_name_3)  #126 (line in Coconut source)
        _coconut_case_item_4 = s  #127 (line in Coconut source)
        if _coconut.bool():  #127 (line in Coconut source)
            _coconut_case_name_4 = _coconut_sentinel  #127 (line in Coconut source)
            return attr(_coconut_case_name_4)  #127 (line in Coconut source)
        _coconut_case_name_5 = s  #128 (line in Coconut source)
        return attr(_coconut_case_name_5)  #128 (line in Coconut source)


else:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    @_coconut_match_params('1 s', {"s": 'str', "return": 'Refinement'})  #117 (line in Coconut source)
    def refinementFromText(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """
    refinementFromText :: Text -> Refinement
    -- from "#id", ".class", ":pseudo", "::pseudo-element", "@attribute", or "attribute"
    """  #117 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("#")):  #123 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0][1:]  #123 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_0  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                name = _coconut_match_set_name_name  #123 (line in Coconut source)

                return _coconut_tail_call_of(byId)(name)  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith(".")):  #124 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0][1:]  #124 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_1  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                name = _coconut_match_set_name_name  #124 (line in Coconut source)

                return _coconut_tail_call_of(byClass)(name)  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("::")):  #125 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0][2:]  #125 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_2  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                name = _coconut_match_set_name_name  #125 (line in Coconut source)

                return Refinement((PseudoElem(name),))  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith(":")):  #126 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0][1:]  #126 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_3  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                name = _coconut_match_set_name_name  #126 (line in Coconut source)

                return _coconut_tail_call_of(pseudo)(name)  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("@")):  #127 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0][1:]  #127 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_4  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                name = _coconut_match_set_name_name  #127 (line in Coconut source)

                return _coconut_tail_call_of(attr)(name)  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #128 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_5  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                name = _coconut_match_set_name_name  #128 (line in Coconut source)

                return _coconut_tail_call_of(attr)(name)  #128 (line in Coconut source)



        if _coconut_match_check_0 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def refinementFromText', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)




@_coconut_tco  #131 (line in Coconut source)
def selectorFromText(s: str) -> Selector:  #131 (line in Coconut source)
    """
    selectorFromText :: Text -> Selector
    -- an element, or star with a refinement
    """  #135 (line in Coconut source)
    if s[:1] in ("#", ".", ":", "@"):  #136 (line in Coconut source)
        return _coconut_tail_call_of((with_))(star, refinementFromText(s))  #136 (line in Coconut source)
    return _coconut_tail_call_of(element)(s)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectorFromText)  #131 (line in Coconut source)


if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def selector(s: Selected) -> Selector:  #139 (line in Coconut source)
        """A selector from any of the ways to write one."""  #139 (line in Coconut source)

        if _coconut.isinstance(s, str):  #142 (line in Coconut source)
            _coconut_case_s_0 = s  #142 (line in Coconut source)
            return selectorFromText(_coconut_case_s_0)  #142 (line in Coconut source)
        if _coconut.isinstance(s, Selector):  #143 (line in Coconut source)
            _coconut_case_s_1 = s  #143 (line in Coconut source)
            return _coconut_case_s_1  #143 (line in Coconut source)
        raise TypeError(f"{s!r} isn't a selector")  #145 (line in Coconut source)


else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'Selected', "return": 'Selector'})  #139 (line in Coconut source)
    def selector(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)
        """A selector from any of the ways to write one."""  #139 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #139 (line in Coconut source)
        if not _coconut_match_check_1:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #142 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_6, str):  #142 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_6  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_1 = True  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)
                s = _coconut_match_set_name_s  #142 (line in Coconut source)

                return _coconut_tail_call_of(selectorFromText)(s)  #142 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #143 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_7, Selector):  #143 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_7  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                s = _coconut_match_set_name_s  #143 (line in Coconut source)

                return s  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #144 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)
                s = _coconut_match_set_name_s  #144 (line in Coconut source)

                raise TypeError(f"{s!r} isn't a selector")  #145 (line in Coconut source)



        if _coconut_match_check_1 is False:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def selector', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)




if TYPE_CHECKING:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def refinement(r: Refined) -> Refinement:  #148 (line in Coconut source)
        """
    A refinement from any of the ways to write one, which includes the elements that are attributes
    too (abbr, cite, data_, form, label, span, style, and title).
    """  #148 (line in Coconut source)

        if _coconut.isinstance(r, str):  #154 (line in Coconut source)
            _coconut_case_r_0 = r  #154 (line in Coconut source)
            return refinementFromText(_coconut_case_r_0)  #154 (line in Coconut source)
        if _coconut.isinstance(r, Refinement):  #155 (line in Coconut source)
            _coconut_case_r_1 = r  #155 (line in Coconut source)
            return _coconut_case_r_1  #155 (line in Coconut source)
        if _coconut.isinstance(r, Selector) and _coconut.isinstance(r.refinement, Refinement) and _coconut.isinstance(r.refinement.unFilter, _coconut.abc.Sequence) and not _coconut.isinstance(r.refinement.unFilter, (_coconut.str, _coconut.bytes)) and _coconut.len(r.refinement.unFilter) == 0 and _coconut.isinstance(r.path, Elem) and _coconut.bool():  #156 (line in Coconut source)
            name = r.path.name  #156 (line in Coconut source)
            return attr(name)  #156 (line in Coconut source)
        raise TypeError(f"{r!r} isn't a refinement")  #158 (line in Coconut source)


else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('0 r', {"r": 'Refined', "return": 'Refinement'})  #148 (line in Coconut source)
    def refinement(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """
    A refinement from any of the ways to write one, which includes the elements that are attributes
    too (abbr, cite, data_, form, label, span, style, and title).
    """  #148 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
        if not _coconut_match_check_2:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #154 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_9, str):  #154 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_9  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                r = _coconut_match_set_name_r  #154 (line in Coconut source)

                return _coconut_tail_call_of(refinementFromText)(r)  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #155 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_10, Refinement):  #155 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_10  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                r = _coconut_match_set_name_r  #155 (line in Coconut source)

                return r  #155 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Selector):  #156 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Selector and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, Selector, 'Selector', 2)  #156 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #156 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12[0]  #156 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12[1]  #156 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_13, Refinement)) and (_coconut.isinstance(_coconut_match_temp_14, Elem)):  #156 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Refinement and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, Refinement, 'Refinement', 1)  #156 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Elem and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Elem, 'Elem', 1)  #156 (line in Coconut source)
                            if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #156 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_temp_15[0]  #156 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_16[0]  #156 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 0):  #156 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                                        _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                name = _coconut_match_set_name_name  #156 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #156 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Selector(Refinement(()), Elem(name)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)

                return _coconut_tail_call_of(attr)(name)  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #157 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_18  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                r = _coconut_match_set_name_r  #157 (line in Coconut source)

                raise TypeError(f"{r!r} isn't a refinement")  #158 (line in Coconut source)



        if _coconut_match_check_2 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def refinement', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




@_coconut_tco  #161 (line in Coconut source)
def deep(outer: Selected, inner: Selected) -> Selector:  #161 (line in Coconut source)
    """
    deep, (**) :: Selector -> Selector -> Selector
    -- inner, somewhere inside of outer
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(_at)(Deep(selector(outer), selector(inner)))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deep)  #161 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def child(outer: Selected, inner: Selected) -> Selector:  #169 (line in Coconut source)
    """
    child, (|>) :: Selector -> Selector -> Selector
    -- inner, directly inside of outer
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_at)(Child(selector(outer), selector(inner)))  #174 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(child)  #169 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _coconut_op_U7c_U2b(before: Selected, after: Selected) -> Selector:  #181 (line in Coconut source)
    """
    (|+) :: Selector -> Selector -> Selector
    -- after, right after before
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(_at)(Adjacent(selector(before), selector(after)))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U2b)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _coconut_op_U7c_U7e(before: Selected, after: Selected) -> Selector:  #189 (line in Coconut source)
    """
    (|~) :: Selector -> Selector -> Selector
    -- after, somewhere after before, with the same parent
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(_at)(Sibling(selector(before), selector(after)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7e)  #189 (line in Coconut source)


def with_(s: Selected, more: Refined) -> Selector:  #197 (line in Coconut source)
    """
    with, (#) :: Selector -> Refinement -> Selector
    """  #200 (line in Coconut source)
    _coconut_match_to_0 = selector(s)  #201 (line in Coconut source)
    _coconut_match_check_3 = False  #201 (line in Coconut source)
    if TYPE_CHECKING:  #201 (line in Coconut source)
        _coconut_match_set_name_outer = _coconut.unmatched  #201 (line in Coconut source)
        _coconut_match_set_name_path = _coconut.unmatched  #201 (line in Coconut source)
        _coconut_where_outer_0 = _coconut.unmatched  #201 (line in Coconut source)
        _coconut_where_path_0 = _coconut.unmatched  #201 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Selector):  #201 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_to_0 if _coconut_type(_coconut_match_to_0) is Selector and _coconut.len(_coconut_match_to_0) == 2 else _coconut_match_data_fields(_coconut_match_to_0, Selector, 'Selector', 2)  #201 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #201 (line in Coconut source)
            _coconut_match_set_name_outer = _coconut_match_temp_19[0]  #201 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_19[1]  #201 (line in Coconut source)
            _coconut_match_check_3 = True  #201 (line in Coconut source)
    if _coconut_match_check_3:  #201 (line in Coconut source)
        _coconut_where_outer_0 = _coconut_match_set_name_outer  #201 (line in Coconut source)
        _coconut_where_path_0 = _coconut_match_set_name_path  #201 (line in Coconut source)
    if _coconut_match_check_3 is False:  #201 (line in Coconut source)
        raise _coconut_MatchError('Selector(outer, path) = selector(s)', _coconut_match_to_0)  #201 (line in Coconut source)



    return Selector(_coconut_where_outer_0.__mappend__(more), _coconut_where_path_0)  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #197 (line in Coconut source)


def byId(name: str) -> Refinement:  #205 (line in Coconut source)
    """
    byId :: Text -> Refinement
    """  #208 (line in Coconut source)
    return Refinement((Id(name),))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byId)  #205 (line in Coconut source)


def byClass(name: str) -> Refinement:  #212 (line in Coconut source)
    """
    byClass :: Text -> Refinement
    """  #215 (line in Coconut source)
    return Refinement((Class(name),))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byClass)  #212 (line in Coconut source)


def pseudo(name: str) -> Refinement:  #219 (line in Coconut source)
    """
    pseudo :: Text -> Refinement
    """  #222 (line in Coconut source)
    return Refinement((Pseudo(name),))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pseudo)  #219 (line in Coconut source)


def func(name: str, args: _coconut.typing.Sequence[str]) -> Refinement:  #226 (line in Coconut source)
    """
    func :: Text -> [Text] -> Refinement
    -- a pseudo-class with arguments: func("nth-child", ["2n"])
    """  #230 (line in Coconut source)
    return Refinement((PseudoFunc(name, tuple(args)),))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(func)  #226 (line in Coconut source)


def attr(name: str) -> Refinement:  #234 (line in Coconut source)
    """
    attr :: Text -> Refinement
    -- has an attribute
    """  #238 (line in Coconut source)
    return Refinement((Attr(name),))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attr)  #234 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _name_of(a: Refined) -> str:  #242 (line in Coconut source)
    _coconut_case_match_to_0 = refinement(a)  #242 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #243 (line in Coconut source)
    if TYPE_CHECKING:  #243 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #243 (line in Coconut source)
        name = _coconut.unmatched  #243 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Refinement):  #243 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Refinement and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Refinement, 'Refinement', 1)  #243 (line in Coconut source)
        if _coconut_match_temp_20 is not None:  #243 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_temp_20[0]  #243 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 1):  #243 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_temp_21[0]  #243 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Attr):  #243 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, Attr, 'Attr', 1)  #243 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #243 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_23[0]  #243 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #243 (line in Coconut source)
    if _coconut_case_match_check_0:  #243 (line in Coconut source)
        name = _coconut_match_set_name_name  #243 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #243 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Refinement((Attr(name),))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #243 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #243 (line in Coconut source)
        return name  #243 (line in Coconut source)
    return _coconut_tail_call_of(_not_an_attribute)(a)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_of)  #242 (line in Coconut source)


def _not_an_attribute(a: T.Any) -> T.Any:  #247 (line in Coconut source)
    raise TypeError(f"{a!r} isn't an attribute")  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_an_attribute)  #247 (line in Coconut source)


def attrVal(a: Refined, val: str) -> Refinement:  #251 (line in Coconut source)
    """
    (@=) :: Text -> Text -> Refinement
    -- an attribute has this value
    """  #255 (line in Coconut source)
    return Refinement((AttrVal(_name_of(a), val),))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrVal)  #251 (line in Coconut source)


def attrBegins(a: Refined, val: str) -> Refinement:  #259 (line in Coconut source)
    """
    (^=) :: Text -> Text -> Refinement
    """  #262 (line in Coconut source)
    return Refinement((AttrBegins(_name_of(a), val),))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrBegins)  #259 (line in Coconut source)


def attrEnds(a: Refined, val: str) -> Refinement:  #266 (line in Coconut source)
    """
    ($=) :: Text -> Text -> Refinement
    """  #269 (line in Coconut source)
    return Refinement((AttrEnds(_name_of(a), val),))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrEnds)  #266 (line in Coconut source)


def attrContains(a: Refined, val: str) -> Refinement:  #273 (line in Coconut source)
    """
    (*=) :: Text -> Text -> Refinement
    """  #276 (line in Coconut source)
    return Refinement((AttrContains(_name_of(a), val),))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrContains)  #273 (line in Coconut source)


def attrSpace(a: Refined, val: str) -> Refinement:  #280 (line in Coconut source)
    """
    (~=) :: Text -> Text -> Refinement
    -- one of the words in an attribute, which has spaces between them, is this
    """  #284 (line in Coconut source)
    return Refinement((AttrSpace(_name_of(a), val),))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrSpace)  #280 (line in Coconut source)


def attrHyph(a: Refined, val: str) -> Refinement:  #288 (line in Coconut source)
    """
    (|=) :: Text -> Text -> Refinement
    -- an attribute is this, or begins with this and a hyphen
    """  #292 (line in Coconut source)
    return Refinement((AttrHyph(_name_of(a), val),))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrHyph)  #288 (line in Coconut source)


__all__ = ["_coconut_op_U7c_U2b", "_coconut_op_U7c_U7e",  #296 (line in Coconut source)
    "star",  #299 (line in Coconut source)
    "Predicate",  #300 (line in Coconut source)
    "Id",  #301 (line in Coconut source)
    "Class",  #302 (line in Coconut source)
    "Attr",  #303 (line in Coconut source)
    "AttrVal",  #304 (line in Coconut source)
    "AttrBegins",  #305 (line in Coconut source)
    "AttrEnds",  #306 (line in Coconut source)
    "AttrContains",  #307 (line in Coconut source)
    "AttrSpace",  #308 (line in Coconut source)
    "AttrHyph",  #309 (line in Coconut source)
    "Pseudo",  #310 (line in Coconut source)
    "PseudoFunc",  #311 (line in Coconut source)
    "PseudoElem",  #312 (line in Coconut source)
    "Refinement",  #313 (line in Coconut source)
    "Path",  #314 (line in Coconut source)
    "Star",  #315 (line in Coconut source)
    "Elem",  #316 (line in Coconut source)
    "Child",  #317 (line in Coconut source)
    "Deep",  #318 (line in Coconut source)
    "Adjacent",  #319 (line in Coconut source)
    "Sibling",  #320 (line in Coconut source)
    "Combined",  #321 (line in Coconut source)
    "Selector",  #322 (line in Coconut source)
    "Selected",  #323 (line in Coconut source)
    "Refined",  #324 (line in Coconut source)
    "element",  #325 (line in Coconut source)
    "refinementFromText",  #326 (line in Coconut source)
    "selectorFromText",  #327 (line in Coconut source)
    "selector",  #328 (line in Coconut source)
    "refinement",  #329 (line in Coconut source)
    "deep",  #330 (line in Coconut source)
    "child",  #331 (line in Coconut source)
    "with_",  #332 (line in Coconut source)
    "byId",  #333 (line in Coconut source)
    "byClass",  #334 (line in Coconut source)
    "pseudo",  #335 (line in Coconut source)
    "func",  #336 (line in Coconut source)
    "attr",  #337 (line in Coconut source)
    "attrVal",  #338 (line in Coconut source)
    "attrBegins",  #339 (line in Coconut source)
    "attrEnds",  #340 (line in Coconut source)
    "attrContains",  #341 (line in Coconut source)
    "attrSpace",  #342 (line in Coconut source)
    "attrHyph"]  #343 (line in Coconut source)
