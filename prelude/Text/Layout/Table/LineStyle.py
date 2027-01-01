#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2f05e929

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Text/Layout/Table/LineStyle.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Layout.Table.LineStyle (the table-layout package): the kinds of lines in a
table, and the characters for them and for where they meet.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.deriving import Read  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)


@deriving(Read)  #11 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('LineStyle'))  #12 (line in Coconut source)
class _coconut_union_LineStyle(_coconut.union_base):  #12 (line in Coconut source)
    """
    data LineStyle = NoLine | SingleLine | HeavyLine | ...
    """  #15 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    if TYPE_CHECKING:  #12 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoLine], _coconut.typing.Type[SingleLine], _coconut.typing.Type[HeavyLine], _coconut.typing.Type[DoubleLine], _coconut.typing.Type[DashLine], _coconut.typing.Type[HeavyDashLine], _coconut.typing.Type[Dash4Line], _coconut.typing.Type[HeavyDash4Line], _coconut.typing.Type[Dash2Line], _coconut.typing.Type[HeavyDash2Line]], ...]]'  #12 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LineStyle]]'  #12 (line in Coconut source)
    else:  #12 (line in Coconut source)
        _coconut_union_variants = ('NoLine', 'SingleLine', 'HeavyLine', 'DoubleLine', 'DashLine', 'HeavyDashLine', 'Dash4Line', 'HeavyDash4Line', 'Dash2Line', 'HeavyDash2Line')  #12 (line in Coconut source)

    @staticmethod  #28 (line in Coconut source)
    def __def__() -> LineStyle:  #29 (line in Coconut source)
        return SingleLine()  #29 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #12 (line in Coconut source)
