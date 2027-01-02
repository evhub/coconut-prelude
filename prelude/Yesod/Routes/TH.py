#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x869ef626

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Yesod/Routes/TH.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Routes.TH: what a site's routes are, as Yesod.Routes.Parse reads them
and Yesod.Routes.Class uses them. (In Haskell, this is also where they're made
into code. Here, Yesod.Routes.Class does what that code would.)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #12 (line in Coconut source)
class _coconut_union_Piece(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #12 (line in Coconut source)
    """
    data Piece typ = Static String | Dynamic typ
    -- a piece of a path: always the same, or one of a route's fields
    """  #16 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    if TYPE_CHECKING:  #12 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Piece[_coconut.typing.Any]], ...]]'  #12 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Piece[_coconut.typing.Any]]]'  #12 (line in Coconut source)
    else:  #12 (line in Coconut source)
        _coconut_union_variants = ('Static', 'Dynamic')  #12 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Piece = _coconut.class_named(_coconut_py_str('Piece'))(_coconut_union_Piece)  #12 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_data_fields_Static(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #17 (line in Coconut source)
        __match_args__ = ('piece',)  #17 (line in Coconut source)
        def __new__(cls, piece: 'str') -> 'Static[_coconut.typing.Any]':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def piece(self) -> 'str':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    class _coconut_data_fields_Static(_coconut.NamedTuple("Static", [("piece", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #17 (line in Coconut source)
        __slots__ = ()  #17 (line in Coconut source)
class Static(_coconut_union_Piece[_coconut_typevar_A_0], _coconut_data_fields_Static[_coconut_typevar_A_0], _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('piece',)  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        piece: str  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (piece,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('piece',))  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_Dynamic(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __match_args__ = ('typ',)  #18 (line in Coconut source)
        def __new__(cls, typ: '_coconut_typevar_A_0'):  #18 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def typ(self) -> '_coconut_typevar_A_0':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields_Dynamic(_coconut.NamedTuple("Dynamic", [("typ", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
class Dynamic(_coconut_union_Piece[_coconut_typevar_A_0], _coconut_data_fields_Dynamic[_coconut_typevar_A_0], _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('typ',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        typ: _coconut_typevar_A_0  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (typ,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('typ',))  #18 (line in Coconut source)


if TYPE_CHECKING:  #12 (line in Coconut source)
    Piece: _coconut.typing.TypeAlias = _coconut.typing.Union[Static[_coconut_typevar_A_0], Dynamic[_coconut_typevar_A_0]]  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _coconut_union_Piece.__union_variants__ = (Static, Dynamic)  #12 (line in Coconut source)
    _coconut_union_Piece.__union__ = _coconut_union_Piece  #12 (line in Coconut source)
    Piece = _coconut_union_Piece  #12 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #21 (line in Coconut source)
class _coconut_union_Dispatch(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #21 (line in Coconut source)
    """
    data Dispatch typ
        = Methods { methodsMulti :: Maybe typ, methodsMethods :: [String] }
        | Subsite { subsiteType :: typ, subsiteFunc :: String }
    -- what a route leads to: a handler for each method (or one for any, if no
    --  methods are given), or another site. A multi is a field for the rest of
    --  the path.
    """  #29 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Dispatch[_coconut.typing.Any]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Dispatch[_coconut.typing.Any]]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('Methods', 'Subsite')  #21 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Dispatch = _coconut.class_named(_coconut_py_str('Dispatch'))(_coconut_union_Dispatch)  #21 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Methods(_coconut.typing.Tuple['Maybe[_coconut_typevar_A_1]', '_coconut.typing.Sequence[str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #30 (line in Coconut source)
        __match_args__ = ('methodsMulti', 'methodsMethods')  #30 (line in Coconut source)
        def __new__(cls, methodsMulti: 'Maybe[_coconut_typevar_A_1]', methodsMethods: '_coconut.typing.Sequence[str]'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def methodsMulti(self) -> 'Maybe[_coconut_typevar_A_1]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def methodsMethods(self) -> '_coconut.typing.Sequence[str]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Methods(_coconut.NamedTuple("Methods", [("methodsMulti", 'Maybe[_coconut_typevar_A_1]'), ("methodsMethods", '_coconut.typing.Sequence[str]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Methods(_coconut_union_Dispatch[_coconut_typevar_A_1], _coconut_data_fields_Methods[_coconut_typevar_A_1], _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('methodsMulti', 'methodsMethods')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        methodsMulti: Maybe[_coconut_typevar_A_1]  #30 (line in Coconut source)
        methodsMethods: _coconut.typing.Sequence[str]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (methodsMulti, methodsMethods,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('methodsMulti', 'methodsMethods'))  #30 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_Subsite(_coconut.typing.Tuple['_coconut_typevar_A_1', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #31 (line in Coconut source)
        __match_args__ = ('subsiteType', 'subsiteFunc')  #31 (line in Coconut source)
        def __new__(cls, subsiteType: '_coconut_typevar_A_1', subsiteFunc: 'str'):  #31 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def subsiteType(self) -> '_coconut_typevar_A_1':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def subsiteFunc(self) -> 'str':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_Subsite(_coconut.NamedTuple("Subsite", [("subsiteType", '_coconut_typevar_A_1'), ("subsiteFunc", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class Subsite(_coconut_union_Dispatch[_coconut_typevar_A_1], _coconut_data_fields_Subsite[_coconut_typevar_A_1], _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('subsiteType', 'subsiteFunc')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        subsiteType: _coconut_typevar_A_1  #31 (line in Coconut source)
        subsiteFunc: str  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (subsiteType, subsiteFunc,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('subsiteType', 'subsiteFunc'))  #31 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    Dispatch: _coconut.typing.TypeAlias = _coconut.typing.Union[Methods[_coconut_typevar_A_1], Subsite[_coconut_typevar_A_1]]  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_Dispatch.__union_variants__ = (Methods, Subsite)  #21 (line in Coconut source)
    _coconut_union_Dispatch.__union__ = _coconut_union_Dispatch  #21 (line in Coconut source)
    Dispatch = _coconut_union_Dispatch  #21 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_Resource(_coconut.typing.Tuple['str', '_coconut.typing.Sequence[Piece[_coconut_typevar_A_2]]', 'Dispatch[_coconut_typevar_A_2]', '_coconut.typing.Sequence[str]', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #34 (line in Coconut source)
        __match_args__ = ('resourceName', 'resourcePieces', 'resourceDispatch', 'resourceAttrs', 'resourceCheck')  #34 (line in Coconut source)
        def __new__(cls,  #34 (line in Coconut source)
            resourceName: 'str',  #35 (line in Coconut source)
            resourcePieces: '_coconut.typing.Sequence[Piece[_coconut_typevar_A_2]]',  #36 (line in Coconut source)
            resourceDispatch: 'Dispatch[_coconut_typevar_A_2]',  #37 (line in Coconut source)
            resourceAttrs: '_coconut.typing.Sequence[str]',  #38 (line in Coconut source)
            resourceCheck: 'bool'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def resourceName(self) -> 'str':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def resourcePieces(self) -> '_coconut.typing.Sequence[Piece[_coconut_typevar_A_2]]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def resourceDispatch(self) -> 'Dispatch[_coconut_typevar_A_2]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def resourceAttrs(self) -> '_coconut.typing.Sequence[str]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def resourceCheck(self) -> 'bool':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_Resource(_coconut.NamedTuple("Resource", [("resourceName", 'str'), ("resourcePieces", '_coconut.typing.Sequence[Piece[_coconut_typevar_A_2]]'), ("resourceDispatch", 'Dispatch[_coconut_typevar_A_2]'), ("resourceAttrs", '_coconut.typing.Sequence[str]'), ("resourceCheck", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class Resource(_coconut_data_fields_Resource[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #34 (line in Coconut source)
    """
    data Resource typ = Resource
        { resourceName :: String
        , resourcePieces :: [Piece typ]
        , resourceDispatch :: Dispatch typ
        , resourceAttrs :: [String]
        , resourceCheck :: CheckOverlap
        }
    """  #49 (line in Coconut source)


    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('resourceName', 'resourcePieces', 'resourceDispatch', 'resourceAttrs', 'resourceCheck')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        resourceName: str  #34 (line in Coconut source)
        resourcePieces: _coconut.typing.Sequence[Piece[_coconut_typevar_A_2]]  #34 (line in Coconut source)
        resourceDispatch: Dispatch[_coconut_typevar_A_2]  #34 (line in Coconut source)
        resourceAttrs: _coconut.typing.Sequence[str]  #34 (line in Coconut source)
        resourceCheck: bool  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resourceName, resourcePieces, resourceDispatch, resourceAttrs, resourceCheck,) = _coconut.data_field_getters(5)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    def __new__(cls,  #34 (line in Coconut source)
        resourceName: str,  #35 (line in Coconut source)
        resourcePieces: _coconut.typing.Sequence[Piece[_coconut_typevar_A_2]],  #36 (line in Coconut source)
        resourceDispatch: Dispatch[_coconut_typevar_A_2],  #37 (line in Coconut source)
        resourceAttrs: _coconut.typing.Sequence[str]=(),  #38 (line in Coconut source)
        resourceCheck: bool=True):  #39 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (resourceName, resourcePieces, resourceDispatch, resourceAttrs, resourceCheck))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #34 (line in Coconut source)
        _field_defaults = {"resourceAttrs": __new__.__defaults__[0], "resourceCheck": __new__.__defaults__[1]}  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resourceName', 'resourcePieces', 'resourceDispatch', 'resourceAttrs', 'resourceCheck'))  #34 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #52 (line in Coconut source)
if TYPE_CHECKING:  #52 (line in Coconut source)
    class _coconut_type_first_ResourceTree(_coconut.type_first['ResourceTree']): pass  # pyright: ignore[reportMissingTypeArgument]  #52 (line in Coconut source)
class _coconut_union_ResourceTree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_3]):  #52 (line in Coconut source)
    """
    data ResourceTree typ
        = ResourceLeaf (Resource typ)
        | ResourceParent String CheckOverlap (Set String) [Piece typ] [ResourceTree typ]
    -- a route, or several that start in the same way
    """  #58 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ResourceTree[_coconut.typing.Any]], ...]]'  #52 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ResourceTree[_coconut.typing.Any]]]'  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        _coconut_union_variants = ('ResourceLeaf', 'ResourceParent')  #52 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ResourceTree = _coconut.class_named(_coconut_py_str('ResourceTree'))(_coconut_union_ResourceTree)  #52 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_tuple_ResourceLeaf(_coconut.typing.Tuple['Resource[_coconut_typevar_A_3]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #59 (line in Coconut source)
        pass  #59 (line in Coconut source)
    class _coconut_data_fields_ResourceLeaf(_coconut_type_first_ResourceTree, _coconut_data_tuple_ResourceLeaf[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #59 (line in Coconut source)
        __match_args__ = ('resource',)  #59 (line in Coconut source)
        def __new__(cls, resource: 'Resource[_coconut_typevar_A_3]'):  #59 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def resource(self) -> 'Resource[_coconut_typevar_A_3]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields_ResourceLeaf(_coconut.NamedTuple("ResourceLeaf", [("resource", 'Resource[_coconut_typevar_A_3]')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class ResourceLeaf(_coconut_union_ResourceTree[_coconut_typevar_A_3], _coconut_data_fields_ResourceLeaf[_coconut_typevar_A_3], _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('resource',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        resource: Resource[_coconut_typevar_A_3]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resource,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resource',))  #59 (line in Coconut source)

if TYPE_CHECKING:  #61 (line in Coconut source)
    class _coconut_data_tuple_ResourceParent(_coconut.typing.Tuple['str', 'bool', 'T.AbstractSet[str]', '_coconut.typing.Sequence[Piece[_coconut_typevar_A_3]]', '_coconut.typing.Sequence[ResourceTree[_coconut_typevar_A_3]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #61 (line in Coconut source)
        pass  #61 (line in Coconut source)
    class _coconut_data_fields_ResourceParent(_coconut_type_first_ResourceTree, _coconut_data_tuple_ResourceParent[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #61 (line in Coconut source)
        __match_args__ = ('parentName', 'parentCheck', 'parentAttrs', 'parentPieces', 'parentChildren')  #61 (line in Coconut source)
        def __new__(cls,  #61 (line in Coconut source)
            parentName: 'str',  #62 (line in Coconut source)
            parentCheck: 'bool',  #63 (line in Coconut source)
            parentAttrs: 'T.AbstractSet[str]',  #64 (line in Coconut source)
            parentPieces: '_coconut.typing.Sequence[Piece[_coconut_typevar_A_3]]',  #65 (line in Coconut source)
            parentChildren: '_coconut.typing.Sequence[ResourceTree[_coconut_typevar_A_3]]'):  #66 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def parentName(self) -> 'str':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def parentCheck(self) -> 'bool':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def parentAttrs(self) -> 'T.AbstractSet[str]':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def parentPieces(self) -> '_coconut.typing.Sequence[Piece[_coconut_typevar_A_3]]':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def parentChildren(self) -> '_coconut.typing.Sequence[ResourceTree[_coconut_typevar_A_3]]':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    class _coconut_data_fields_ResourceParent(_coconut.NamedTuple("ResourceParent", [("parentName", 'str'), ("parentCheck", 'bool'), ("parentAttrs", 'T.AbstractSet[str]'), ("parentPieces", '_coconut.typing.Sequence[Piece[_coconut_typevar_A_3]]'), ("parentChildren", '_coconut.typing.Sequence[ResourceTree[_coconut_typevar_A_3]]')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #61 (line in Coconut source)
        __slots__ = ()  #61 (line in Coconut source)
class ResourceParent(_coconut_union_ResourceTree[_coconut_typevar_A_3], _coconut_data_fields_ResourceParent[_coconut_typevar_A_3], _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('parentName', 'parentCheck', 'parentAttrs', 'parentPieces', 'parentChildren')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        parentName: str  #61 (line in Coconut source)
        parentCheck: bool  #61 (line in Coconut source)
        parentAttrs: T.AbstractSet[str]  #61 (line in Coconut source)
        parentPieces: _coconut.typing.Sequence[Piece[_coconut_typevar_A_3]]  #61 (line in Coconut source)
        parentChildren: _coconut.typing.Sequence[ResourceTree[_coconut_typevar_A_3]]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parentName, parentCheck, parentAttrs, parentPieces, parentChildren,) = _coconut.data_field_getters(5)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parentName', 'parentCheck', 'parentAttrs', 'parentPieces', 'parentChildren'))  #61 (line in Coconut source)


if TYPE_CHECKING:  #52 (line in Coconut source)
    _coconut_never_type_ResourceTree: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_ResourceLeaf[_coconut.typing.Any], _coconut_data_tuple_ResourceParent[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #52 (line in Coconut source)
    ResourceTree: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_ResourceTree, ResourceLeaf[_coconut_typevar_A_3], ResourceParent[_coconut_typevar_A_3]]  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _coconut_union_ResourceTree.__union_variants__ = (ResourceLeaf, ResourceParent)  #52 (line in Coconut source)
    _coconut_union_ResourceTree.__union__ = _coconut_union_ResourceTree  #52 (line in Coconut source)
    ResourceTree = _coconut_union_ResourceTree  #52 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #70 (line in Coconut source)

def resourceMulti(r: Resource[_coconut_typevar_A_4]) -> Maybe[_coconut_typevar_A_4]:  #70 (line in Coconut source)
    """
    resourceMulti :: Resource typ -> Maybe typ
    """  #73 (line in Coconut source)
    _coconut_case_match_to_0 = r.resourceDispatch  #74 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #75 (line in Coconut source)
        _coconut_match_set_name_multi = _coconut.unmatched  #75 (line in Coconut source)
        multi = _coconut.unmatched  #75 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Methods):  #75 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Methods and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Methods, 'Methods', 2)  #75 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #75 (line in Coconut source)
            _coconut_match_set_name_multi = _coconut_match_temp_0[0]  #75 (line in Coconut source)
            _coconut_case_match_check_0 = True  #75 (line in Coconut source)
    if _coconut_case_match_check_0:  #75 (line in Coconut source)
        multi = _coconut_match_set_name_multi  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
        return multi  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Subsite):  #76 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Subsite and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Subsite, 'Subsite', 2)  #76 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
            return nothing  #76 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Methods) or _coconut.isinstance(_coconut_case_match_to_0, Subsite):  #74 (line in Coconut source)
                _coconut.match_already_handled()  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #74 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #74 (line in Coconut source)

    raise _coconut_MatchError('match r.resourceDispatch:', _coconut_case_match_to_0)  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceMulti)  #70 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #79 (line in Coconut source)
    def resourceTreePieces(tree: ResourceTree[_coconut_typevar_A_5]) -> _coconut.typing.Sequence[Piece[_coconut_typevar_A_5]]:  #79 (line in Coconut source)
        """
    resourceTreePieces :: ResourceTree typ -> [Piece typ]
    """  #79 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #79 (line in Coconut source)
            if _coconut.isinstance(tree, ResourceLeaf) or _coconut.isinstance(tree, ResourceParent):  #79 (line in Coconut source)
                pass  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #79 (line in Coconut source)
        if _coconut.isinstance(tree, ResourceLeaf):  #84 (line in Coconut source)
            r = tree.resource  #84 (line in Coconut source)
            return r.resourcePieces  #84 (line in Coconut source)
        if _coconut.isinstance(tree, ResourceParent):  #85 (line in Coconut source)
            pieces = tree.parentPieces  #85 (line in Coconut source)
            return pieces  #85 (line in Coconut source)


        raise _coconut.NotImplementedError  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    @_coconut_match_params('1 tree')  #79 (line in Coconut source)
    def resourceTreePieces(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        """
    resourceTreePieces :: ResourceTree typ -> [Piece typ]
    """  #79 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ResourceLeaf):  #84 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ResourceLeaf and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, ResourceLeaf, 'ResourceLeaf', 1)  #84 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_3[0]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                r = _coconut_match_set_name_r  #84 (line in Coconut source)

                return r.resourcePieces  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ResourceParent):  #85 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is ResourceParent and _coconut.len(_coconut_match_temp_4) == 5 else _coconut_match_data_fields(_coconut_match_temp_4, ResourceParent, 'ResourceParent', 5)  #85 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_pieces = _coconut_match_temp_5[3]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                pieces = _coconut_match_set_name_pieces  #85 (line in Coconut source)

                return pieces  #85 (line in Coconut source)



        if _coconut_match_check_0 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def resourceTreePieces[A]', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




if TYPE_CHECKING:  #88 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #88 (line in Coconut source)
    def resourceTreeName(tree: ResourceTree[_coconut_typevar_A_6]) -> str:  #88 (line in Coconut source)
        """
    resourceTreeName :: ResourceTree typ -> String
    """  #88 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #88 (line in Coconut source)
            if _coconut.isinstance(tree, ResourceLeaf) or _coconut.isinstance(tree, ResourceParent):  #88 (line in Coconut source)
                pass  #88 (line in Coconut source)
            else:  #88 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #88 (line in Coconut source)
        if _coconut.isinstance(tree, ResourceLeaf):  #93 (line in Coconut source)
            r = tree.resource  #93 (line in Coconut source)
            return r.resourceName  #93 (line in Coconut source)
        if _coconut.isinstance(tree, ResourceParent):  #94 (line in Coconut source)
            name = tree.parentName  #94 (line in Coconut source)
            return name  #94 (line in Coconut source)


        raise _coconut.NotImplementedError  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    @_coconut_match_params('1 tree', {"return": 'str'})  #88 (line in Coconut source)
    def resourceTreeName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        """
    resourceTreeName :: ResourceTree typ -> String
    """  #88 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        if not _coconut_match_check_1:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ResourceLeaf):  #93 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ResourceLeaf and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, ResourceLeaf, 'ResourceLeaf', 1)  #93 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_7[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                r = _coconut_match_set_name_r  #93 (line in Coconut source)

                return r.resourceName  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ResourceParent):  #94 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ResourceParent and _coconut.len(_coconut_match_temp_8) == 5 else _coconut_match_data_fields(_coconut_match_temp_8, ResourceParent, 'ResourceParent', 5)  #94 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_9[0]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                name = _coconut_match_set_name_name  #94 (line in Coconut source)

                return name  #94 (line in Coconut source)



        if _coconut_match_check_1 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def resourceTreeName[A]', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #97 (line in Coconut source)
if TYPE_CHECKING:  #97 (line in Coconut source)
    class _coconut_data_fields_ParentDetails(_coconut.typing.Tuple['str', '_coconut.typing.Sequence[Piece[_coconut_typevar_A_7]]', 'T.AbstractSet[str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #97 (line in Coconut source)
        __match_args__ = ('pdName', 'pdPieces', 'pdAttrs')  #97 (line in Coconut source)
        def __new__(cls, pdName: 'str', pdPieces: '_coconut.typing.Sequence[Piece[_coconut_typevar_A_7]]', pdAttrs: 'T.AbstractSet[str]'):  #97 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def pdName(self) -> 'str':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def pdPieces(self) -> '_coconut.typing.Sequence[Piece[_coconut_typevar_A_7]]':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def pdAttrs(self) -> 'T.AbstractSet[str]':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    class _coconut_data_fields_ParentDetails(_coconut.NamedTuple("ParentDetails", [("pdName", 'str'), ("pdPieces", '_coconut.typing.Sequence[Piece[_coconut_typevar_A_7]]'), ("pdAttrs", 'T.AbstractSet[str]')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #97 (line in Coconut source)
        __slots__ = ()  #97 (line in Coconut source)
class ParentDetails(_coconut_data_fields_ParentDetails[_coconut_typevar_A_7], _coconut.typing.Generic[_coconut_typevar_A_7]):  #97 (line in Coconut source)
    """
    data ParentDetails a = ParentDetails {pdName :: String, pdPieces :: [Piece a], pdAttrs :: Set String}
    """  #100 (line in Coconut source)


    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('pdName', 'pdPieces', 'pdAttrs')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        pdName: str  #97 (line in Coconut source)
        pdPieces: _coconut.typing.Sequence[Piece[_coconut_typevar_A_7]]  #97 (line in Coconut source)
        pdAttrs: T.AbstractSet[str]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pdName, pdPieces, pdAttrs,) = _coconut.data_field_getters(3)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pdName', 'pdPieces', 'pdAttrs'))  #97 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #103 (line in Coconut source)
if TYPE_CHECKING:  #103 (line in Coconut source)
    class _coconut_data_fields_FlatResource(_coconut.typing.Tuple['_coconut.typing.Sequence[ParentDetails[_coconut_typevar_A_8]]', 'str', '_coconut.typing.Sequence[Piece[_coconut_typevar_A_8]]', 'Dispatch[_coconut_typevar_A_8]', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_8]):  #103 (line in Coconut source)
        __match_args__ = ('frParentDetails', 'frName', 'frPieces', 'frDispatch', 'frCheck')  #103 (line in Coconut source)
        def __new__(cls,  #103 (line in Coconut source)
            frParentDetails: '_coconut.typing.Sequence[ParentDetails[_coconut_typevar_A_8]]',  #104 (line in Coconut source)
            frName: 'str',  #105 (line in Coconut source)
            frPieces: '_coconut.typing.Sequence[Piece[_coconut_typevar_A_8]]',  #106 (line in Coconut source)
            frDispatch: 'Dispatch[_coconut_typevar_A_8]',  #107 (line in Coconut source)
            frCheck: 'bool'):  #108 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #103 (line in Coconut source)
        @_coconut.property  #103 (line in Coconut source)
        def frParentDetails(self) -> '_coconut.typing.Sequence[ParentDetails[_coconut_typevar_A_8]]':  #103 (line in Coconut source)
            raise _coconut.NotImplementedError()  #103 (line in Coconut source)
        @_coconut.property  #103 (line in Coconut source)
        def frName(self) -> 'str':  #103 (line in Coconut source)
            raise _coconut.NotImplementedError()  #103 (line in Coconut source)
        @_coconut.property  #103 (line in Coconut source)
        def frPieces(self) -> '_coconut.typing.Sequence[Piece[_coconut_typevar_A_8]]':  #103 (line in Coconut source)
            raise _coconut.NotImplementedError()  #103 (line in Coconut source)
        @_coconut.property  #103 (line in Coconut source)
        def frDispatch(self) -> 'Dispatch[_coconut_typevar_A_8]':  #103 (line in Coconut source)
            raise _coconut.NotImplementedError()  #103 (line in Coconut source)
        @_coconut.property  #103 (line in Coconut source)
        def frCheck(self) -> 'bool':  #103 (line in Coconut source)
            raise _coconut.NotImplementedError()  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    class _coconut_data_fields_FlatResource(_coconut.NamedTuple("FlatResource", [("frParentDetails", '_coconut.typing.Sequence[ParentDetails[_coconut_typevar_A_8]]'), ("frName", 'str'), ("frPieces", '_coconut.typing.Sequence[Piece[_coconut_typevar_A_8]]'), ("frDispatch", 'Dispatch[_coconut_typevar_A_8]'), ("frCheck", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_8]):  #103 (line in Coconut source)
        __slots__ = ()  #103 (line in Coconut source)
class FlatResource(_coconut_data_fields_FlatResource[_coconut_typevar_A_8], _coconut.typing.Generic[_coconut_typevar_A_8]):  #103 (line in Coconut source)
    """
    data FlatResource a = FlatResource
        { frParentDetails :: [ParentDetails a]
        , frName :: String
        , frPieces :: [Piece a]
        , frDispatch :: Dispatch a
        , frCheck :: Bool
        }
    """  #118 (line in Coconut source)


    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('frParentDetails', 'frName', 'frPieces', 'frDispatch', 'frCheck')  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        frParentDetails: _coconut.typing.Sequence[ParentDetails[_coconut_typevar_A_8]]  #103 (line in Coconut source)
        frName: str  #103 (line in Coconut source)
        frPieces: _coconut.typing.Sequence[Piece[_coconut_typevar_A_8]]  #103 (line in Coconut source)
        frDispatch: Dispatch[_coconut_typevar_A_8]  #103 (line in Coconut source)
        frCheck: bool  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (frParentDetails, frName, frPieces, frDispatch, frCheck,) = _coconut.data_field_getters(5)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('frParentDetails', 'frName', 'frPieces', 'frDispatch', 'frCheck'))  #103 (line in Coconut source)

if TYPE_CHECKING:  #121 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #121 (line in Coconut source)
    def _flatten(parents: _coconut.typing.Sequence[ParentDetails[_coconut_typevar_A_9]], check: bool, tree: ResourceTree[_coconut_typevar_A_9]) -> _coconut.typing.Sequence[FlatResource[_coconut_typevar_A_9]]:  #121 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #121 (line in Coconut source)
            if _coconut.isinstance(tree, ResourceLeaf) or _coconut.isinstance(tree, ResourceParent):  #121 (line in Coconut source)
                pass  #121 (line in Coconut source)
            else:  #121 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #121 (line in Coconut source)
        if _coconut.isinstance(tree, ResourceLeaf):  #127 (line in Coconut source)
            r = tree.resource  #128 (line in Coconut source)
            return [FlatResource(  #128 (line in Coconut source)
                    parents,  #129 (line in Coconut source)
                    r.resourceName,  #130 (line in Coconut source)
                    r.resourcePieces,  #131 (line in Coconut source)
                    r.resourceDispatch,  #132 (line in Coconut source)
                    check and r.resourceCheck),]  #133 (line in Coconut source)
        if _coconut.isinstance(tree, ResourceParent):  #136 (line in Coconut source)
            name = tree.parentName  #137 (line in Coconut source)
            checked = tree.parentCheck  #137 (line in Coconut source)
            attrs = tree.parentAttrs  #137 (line in Coconut source)
            pieces = tree.parentPieces  #137 (line in Coconut source)
            children = tree.parentChildren  #137 (line in Coconut source)
            return [found  #137 (line in Coconut source)
                for child in children  #138 (line in Coconut source)
                for found in _flatten(  #139 (line in Coconut source)
                    [*parents, ParentDetails(name, pieces, attrs)], check and checked, child)]  #140 (line in Coconut source)


        raise _coconut.NotImplementedError  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    @_coconut_match_params('3 parents, check, tree', {"check": 'bool'})  #121 (line in Coconut source)
    def _flatten(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        if not _coconut_match_check_2:  #127 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("parents" not in _coconut_match_kwargs) and ("check" not in _coconut_match_kwargs):  #127 (line in Coconut source)
                _coconut_match_set_name_parents = _coconut_match_args[0]  #127 (line in Coconut source)
                _coconut_match_set_name_check = _coconut_match_args[1]  #127 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ResourceLeaf):  #127 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is ResourceLeaf and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, ResourceLeaf, 'ResourceLeaf', 1)  #127 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_11[0]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_2 = True  #127 (line in Coconut source)
            if _coconut_match_check_2:  #127 (line in Coconut source)
                parents = _coconut_match_set_name_parents  #127 (line in Coconut source)
                check = _coconut_match_set_name_check  #127 (line in Coconut source)
                r = _coconut_match_set_name_r  #127 (line in Coconut source)

                return [FlatResource(  #128 (line in Coconut source)
                        parents,  #129 (line in Coconut source)
                        r.resourceName,  #130 (line in Coconut source)
                        r.resourcePieces,  #131 (line in Coconut source)
                        r.resourceDispatch,  #132 (line in Coconut source)
                        check and r.resourceCheck),]  #133 (line in Coconut source)

        if not _coconut_match_check_2:  #136 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("parents" not in _coconut_match_kwargs) and ("check" not in _coconut_match_kwargs):  #136 (line in Coconut source)
                _coconut_match_set_name_parents = _coconut_match_args[0]  #136 (line in Coconut source)
                _coconut_match_set_name_check = _coconut_match_args[1]  #136 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, ResourceParent):  #136 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is ResourceParent and _coconut.len(_coconut_match_temp_12) == 5 else _coconut_match_data_fields(_coconut_match_temp_12, ResourceParent, 'ResourceParent', 5)  #136 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #136 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_13[0]  #136 (line in Coconut source)
                        _coconut_match_set_name_checked = _coconut_match_temp_13[1]  #136 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_13[2]  #136 (line in Coconut source)
                        _coconut_match_set_name_pieces = _coconut_match_temp_13[3]  #136 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_13[4]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_2 = True  #136 (line in Coconut source)
            if _coconut_match_check_2:  #136 (line in Coconut source)
                parents = _coconut_match_set_name_parents  #136 (line in Coconut source)
                check = _coconut_match_set_name_check  #136 (line in Coconut source)
                name = _coconut_match_set_name_name  #136 (line in Coconut source)
                checked = _coconut_match_set_name_checked  #136 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #136 (line in Coconut source)
                pieces = _coconut_match_set_name_pieces  #136 (line in Coconut source)
                children = _coconut_match_set_name_children  #136 (line in Coconut source)

                return [found  #137 (line in Coconut source)
                    for child in children  #138 (line in Coconut source)
                    for found in _flatten(  #139 (line in Coconut source)
                        [*parents, ParentDetails(name, pieces, attrs)], check and checked, child)]  #140 (line in Coconut source)



        if _coconut_match_check_2 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flatten[A]', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #145 (line in Coconut source)

def flatten(trees: _coconut.typing.Sequence[ResourceTree[_coconut_typevar_A_10]]) -> _coconut.typing.Sequence[FlatResource[_coconut_typevar_A_10]]:  #145 (line in Coconut source)
    """
    flatten :: [ResourceTree a] -> [FlatResource a]
    """  #148 (line in Coconut source)
    return [found for tree in trees for found in _flatten([], True, tree)]  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten)  #145 (line in Coconut source)


__all__ = [  #152 (line in Coconut source)
    "Dispatch",  #153 (line in Coconut source)
    "Dynamic",  #154 (line in Coconut source)
    "FlatResource",  #155 (line in Coconut source)
    "flatten",  #156 (line in Coconut source)
    "Methods",  #157 (line in Coconut source)
    "ParentDetails",  #158 (line in Coconut source)
    "Piece",  #159 (line in Coconut source)
    "Resource",  #160 (line in Coconut source)
    "ResourceLeaf",  #161 (line in Coconut source)
    "resourceMulti",  #162 (line in Coconut source)
    "ResourceParent",  #163 (line in Coconut source)
    "ResourceTree",  #164 (line in Coconut source)
    "resourceTreeName",  #165 (line in Coconut source)
    "resourceTreePieces",  #166 (line in Coconut source)
    "Static",  #167 (line in Coconut source)
    "Subsite"]  #168 (line in Coconut source)