class NoLine(_coconut_union_LineStyle, _coconut.collections.namedtuple("NoLine", ()), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ()  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

class SingleLine(_coconut_union_LineStyle, _coconut.collections.namedtuple("SingleLine", ()), _coconut.union_variant):  # ─ and │  #17 (line in Coconut source)
    __slots__ = ()  # ─ and │  #17 (line in Coconut source)
    _coconut_is_data = True  # ─ and │  #17 (line in Coconut source)
    __match_args__ = ()  # ─ and │  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # ─ and │  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # ─ and │  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # ─ and │  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # ─ and │  #17 (line in Coconut source)
    def __eq__(self, other):  # ─ and │  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # ─ and │  #17 (line in Coconut source)
    def __hash__(self):  # ─ and │  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # ─ and │  #17 (line in Coconut source)
    if not TYPE_CHECKING:  # ─ and │  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # ─ and │  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # ─ and │  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # ─ and │  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # ─ and │  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # ─ and │  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # ─ and │  #17 (line in Coconut source)

class HeavyLine(_coconut_union_LineStyle, _coconut.collections.namedtuple("HeavyLine", ()), _coconut.union_variant):  # ━ and ┃  #18 (line in Coconut source)
    __slots__ = ()  # ━ and ┃  #18 (line in Coconut source)
    _coconut_is_data = True  # ━ and ┃  #18 (line in Coconut source)
    __match_args__ = ()  # ━ and ┃  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # ━ and ┃  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # ━ and ┃  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # ━ and ┃  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # ━ and ┃  #18 (line in Coconut source)
    def __eq__(self, other):  # ━ and ┃  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # ━ and ┃  #18 (line in Coconut source)
    def __hash__(self):  # ━ and ┃  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # ━ and ┃  #18 (line in Coconut source)
    if not TYPE_CHECKING:  # ━ and ┃  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # ━ and ┃  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # ━ and ┃  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # ━ and ┃  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # ━ and ┃  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # ━ and ┃  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # ━ and ┃  #18 (line in Coconut source)

class DoubleLine(_coconut_union_LineStyle, _coconut.collections.namedtuple("DoubleLine", ()), _coconut.union_variant):  # ═ and ║  #19 (line in Coconut source)
    __slots__ = ()  # ═ and ║  #19 (line in Coconut source)
    _coconut_is_data = True  # ═ and ║  #19 (line in Coconut source)
    __match_args__ = ()  # ═ and ║  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # ═ and ║  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # ═ and ║  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # ═ and ║  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # ═ and ║  #19 (line in Coconut source)
    def __eq__(self, other):  # ═ and ║  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # ═ and ║  #19 (line in Coconut source)
    def __hash__(self):  # ═ and ║  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # ═ and ║  #19 (line in Coconut source)
    if not TYPE_CHECKING:  # ═ and ║  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # ═ and ║  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # ═ and ║  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # ═ and ║  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # ═ and ║  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # ═ and ║  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # ═ and ║  #19 (line in Coconut source)

class DashLine(_coconut_union_LineStyle, _coconut.collections.namedtuple("DashLine", ()), _coconut.union_variant):  # ┄ and ┆  #20 (line in Coconut source)
    __slots__ = ()  # ┄ and ┆  #20 (line in Coconut source)
    _coconut_is_data = True  # ┄ and ┆  #20 (line in Coconut source)
    __match_args__ = ()  # ┄ and ┆  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # ┄ and ┆  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # ┄ and ┆  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # ┄ and ┆  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # ┄ and ┆  #20 (line in Coconut source)
    def __eq__(self, other):  # ┄ and ┆  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # ┄ and ┆  #20 (line in Coconut source)
    def __hash__(self):  # ┄ and ┆  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # ┄ and ┆  #20 (line in Coconut source)
    if not TYPE_CHECKING:  # ┄ and ┆  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # ┄ and ┆  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # ┄ and ┆  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # ┄ and ┆  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # ┄ and ┆  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # ┄ and ┆  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # ┄ and ┆  #20 (line in Coconut source)

class HeavyDashLine(_coconut_union_LineStyle, _coconut.collections.namedtuple("HeavyDashLine", ()), _coconut.union_variant):  # ┅ and ┇  #21 (line in Coconut source)
    __slots__ = ()  # ┅ and ┇  #21 (line in Coconut source)
    _coconut_is_data = True  # ┅ and ┇  #21 (line in Coconut source)
    __match_args__ = ()  # ┅ and ┇  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # ┅ and ┇  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # ┅ and ┇  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # ┅ and ┇  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # ┅ and ┇  #21 (line in Coconut source)
    def __eq__(self, other):  # ┅ and ┇  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # ┅ and ┇  #21 (line in Coconut source)
    def __hash__(self):  # ┅ and ┇  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # ┅ and ┇  #21 (line in Coconut source)
    if not TYPE_CHECKING:  # ┅ and ┇  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # ┅ and ┇  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # ┅ and ┇  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # ┅ and ┇  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # ┅ and ┇  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # ┅ and ┇  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # ┅ and ┇  #21 (line in Coconut source)

class Dash4Line(_coconut_union_LineStyle, _coconut.collections.namedtuple("Dash4Line", ()), _coconut.union_variant):  # ┈ and ┊  #22 (line in Coconut source)
    __slots__ = ()  # ┈ and ┊  #22 (line in Coconut source)
    _coconut_is_data = True  # ┈ and ┊  #22 (line in Coconut source)
    __match_args__ = ()  # ┈ and ┊  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # ┈ and ┊  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # ┈ and ┊  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # ┈ and ┊  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # ┈ and ┊  #22 (line in Coconut source)
    def __eq__(self, other):  # ┈ and ┊  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # ┈ and ┊  #22 (line in Coconut source)
    def __hash__(self):  # ┈ and ┊  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # ┈ and ┊  #22 (line in Coconut source)
    if not TYPE_CHECKING:  # ┈ and ┊  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # ┈ and ┊  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # ┈ and ┊  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # ┈ and ┊  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # ┈ and ┊  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # ┈ and ┊  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # ┈ and ┊  #22 (line in Coconut source)

class HeavyDash4Line(_coconut_union_LineStyle, _coconut.collections.namedtuple("HeavyDash4Line", ()), _coconut.union_variant):  # ┉ and ┋  #23 (line in Coconut source)
    __slots__ = ()  # ┉ and ┋  #23 (line in Coconut source)
    _coconut_is_data = True  # ┉ and ┋  #23 (line in Coconut source)
    __match_args__ = ()  # ┉ and ┋  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # ┉ and ┋  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # ┉ and ┋  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # ┉ and ┋  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # ┉ and ┋  #23 (line in Coconut source)
    def __eq__(self, other):  # ┉ and ┋  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # ┉ and ┋  #23 (line in Coconut source)
    def __hash__(self):  # ┉ and ┋  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # ┉ and ┋  #23 (line in Coconut source)
    if not TYPE_CHECKING:  # ┉ and ┋  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # ┉ and ┋  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # ┉ and ┋  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # ┉ and ┋  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # ┉ and ┋  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # ┉ and ┋  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # ┉ and ┋  #23 (line in Coconut source)

class Dash2Line(_coconut_union_LineStyle, _coconut.collections.namedtuple("Dash2Line", ()), _coconut.union_variant):  # ╌ and ╎  #24 (line in Coconut source)
    __slots__ = ()  # ╌ and ╎  #24 (line in Coconut source)
    _coconut_is_data = True  # ╌ and ╎  #24 (line in Coconut source)
    __match_args__ = ()  # ╌ and ╎  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # ╌ and ╎  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # ╌ and ╎  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # ╌ and ╎  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # ╌ and ╎  #24 (line in Coconut source)
    def __eq__(self, other):  # ╌ and ╎  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # ╌ and ╎  #24 (line in Coconut source)
    def __hash__(self):  # ╌ and ╎  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # ╌ and ╎  #24 (line in Coconut source)
    if not TYPE_CHECKING:  # ╌ and ╎  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # ╌ and ╎  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # ╌ and ╎  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # ╌ and ╎  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # ╌ and ╎  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # ╌ and ╎  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # ╌ and ╎  #24 (line in Coconut source)

class HeavyDash2Line(_coconut_union_LineStyle, _coconut.collections.namedtuple("HeavyDash2Line", ()), _coconut.union_variant):  # ╍ and ╏  #25 (line in Coconut source)
    __slots__ = ()  # ╍ and ╏  #25 (line in Coconut source)
    _coconut_is_data = True  # ╍ and ╏  #25 (line in Coconut source)
    __match_args__ = ()  # ╍ and ╏  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # ╍ and ╏  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # ╍ and ╏  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # ╍ and ╏  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # ╍ and ╏  #25 (line in Coconut source)
    def __eq__(self, other):  # ╍ and ╏  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # ╍ and ╏  #25 (line in Coconut source)
    def __hash__(self):  # ╍ and ╏  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # ╍ and ╏  #25 (line in Coconut source)
    if not TYPE_CHECKING:  # ╍ and ╏  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # ╍ and ╏  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # ╍ and ╏  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # ╍ and ╏  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # ╍ and ╏  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # ╍ and ╏  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # ╍ and ╏  #25 (line in Coconut source)


if TYPE_CHECKING:  #12 (line in Coconut source)
    LineStyle: _coconut.typing.TypeAlias = NoLine | SingleLine | HeavyLine | DoubleLine | DashLine | HeavyDashLine | Dash4Line | HeavyDash4Line | Dash2Line | HeavyDash2Line  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _coconut_union_LineStyle.__union_variants__ = (NoLine, SingleLine, HeavyLine, DoubleLine, DashLine, HeavyDashLine, Dash4Line, HeavyDash4Line, Dash2Line, HeavyDash2Line)  #12 (line in Coconut source)
    _coconut_union_LineStyle.__union__ = _coconut_union_LineStyle  #12 (line in Coconut source)
    LineStyle = _coconut_union_LineStyle  #12 (line in Coconut source)

class _Line(_coconut.NamedTuple("_Line", [("across", 'str'), ("down", 'str'), ("join", 'int'), ("bold", 'T.Any'), ("light", 'T.Any'), ("dashed", 'T.Any'), ("solid", 'T.Any')])):  #32 (line in Coconut source)
    """
    What a kind of line looks like, which row and column of _JOINS it has, and
    what it is in bold, light, dashed, and solid.
    """  #44 (line in Coconut source)


    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('across', 'down', 'join', 'bold', 'light', 'dashed', 'solid')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        across: str  #32 (line in Coconut source)
        down: str  #32 (line in Coconut source)
        join: int  #32 (line in Coconut source)
        bold: T.Any  #32 (line in Coconut source)
        light: T.Any  #32 (line in Coconut source)
        dashed: T.Any  #32 (line in Coconut source)
        solid: T.Any  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (across, down, join, bold, light, dashed, solid,) = _coconut.data_field_getters(7)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('across', 'down', 'join', 'bold', 'light', 'dashed', 'solid'))  #32 (line in Coconut source)

_LINES: T.Mapping[T.Any, _Line] = {  #47 (line in Coconut source)
    NoLine: _Line("", "", 0, NoLine, NoLine, NoLine, NoLine),  #48 (line in Coconut source)
    SingleLine: _Line("─", "│", 1, HeavyLine, SingleLine, DashLine, SingleLine),  #49 (line in Coconut source)
    HeavyLine: _Line("━", "┃", 2, HeavyLine, SingleLine, HeavyDashLine, HeavyLine),  #50 (line in Coconut source)
    DoubleLine: _Line("═", "║", 3, DoubleLine, DoubleLine, DoubleLine, DoubleLine),  #51 (line in Coconut source)
    DashLine: _Line("┄", "┆", 1, HeavyDashLine, DashLine, DashLine, SingleLine),  #52 (line in Coconut source)
    HeavyDashLine: _Line("┅", "┇", 2, HeavyDashLine, DashLine, HeavyDashLine, HeavyLine),  #53 (line in Coconut source)
    Dash4Line: _Line("┈", "┊", 1, HeavyDash4Line, Dash4Line, Dash4Line, SingleLine),  #54 (line in Coconut source)
    HeavyDash4Line: _Line(  #55 (line in Coconut source)
        "┉", "┋", 2, HeavyDash4Line, Dash4Line, HeavyDash4Line, HeavyLine),  #56 (line in Coconut source)
    Dash2Line: _Line("╌", "╎", 1, HeavyDash2Line, Dash2Line, Dash2Line, SingleLine),  #58 (line in Coconut source)
    HeavyDash2Line: _Line(  #59 (line in Coconut source)
        "╍", "╏", 2, HeavyDash2Line, Dash2Line, HeavyDash2Line, HeavyLine)}  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)


def _line(style: LineStyle) -> _Line:  #65 (line in Coconut source)
    return _LINES[type(style)]  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #65 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def makeLineBold(style: LineStyle) -> LineStyle:  #68 (line in Coconut source)
    """
    makeLineBold :: LineStyle -> LineStyle
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(_line(style).bold)()  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeLineBold)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def makeLineLight(style: LineStyle) -> LineStyle:  #75 (line in Coconut source)
    """
    makeLineLight :: LineStyle -> LineStyle
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(_line(style).light)()  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeLineLight)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def makeLineDashed(style: LineStyle) -> LineStyle:  #82 (line in Coconut source)
    """
    makeLineDashed :: LineStyle -> LineStyle
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(_line(style).dashed)()  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeLineDashed)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def makeLineSolid(style: LineStyle) -> LineStyle:  #89 (line in Coconut source)
    """
    makeLineSolid :: LineStyle -> LineStyle
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(_line(style).solid)()  #93 (line in Coconut source)


# In ASCII:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeLineSolid)  #89 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    def asciiHorizontal(style: LineStyle) -> str:  #99 (line in Coconut source)
        """
    asciiHorizontal :: LineStyle -> String
    """  #99 (line in Coconut source)

        if _coconut.isinstance(style, NoLine):  #104 (line in Coconut source)
            return ""  #104 (line in Coconut source)
        if _coconut.isinstance(style, DoubleLine):  #105 (line in Coconut source)
            return "="  #105 (line in Coconut source)
        return "-"  #106 (line in Coconut source)


else:  #99 (line in Coconut source)
    @_coconut_match_params('1 style', {"style": 'LineStyle', "return": 'str'})  #99 (line in Coconut source)
    def asciiHorizontal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """
    asciiHorizontal :: LineStyle -> String
    """  #99 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        if not _coconut_match_check_0:  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, NoLine):  #104 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, NoLine, 'NoLine', 0)  #104 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)

                return ""  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, DoubleLine):  #105 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, DoubleLine, 'DoubleLine', 0)  #105 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)

                return "="  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)

                return "-"  #106 (line in Coconut source)



        if _coconut_match_check_0 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asciiHorizontal', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)




if TYPE_CHECKING:  #109 (line in Coconut source)
    def asciiVertical(style: LineStyle) -> str:  #109 (line in Coconut source)
        """
    asciiVertical :: LineStyle -> String
    """  #109 (line in Coconut source)

        if _coconut.isinstance(style, NoLine):  #114 (line in Coconut source)
            return ""  #114 (line in Coconut source)
        if _coconut.isinstance(style, DoubleLine):  #115 (line in Coconut source)
            return "||"  #115 (line in Coconut source)
        return "|"  #116 (line in Coconut source)


else:  #109 (line in Coconut source)
    @_coconut_match_params('1 style', {"style": 'LineStyle', "return": 'str'})  #109 (line in Coconut source)
    def asciiVertical(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    asciiVertical :: LineStyle -> String
    """  #109 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        if not _coconut_match_check_1:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, NoLine):  #114 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, NoLine, 'NoLine', 0)  #114 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)

                return ""  #114 (line in Coconut source)

        if not _coconut_match_check_1:  #115 (line in Coconut source)
            if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, DoubleLine):  #115 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, DoubleLine, 'DoubleLine', 0)  #115 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_1 = True  #115 (line in Coconut source)
            if _coconut_match_check_1:  #115 (line in Coconut source)

                return "||"  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)

                return "|"  #116 (line in Coconut source)



        if _coconut_match_check_1 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asciiVertical', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




@_coconut_tco  #119 (line in Coconut source)
def _joined(  #119 (line in Coconut source)
    across: _coconut.typing.Callable[[LineStyle], str],  #120 (line in Coconut source)
    down: _coconut.typing.Callable[[LineStyle], str],  #121 (line in Coconut source)
    join: _coconut.typing.Callable[[LineStyle, LineStyle, LineStyle, LineStyle], str],  #122 (line in Coconut source)
    west: LineStyle,  #123 (line in Coconut source)
    east: LineStyle,  #124 (line in Coconut source)
    north: LineStyle,  #125 (line in Coconut source)
    south: LineStyle  #126 (line in Coconut source)
    ) -> str:  #127 (line in Coconut source)
    """What's where four lines meet, which join is only for if none goes straight through."""  #128 (line in Coconut source)
    if west == east and north == south and NoLine() in (west, north):  #131 (line in Coconut source)
        return across(west) or down(north) or " "  #130 (line in Coconut source)
    return _coconut_tail_call_of(join)(west, east, north, south)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #119 (line in Coconut source)


def _corner(  #136 (line in Coconut source)
    west: LineStyle,  #137 (line in Coconut source)
    east: LineStyle,  #138 (line in Coconut source)
    north: LineStyle,  #139 (line in Coconut source)
    south: LineStyle  #140 (line in Coconut source)
    ) -> str:  #141 (line in Coconut source)
    return "++" if DoubleLine() in (north, south) else "+"  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_corner)  #136 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    def _rounded_corner(west: LineStyle, east: LineStyle, north: LineStyle, south: LineStyle) -> str:  #145 (line in Coconut source)

        if _coconut.isinstance(north, NoLine):  #147 (line in Coconut source)
            return "." * max(1, len(asciiVertical(south)))  #147 (line in Coconut source)
        if _coconut.isinstance(south, NoLine):  #148 (line in Coconut source)
            return "'" * len(asciiVertical(north))  #148 (line in Coconut source)
        _coconut_where_beside_0 = (  #152 (line in Coconut source)
            NoLine() in (west, east)  #153 (line in Coconut source)
            and north == south  #154 (line in Coconut source)
            and north in (SingleLine(), DoubleLine())  #155 (line in Coconut source)
            or DoubleLine() in (west, east if west == NoLine() else west))  #156 (line in Coconut source)


        return (":" if _coconut_where_beside_0 else "+") * len(  #149 (line in Coconut source)
            asciiVertical(north))  #150 (line in Coconut source)

else:  #145 (line in Coconut source)
    @_coconut_match_params('0 west, east, north, south', {"west": 'LineStyle', "east": 'LineStyle', "north": 'LineStyle', "south": 'LineStyle', "return": 'str'})  #145 (line in Coconut source)
    def _rounded_corner(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #145 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #145 (line in Coconut source)
        if not _coconut_match_check_2:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("south" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #147 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("south")  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, NoLine):  #147 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_8, NoLine, 'NoLine', 0)  #147 (line in Coconut source)
                    _coconut_match_set_name_south = _coconut_match_temp_9  #147 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_2 = True  #147 (line in Coconut source)
            if _coconut_match_check_2:  #147 (line in Coconut source)
                south = _coconut_match_set_name_south  #147 (line in Coconut source)

                return "." * max(1, len(asciiVertical(south)))  #147 (line in Coconut source)

        if not _coconut_match_check_2:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("north" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_north = _coconut_match_args[2]  #148 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, NoLine):  #148 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_11, NoLine, 'NoLine', 0)  #148 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_2 = True  #148 (line in Coconut source)
            if _coconut_match_check_2:  #148 (line in Coconut source)
                north = _coconut_match_set_name_north  #148 (line in Coconut source)

                return "'" * len(asciiVertical(north))  #148 (line in Coconut source)

        if not _coconut_match_check_2:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("west" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("east" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("north" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("south" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("west")  #149 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("east")  #149 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("north")  #149 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("south")  #149 (line in Coconut source)
                _coconut_match_set_name_west = _coconut_match_temp_13  #149 (line in Coconut source)
                _coconut_match_set_name_east = _coconut_match_temp_14  #149 (line in Coconut source)
                _coconut_match_set_name_north = _coconut_match_temp_15  #149 (line in Coconut source)
                _coconut_match_set_name_south = _coconut_match_temp_16  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_2 = True  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                west = _coconut_match_set_name_west  #149 (line in Coconut source)
                east = _coconut_match_set_name_east  #149 (line in Coconut source)
                north = _coconut_match_set_name_north  #149 (line in Coconut source)
                south = _coconut_match_set_name_south  #149 (line in Coconut source)

                _coconut_where_beside_0 = (NoLine() in (west, east)  #153 (line in Coconut source)
                    and north == south  #154 (line in Coconut source)
                    and north in (SingleLine(), DoubleLine())  #155 (line in Coconut source)
                    or DoubleLine() in (west, east if west == NoLine() else west))  #156 (line in Coconut source)


                return (":" if _coconut_where_beside_0 else "+") * len(  #149 (line in Coconut source)
                    asciiVertical(north))  #150 (line in Coconut source)


        if _coconut_match_check_2 is False:  #145 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rounded_corner', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)




@_coconut_tco  #160 (line in Coconut source)
def asciiJoinString4(  #160 (line in Coconut source)
    west: LineStyle,  #161 (line in Coconut source)
    east: LineStyle,  #162 (line in Coconut source)
    north: LineStyle,  #163 (line in Coconut source)
    south: LineStyle  #164 (line in Coconut source)
    ) -> str:  #165 (line in Coconut source)
    """
    asciiJoinString4 :: LineStyle -> LineStyle -> LineStyle -> LineStyle -> String
    -- where lines from the west, east, north, and south meet
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(asciiHorizontal, asciiVertical, _corner, west, east, north, south)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiJoinString4)  #160 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def asciiJoinString(across: LineStyle, down: LineStyle) -> str:  #173 (line in Coconut source)
    """
    asciiJoinString :: LineStyle -> LineStyle -> String
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(asciiJoinString4)(across, across, down, down)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiJoinString)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def roundedAsciiJoinString4(  #180 (line in Coconut source)
    west: LineStyle,  #181 (line in Coconut source)
    east: LineStyle,  #182 (line in Coconut source)
    north: LineStyle,  #183 (line in Coconut source)
    south: LineStyle  #184 (line in Coconut source)
    ) -> str:  #185 (line in Coconut source)
    """
    roundedAsciiJoinString4 :: LineStyle -> LineStyle -> LineStyle -> LineStyle -> String
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(asciiHorizontal, asciiVertical, _rounded_corner, west, east, north, south)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundedAsciiJoinString4)  #180 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def roundedAsciiJoinString(across: LineStyle, down: LineStyle) -> str:  #192 (line in Coconut source)
    """
    roundedAsciiJoinString :: LineStyle -> LineStyle -> String
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(roundedAsciiJoinString4)(across, across, down, down)  #196 (line in Coconut source)


# In Unicode:

# What's where lines from the west, east, north, and south meet, each of which is
# none, light, heavy, or double; the last changes first. Where there's no
# character with double lines, it's the one with heavy lines.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundedAsciiJoinString)  #192 (line in Coconut source)


_JOINS: str = (  #204 (line in Coconut source)
    " ╷╻╻╵│╽╽╹╿┃┃╹╿┃║╶┌┎╓└├┟┟┖┞┠┠╙┞┠╟╺┍┏┏┕┝┢┢┗┡┣┣┗┡┣┣╺╒┏╔╘╞┢┢┗┡┣┣╚┡┣╠"  #205 (line in Coconut source)
    + "╴┐┒╖┘┤┧┧┚┦┨┨╜┦┨╢─┬┰╥┴┼╁╁┸╀╂╂╨╀╂╫╼┮┲┲┶┾╆╆┺╄╊╊┺╄╊╊╼┮┲┲┶┾╆╆┺╄╊╊┺╄╊╊"  #206 (line in Coconut source)
    + "╸┑┓┓┙┥┪┪┛┩┫┫┛┩┫┫╾┭┱┱┵┽╅╅┹╃╉╉┹╃╉╉━┯┳┳┷┿╈╈┻╇╋╋┻╇╋╋━┯┳┳┷┿╈╈┻╇╋╋┻╇╋╋"  #207 (line in Coconut source)
    + "╸╕┓╗╛╡┪┪┛┩┫┫╝┩┫╣╾┭┱┱┵┽╅╅┹╃╉╉┹╃╉╉━┯┳┳┷┿╈╈┻╇╋╋┻╇╋╋═╤┳╦╧╪╈╈┻╇╋╋╩╇╋╬")  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)


def unicodeHorizontal(style: LineStyle) -> str:  #212 (line in Coconut source)
    """
    unicodeHorizontal :: LineStyle -> String
    """  #215 (line in Coconut source)
    return _line(style).across  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unicodeHorizontal)  #212 (line in Coconut source)


def unicodeVertical(style: LineStyle) -> str:  #219 (line in Coconut source)
    """
    unicodeVertical :: LineStyle -> String
    """  #222 (line in Coconut source)
    return _line(style).down  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unicodeVertical)  #219 (line in Coconut source)


def _unicode_join(*lines: LineStyle) -> str:  #226 (line in Coconut source)
    return _JOINS[reduce((lambda n, line: 4 * n + _line(line).join), lines, 0)]  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unicode_join)  #226 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def unicodeJoinString4(  #230 (line in Coconut source)
    west: LineStyle,  #231 (line in Coconut source)
    east: LineStyle,  #232 (line in Coconut source)
    north: LineStyle,  #233 (line in Coconut source)
    south: LineStyle  #234 (line in Coconut source)
    ) -> str:  #235 (line in Coconut source)
    """
    unicodeJoinString4 :: LineStyle -> LineStyle -> LineStyle -> LineStyle -> String
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(unicodeHorizontal, unicodeVertical, _unicode_join, west, east, north, south)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unicodeJoinString4)  #230 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def unicodeJoinString(across: LineStyle, down: LineStyle) -> str:  #242 (line in Coconut source)
    """
    unicodeJoinString :: LineStyle -> LineStyle -> String
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(unicodeJoinString4)(across, across, down, down)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unicodeJoinString)  #242 (line in Coconut source)


__all__ = [  #249 (line in Coconut source)
    "LineStyle",  #250 (line in Coconut source)
    "NoLine",  #251 (line in Coconut source)
    "SingleLine",  #252 (line in Coconut source)
    "HeavyLine",  #253 (line in Coconut source)
    "DoubleLine",  #254 (line in Coconut source)
    "DashLine",  #255 (line in Coconut source)
    "HeavyDashLine",  #256 (line in Coconut source)
    "Dash4Line",  #257 (line in Coconut source)
    "HeavyDash4Line",  #258 (line in Coconut source)
    "Dash2Line",  #259 (line in Coconut source)
    "HeavyDash2Line",  #260 (line in Coconut source)
    "makeLineBold",  #261 (line in Coconut source)
    "makeLineLight",  #262 (line in Coconut source)
    "makeLineDashed",  #263 (line in Coconut source)
    "makeLineSolid",  #264 (line in Coconut source)
    "asciiHorizontal",  #265 (line in Coconut source)
    "asciiVertical",  #266 (line in Coconut source)
    "asciiJoinString",  #267 (line in Coconut source)
    "asciiJoinString4",  #268 (line in Coconut source)
    "roundedAsciiJoinString",  #269 (line in Coconut source)
    "roundedAsciiJoinString4",  #270 (line in Coconut source)
    "unicodeHorizontal",  #271 (line in Coconut source)
    "unicodeVertical",  #272 (line in Coconut source)
    "unicodeJoinString",  #273 (line in Coconut source)
    "unicodeJoinString4"]  #274 (line in Coconut source)
