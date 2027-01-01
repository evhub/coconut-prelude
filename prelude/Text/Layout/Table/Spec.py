#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf9ab8be9

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Text/Layout/Table/Spec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Layout.Table.Spec (the table-layout package): what columns, headers, and
tables are to look like.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import LineStyle  #10 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import SingleLine  #10 (line in Coconut source)
from prelude.Text.Layout.Table.Style import TableStyle  #11 (line in Coconut source)

#: type Row a = [a]
#: type Col a = [a]
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    Row = _coconut.TypeAliasType("Row", '_coconut.typing.Sequence[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    Row = _coconut_type_alias('Row', '_coconut.typing.Sequence[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #15 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #16 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    Col = _coconut.TypeAliasType("Col", '_coconut.typing.Sequence[_coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    Col = _coconut_type_alias('Col', '_coconut.typing.Sequence[_coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #16 (line in Coconut source)



# Columns:


@deriving(Read)  #22 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Position'))  #23 (line in Coconut source)
class _coconut_union_Position(_coconut.union_base):  #23 (line in Coconut source)
    """
    data Position orientation
    -- where something is in more space than it needs: left, right, or center,
    --  or top, bottom, or center
    """  #28 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Start], _coconut.typing.Type[Center], _coconut.typing.Type[End]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Position]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('Start', 'Center', 'End')  #23 (line in Coconut source)

    @staticmethod  #34 (line in Coconut source)
    def __def__() -> Position:  #35 (line in Coconut source)
        return Start()  #35 (line in Coconut source)


    #: left, right, center :: Position H
    #: top, bottom, center :: Position V

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #23 (line in Coconut source)
class Start(_coconut_union_Position, _coconut.collections.namedtuple("Start", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

class Center(_coconut_union_Position, _coconut.collections.namedtuple("Center", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class End(_coconut_union_Position, _coconut.collections.namedtuple("End", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    Position: _coconut.typing.TypeAlias = Start | Center | End  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_Position.__union_variants__ = (Start, Center, End)  #23 (line in Coconut source)
    _coconut_union_Position.__union__ = _coconut_union_Position  #23 (line in Coconut source)
    Position = _coconut_union_Position  #23 (line in Coconut source)

left: Position = Start()  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
right: Position = End()  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)
center: Position = Center()  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
top: Position = Start()  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
bottom: Position = End()  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
beginning: Position = Start()  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)


class _coconut_union_LenSpec(_coconut.union_base):  #48 (line in Coconut source)
    """
    data LenSpec
    -- how wide a column is
    """  #52 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Expand], _coconut.typing.Type[_Fixed], _coconut.typing.Type[_ExpandUntil], _coconut.typing.Type[_FixedUntil], _coconut.typing.Type[_ExpandBetween]], ...]]'  #48 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LenSpec]]'  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        _coconut_union_variants = ('_Expand', '_Fixed', '_ExpandUntil', '_FixedUntil', '_ExpandBetween')  #48 (line in Coconut source)

    @staticmethod  #60 (line in Coconut source)
    def __def__() -> LenSpec:  #61 (line in Coconut source)
        return _Expand()  #61 (line in Coconut source)


    #: expand :: LenSpec
    #: -- as wide as what's in it

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #48 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_LenSpec = _coconut.class_named(_coconut_py_str('LenSpec'))(_coconut_union_LenSpec)  #48 (line in Coconut source)
class _Expand(_coconut_union_LenSpec, _coconut.collections.namedtuple("_Expand", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class _Fixed(_coconut_union_LenSpec, _coconut.NamedTuple("_Fixed", [("n", 'int')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('n',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        n: int  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #54 (line in Coconut source)
class _ExpandUntil(_coconut_union_LenSpec, _coconut.NamedTuple("_ExpandUntil", [("n", 'int')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('n',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        n: int  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #55 (line in Coconut source)
class _FixedUntil(_coconut_union_LenSpec, _coconut.NamedTuple("_FixedUntil", [("n", 'int')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('n',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        n: int  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #56 (line in Coconut source)
class _ExpandBetween(_coconut_union_LenSpec, _coconut.NamedTuple("_ExpandBetween", [("low", 'int'), ("high", 'int')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('low', 'high')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        low: int  #57 (line in Coconut source)
        high: int  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  #57 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    LenSpec: _coconut.typing.TypeAlias = _Expand | _Fixed | _ExpandUntil | _FixedUntil | _ExpandBetween  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _coconut_union_LenSpec.__union_variants__ = (_Expand, _Fixed, _ExpandUntil, _FixedUntil, _ExpandBetween)  #48 (line in Coconut source)
    _coconut_union_LenSpec.__union__ = _coconut_union_LenSpec  #48 (line in Coconut source)
    LenSpec = _coconut_union_LenSpec  #48 (line in Coconut source)

expand: LenSpec = _Expand()  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


def fixed(n: int) -> LenSpec:  #69 (line in Coconut source)
    """
    fixed :: Int -> LenSpec
    """  #72 (line in Coconut source)
    return _Fixed(n)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixed)  #69 (line in Coconut source)


def expandUntil(n: int) -> LenSpec:  #76 (line in Coconut source)
    """
    expandUntil :: Int -> LenSpec
    -- as wide as what's in it, up to n
    """  #80 (line in Coconut source)
    return _ExpandUntil(n)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandUntil)  #76 (line in Coconut source)


def fixedUntil(n: int) -> LenSpec:  #84 (line in Coconut source)
    """
    fixedUntil :: Int -> LenSpec
    -- as wide as what's in it, but at least n
    """  #88 (line in Coconut source)
    return _FixedUntil(n)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixedUntil)  #84 (line in Coconut source)


def expandBetween(low: int, high: int) -> LenSpec:  #92 (line in Coconut source)
    """
    expandBetween :: Int -> Int -> LenSpec
    """  #95 (line in Coconut source)
    return _ExpandBetween(low, high)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandBetween)  #92 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    def widthWhenFixed(spec: LenSpec, width: int) -> _coconut.typing.Optional[int]:  #99 (line in Coconut source)
        """How wide a column has to be made, given the width of what's in it, or None if it's that wide."""  #99 (line in Coconut source)

        if _coconut.isinstance(spec, _Fixed):  #102 (line in Coconut source)
            _coconut_case_n_0 = spec.n  #102 (line in Coconut source)
            return _coconut_case_n_0  #102 (line in Coconut source)
        if _coconut.isinstance(spec, _ExpandUntil):  #103 (line in Coconut source)
            _coconut_case_n_1 = spec.n  #103 (line in Coconut source)
            if width > _coconut_case_n_1:  #103 (line in Coconut source)
                return _coconut_case_n_1  #103 (line in Coconut source)
        if _coconut.isinstance(spec, _FixedUntil):  #104 (line in Coconut source)
            _coconut_case_n_2 = spec.n  #104 (line in Coconut source)
            if width <= _coconut_case_n_2:  #104 (line in Coconut source)
                return _coconut_case_n_2  #104 (line in Coconut source)
        if _coconut.isinstance(spec, _ExpandBetween):  #105 (line in Coconut source)
            low = spec.low  #105 (line in Coconut source)
            if width < low:  #105 (line in Coconut source)
                return low  #105 (line in Coconut source)
        if _coconut.isinstance(spec, _ExpandBetween):  #106 (line in Coconut source)
            high = spec.high  #106 (line in Coconut source)
            if width > high:  #106 (line in Coconut source)
                return high  #106 (line in Coconut source)
        return None  #107 (line in Coconut source)


else:  #99 (line in Coconut source)
    @_coconut_match_params('1 spec, width', {"spec": 'LenSpec', "width": 'int', "return": '_coconut.typing.Optional[int]'})  #99 (line in Coconut source)
    def widthWhenFixed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """How wide a column has to be made, given the width of what's in it, or None if it's that wide."""  #99 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #99 (line in Coconut source)
        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if _coconut_match_args_len == 2:  #102 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Fixed):  #102 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Fixed and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, _Fixed, '_Fixed', 1)  #102 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                n = _coconut_match_set_name_n  #102 (line in Coconut source)

                return n  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #103 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _ExpandUntil):  #103 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _ExpandUntil and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, _ExpandUntil, '_ExpandUntil', 1)  #103 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_3  #103 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_4[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                n = _coconut_match_set_name_n  #103 (line in Coconut source)
                width = _coconut_match_set_name_width  #103 (line in Coconut source)
                if width > n:  #103 (line in Coconut source)

                    return n  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut_match_check_0 = False  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #104 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, _FixedUntil):  #104 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _FixedUntil and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, _FixedUntil, '_FixedUntil', 1)  #104 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_6  #104 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_7[0]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                n = _coconut_match_set_name_n  #104 (line in Coconut source)
                width = _coconut_match_set_name_width  #104 (line in Coconut source)
                if width <= n:  #104 (line in Coconut source)

                    return n  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut_match_check_0 = False  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #105 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _ExpandBetween):  #105 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _ExpandBetween and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, _ExpandBetween, '_ExpandBetween', 2)  #105 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_9  #105 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_10[0]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                low = _coconut_match_set_name_low  #105 (line in Coconut source)
                width = _coconut_match_set_name_width  #105 (line in Coconut source)
                if width < low:  #105 (line in Coconut source)

                    return low  #105 (line in Coconut source)
                else:  #105 (line in Coconut source)
                    _coconut_match_check_0 = False  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, _ExpandBetween):  #106 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _ExpandBetween and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, _ExpandBetween, '_ExpandBetween', 2)  #106 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_12  #106 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_13[1]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                high = _coconut_match_set_name_high  #106 (line in Coconut source)
                width = _coconut_match_set_name_width  #106 (line in Coconut source)
                if width > high:  #106 (line in Coconut source)

                    return high  #106 (line in Coconut source)
                else:  #106 (line in Coconut source)
                    _coconut_match_check_0 = False  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 2:  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)

                return None  #107 (line in Coconut source)



        if _coconut_match_check_0 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def widthWhenFixed', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)




class OccSpec(_coconut.NamedTuple("OccSpec", [("predicate", '_coconut.typing.Callable[[str], bool]')])):  #110 (line in Coconut source)
    """
    data OccSpec
    -- the first character to line up a column by
    """  #114 (line in Coconut source)


    #: type AlignSpec
    #: -- which character to line up a column by, if any
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('predicate',)  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        predicate: _coconut.typing.Callable[[str], bool]  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (predicate,) = _coconut.data_field_getters(1)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('predicate',))  #110 (line in Coconut source)

if TYPE_CHECKING:  #119 (line in Coconut source)
    AlignSpec = _coconut.TypeAliasType("AlignSpec", '_coconut.typing.Optional[OccSpec]')  # type: _coconut.typing.TypeAlias  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    AlignSpec = _coconut_type_alias('AlignSpec', '_coconut.typing.Optional[OccSpec]', _coconut.globals())  #119 (line in Coconut source)


#: noAlign :: AlignSpec
noAlign: AlignSpec = None  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


def predAlign(pred: _coconut.typing.Callable[[str], bool]) -> AlignSpec:  #125 (line in Coconut source)
    """
    predAlign :: (Char -> Bool) -> AlignSpec
    """  #128 (line in Coconut source)
    return OccSpec(pred)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(predAlign)  #125 (line in Coconut source)


def charAlign(c: str) -> AlignSpec:  #132 (line in Coconut source)
    """
    charAlign :: Char -> AlignSpec
    """  #135 (line in Coconut source)
    return OccSpec((_coconut_complex_partial(_coconut.operator.eq, {1: c}, 2, ())))  #136 (line in Coconut source)


#: dotAlign :: AlignSpec
#: -- for numbers
if not TYPE_CHECKING: _coconut_lazy_annotate_def(charAlign)  #132 (line in Coconut source)


dotAlign: AlignSpec = charAlign(".")  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)


class CutMark(_coconut.NamedTuple("CutMark", [("leftMark", 'str'), ("rightMark", 'str')])):  #144 (line in Coconut source)
    """
    data CutMark = CutMark {leftMark :: String, rightMark :: String}
    -- what to put where something was cut off
    """  #148 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('leftMark', 'rightMark')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        leftMark: str  #144 (line in Coconut source)
        rightMark: str  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (leftMark, rightMark,) = _coconut.data_field_getters(2)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)

    @staticmethod  #149 (line in Coconut source)
    def __def__() -> CutMark:  #150 (line in Coconut source)
        return ellipsisCutMark  #150 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('leftMark', 'rightMark'))  #150 (line in Coconut source)

def doubleCutMark(l: str, r: str) -> CutMark:  #153 (line in Coconut source)
    """
    doubleCutMark :: String -> String -> CutMark
    """  #156 (line in Coconut source)
    return CutMark(l, r)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubleCutMark)  #153 (line in Coconut source)


def singleCutMark(mark: str) -> CutMark:  #160 (line in Coconut source)
    """
    singleCutMark :: String -> CutMark
    -- which is backwards on the right
    """  #164 (line in Coconut source)
    return CutMark(mark, mark[::-1])  #165 (line in Coconut source)


#: noCutMark, ellipsisCutMark :: CutMark
if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleCutMark)  #160 (line in Coconut source)


noCutMark: CutMark = singleCutMark("")  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)
ellipsisCutMark: CutMark = singleCutMark("…")  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)


class ColSpec(_coconut.NamedTuple("ColSpec", [("lenSpec", 'LenSpec'), ("position", 'Position'), ("alignSpec", 'AlignSpec'), ("cutMark", 'CutMark')])):  #173 (line in Coconut source)
    """
    data ColSpec
    -- how a column looks, usually made with column
    """  #182 (line in Coconut source)


    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('lenSpec', 'position', 'alignSpec', 'cutMark')  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        lenSpec: LenSpec  #173 (line in Coconut source)
        position: Position  #173 (line in Coconut source)
        alignSpec: AlignSpec  #173 (line in Coconut source)
        cutMark: CutMark  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lenSpec, position, alignSpec, cutMark,) = _coconut.data_field_getters(4)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    def __new__(cls,  #173 (line in Coconut source)
        lenSpec: LenSpec=expand,  #174 (line in Coconut source)
        position: Position=beginning,  #175 (line in Coconut source)
        alignSpec: AlignSpec=noAlign,  #176 (line in Coconut source)
        cutMark: CutMark=ellipsisCutMark):  #177 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (lenSpec, position, alignSpec, cutMark))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #173 (line in Coconut source)
        _field_defaults = {"lenSpec": __new__.__defaults__[0], "position": __new__.__defaults__[1], "alignSpec": __new__.__defaults__[2], "cutMark": __new__.__defaults__[3]}  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lenSpec', 'position', 'alignSpec', 'cutMark'))  #173 (line in Coconut source)

def column(  #185 (line in Coconut source)
    lenSpec: LenSpec,  #186 (line in Coconut source)
    position: Position,  #187 (line in Coconut source)
    alignSpec: AlignSpec=noAlign,  #188 (line in Coconut source)
    cutMark: CutMark=ellipsisCutMark  #189 (line in Coconut source)
    ) -> ColSpec:  #190 (line in Coconut source)
    """
    column :: LenSpec -> Position H -> AlignSpec -> CutMark -> ColSpec
    """  #193 (line in Coconut source)
    return ColSpec(lenSpec, position, alignSpec, cutMark)  #194 (line in Coconut source)


#: defColSpec :: ColSpec
if not TYPE_CHECKING: _coconut_lazy_annotate_def(column)  #185 (line in Coconut source)


defColSpec: ColSpec = ColSpec()  #198 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)

#: numCol :: ColSpec
#: -- numbers, with their points in line
numCol: ColSpec = column(expand, right, dotAlign)  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def fixedCol(n: int, position: Position) -> ColSpec:  #205 (line in Coconut source)
    """
    fixedCol :: Int -> Position H -> ColSpec
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(column)(fixed(n), position)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixedCol)  #205 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def fixedLeftCol(n: int) -> ColSpec:  #212 (line in Coconut source)
    """
    fixedLeftCol :: Int -> ColSpec
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(fixedCol)(n, left)  #216 (line in Coconut source)


# Headers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixedLeftCol)  #212 (line in Coconut source)


class HeaderColSpec(_coconut.NamedTuple("HeaderColSpec", [("position", 'Position'), ("cutMark", 'Maybe[CutMark]')])):  #222 (line in Coconut source)
    """
    data HeaderColSpec = HeaderColSpec (Position H) (Maybe CutMark)
    -- how a column's title looks (whose CutMark is the column's by default)
    """  #226 (line in Coconut source)


    __slots__ = ()  #222 (line in Coconut source)
    _coconut_is_data = True  #222 (line in Coconut source)
    __match_args__ = ('position', 'cutMark')  #222 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #222 (line in Coconut source)
    def __eq__(self, other):  #222 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #222 (line in Coconut source)
    def __hash__(self):  #222 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #222 (line in Coconut source)
    if not TYPE_CHECKING:  #222 (line in Coconut source)
        position: Position  #222 (line in Coconut source)
        cutMark: Maybe[CutMark]  #222 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #222 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #222 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #222 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #222 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #222 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (position, cutMark,) = _coconut.data_field_getters(2)  #222 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #222 (line in Coconut source)
    def __new__(cls, position: Position=center, cutMark: Maybe[CutMark]=nothing):  #222 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (position, cutMark))  #222 (line in Coconut source)
    if not TYPE_CHECKING:  #222 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #222 (line in Coconut source)
        _field_defaults = {"position": __new__.__defaults__[0], "cutMark": __new__.__defaults__[1]}  #222 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('position', 'cutMark'))  #222 (line in Coconut source)

def headerColumn(  #229 (line in Coconut source)
    position: Position,  #230 (line in Coconut source)
    cutMark: Maybe[CutMark]=nothing  #231 (line in Coconut source)
    ) -> HeaderColSpec:  #232 (line in Coconut source)
    """
    headerColumn :: Position H -> Maybe CutMark -> HeaderColSpec
    """  #235 (line in Coconut source)
    return HeaderColSpec(position, cutMark)  #236 (line in Coconut source)


#: defHeaderColSpec :: HeaderColSpec
if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerColumn)  #229 (line in Coconut source)


defHeaderColSpec: HeaderColSpec = HeaderColSpec()  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #240 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #254 (line in Coconut source)
if TYPE_CHECKING:  #243 (line in Coconut source)
    class _coconut_type_first_HeaderSpec(_coconut.type_first['HeaderSpec']): pass  # pyright: ignore[reportMissingTypeArgument]  #243 (line in Coconut source)
class _coconut_union_HeaderSpec(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_2]):  #243 (line in Coconut source)
    """
    data HeaderSpec sep a
        = GroupHS sep [HeaderSpec sep a] | HeaderHS HeaderColSpec a | NoneHS sep
    -- titles, and the separators between them
    """  #248 (line in Coconut source)
    __slots__ = ()  #243 (line in Coconut source)
    if TYPE_CHECKING:  #243 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_HeaderSpec[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #243 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HeaderSpec[_coconut.typing.Any, _coconut.typing.Any]]]'  #243 (line in Coconut source)
    else:  #243 (line in Coconut source)
        _coconut_union_variants = ('GroupHS', 'HeaderHS', 'NoneHS')  #243 (line in Coconut source)

    if TYPE_CHECKING:  #254 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[GroupHS[_coconut_typevar_S_0, _coconut_typevar_A_2], HeaderHS[_coconut_typevar_S_0, _coconut_typevar_A_2], NoneHS[_coconut_typevar_S_0, _coconut_typevar_A_2]], func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0]) -> HeaderSpec[_coconut_typevar_S_0, _coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #254 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #254 (line in Coconut source)
                if _coconut.isinstance(self, GroupHS) or _coconut.isinstance(self, HeaderHS) or _coconut.isinstance(self, NoneHS):  #254 (line in Coconut source)
                    pass  #254 (line in Coconut source)
                else:  #254 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #254 (line in Coconut source)
            if _coconut.isinstance(self, GroupHS):  #256 (line in Coconut source)
                _coconut_case_sep_0 = self.sep  #256 (line in Coconut source)
                hs = self.headers  #256 (line in Coconut source)
                return GroupHS(_coconut_case_sep_0, [h.__fmap__(func) for h in hs])  #256 (line in Coconut source)
            if _coconut.isinstance(self, HeaderHS):  #257 (line in Coconut source)
                spec = self.spec  #257 (line in Coconut source)
                title = self.title  #257 (line in Coconut source)
                return HeaderHS(spec, func(title))  #257 (line in Coconut source)
            if _coconut.isinstance(self, NoneHS):  #258 (line in Coconut source)
                _coconut_case_sep_1 = self.sep  #258 (line in Coconut source)
                return NoneHS(_coconut_case_sep_1)  #258 (line in Coconut source)

            raise _coconut.NotImplementedError  #254 (line in Coconut source)
    else:  #254 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #254 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #254 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #254 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #254 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #254 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #254 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #254 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #254 (line in Coconut source)
            if not _coconut_match_check_1:  #256 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #256 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #256 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #256 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, GroupHS):  #256 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is GroupHS and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, GroupHS, 'GroupHS', 2)  #256 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_15  #256 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #256 (line in Coconut source)
                            _coconut_match_set_name_sep = _coconut_match_temp_16[0]  #256 (line in Coconut source)
                            _coconut_match_set_name_hs = _coconut_match_temp_16[1]  #256 (line in Coconut source)
                            if not _coconut_match_kwargs:  #256 (line in Coconut source)
                                _coconut_match_check_1 = True  #256 (line in Coconut source)
                if _coconut_match_check_1:  #256 (line in Coconut source)
                    sep = _coconut_match_set_name_sep  #256 (line in Coconut source)
                    hs = _coconut_match_set_name_hs  #256 (line in Coconut source)
                    func = _coconut_match_set_name_func  #256 (line in Coconut source)

                    return GroupHS(sep, [h.__fmap__(func) for h in hs])  #256 (line in Coconut source)

            if not _coconut_match_check_1:  #257 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #257 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #257 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #257 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #257 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, HeaderHS):  #257 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is HeaderHS and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, HeaderHS, 'HeaderHS', 2)  #257 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_18  #257 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #257 (line in Coconut source)
                            _coconut_match_set_name_spec = _coconut_match_temp_19[0]  #257 (line in Coconut source)
                            _coconut_match_set_name_title = _coconut_match_temp_19[1]  #257 (line in Coconut source)
                            if not _coconut_match_kwargs:  #257 (line in Coconut source)
                                _coconut_match_check_1 = True  #257 (line in Coconut source)
                if _coconut_match_check_1:  #257 (line in Coconut source)
                    spec = _coconut_match_set_name_spec  #257 (line in Coconut source)
                    title = _coconut_match_set_name_title  #257 (line in Coconut source)
                    func = _coconut_match_set_name_func  #257 (line in Coconut source)

                    return HeaderHS(spec, func(title))  #257 (line in Coconut source)

            if not _coconut_match_check_1:  #258 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #258 (line in Coconut source)
                if _coconut_match_args_len == 2:  #258 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #258 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, NoneHS):  #258 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is NoneHS and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, NoneHS, 'NoneHS', 1)  #258 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #258 (line in Coconut source)
                            _coconut_match_set_name_sep = _coconut_match_temp_21[0]  #258 (line in Coconut source)
                            if not _coconut_match_kwargs:  #258 (line in Coconut source)
                                _coconut_match_check_1 = True  #258 (line in Coconut source)
                if _coconut_match_check_1:  #258 (line in Coconut source)
                    sep = _coconut_match_set_name_sep  #258 (line in Coconut source)

                    return NoneHS(sep)  #258 (line in Coconut source)


            if _coconut_match_check_1 is False:  #254 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #254 (line in Coconut source)




    if TYPE_CHECKING:  #260 (line in Coconut source)
        def __bimap__(self: _coconut.typing.Union[GroupHS[_coconut_typevar_S_0, _coconut_typevar_A_2], HeaderHS[_coconut_typevar_S_0, _coconut_typevar_A_2], NoneHS[_coconut_typevar_S_0, _coconut_typevar_A_2]], f: _coconut.typing.Callable[[_coconut_typevar_S_0], T.Any], g: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any]) -> HeaderSpec[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #260 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #260 (line in Coconut source)
                if _coconut.isinstance(self, GroupHS) or _coconut.isinstance(self, HeaderHS) or _coconut.isinstance(self, NoneHS):  #260 (line in Coconut source)
                    pass  #260 (line in Coconut source)
                else:  #260 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #260 (line in Coconut source)
            if _coconut.isinstance(self, GroupHS):  #262 (line in Coconut source)
                _coconut_case_sep_2 = self.sep  #262 (line in Coconut source)
                hs = self.headers  #262 (line in Coconut source)
                return GroupHS(  #262 (line in Coconut source)
                    f(_coconut_case_sep_2), [h.__bimap__(f, g) for h in hs])  #263 (line in Coconut source)
            if _coconut.isinstance(self, HeaderHS):  #265 (line in Coconut source)
                spec = self.spec  #265 (line in Coconut source)
                title = self.title  #265 (line in Coconut source)
                return HeaderHS(spec, g(title))  #265 (line in Coconut source)
            if _coconut.isinstance(self, NoneHS):  #266 (line in Coconut source)
                _coconut_case_sep_3 = self.sep  #266 (line in Coconut source)
                return NoneHS(f(_coconut_case_sep_3))  #266 (line in Coconut source)

            raise _coconut.NotImplementedError  #260 (line in Coconut source)
    else:  #260 (line in Coconut source)
        @_coconut_match_params('1 self, f, g', {"f": '_coconut.typing.Callable[[_coconut_typevar_S_0], T.Any]', "g": '_coconut.typing.Callable[[_coconut_typevar_A_2], T.Any]', "return": 'HeaderSpec[T.Any, T.Any]'}, classdict=_coconut.locals())  #260 (line in Coconut source)
        def __bimap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #260 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #260 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #260 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #260 (line in Coconut source)
            if not _coconut_match_check_2:  #262 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #262 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #262 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #262 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #262 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, GroupHS):  #262 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is GroupHS and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, GroupHS, 'GroupHS', 2)  #262 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_23  #262 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_24  #262 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #262 (line in Coconut source)
                            _coconut_match_set_name_sep = _coconut_match_temp_25[0]  #262 (line in Coconut source)
                            _coconut_match_set_name_hs = _coconut_match_temp_25[1]  #262 (line in Coconut source)
                            if not _coconut_match_kwargs:  #262 (line in Coconut source)
                                _coconut_match_check_2 = True  #262 (line in Coconut source)
                if _coconut_match_check_2:  #262 (line in Coconut source)
                    sep = _coconut_match_set_name_sep  #262 (line in Coconut source)
                    hs = _coconut_match_set_name_hs  #262 (line in Coconut source)
                    f = _coconut_match_set_name_f  #262 (line in Coconut source)
                    g = _coconut_match_set_name_g  #262 (line in Coconut source)

                    return GroupHS(  #262 (line in Coconut source)
                        f(sep), [h.__bimap__(f, g) for h in hs])  #263 (line in Coconut source)

            if not _coconut_match_check_2:  #265 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #265 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #265 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #265 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, HeaderHS):  #265 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is HeaderHS and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, HeaderHS, 'HeaderHS', 2)  #265 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_27  #265 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #265 (line in Coconut source)
                            _coconut_match_set_name_spec = _coconut_match_temp_28[0]  #265 (line in Coconut source)
                            _coconut_match_set_name_title = _coconut_match_temp_28[1]  #265 (line in Coconut source)
                            if not _coconut_match_kwargs:  #265 (line in Coconut source)
                                _coconut_match_check_2 = True  #265 (line in Coconut source)
                if _coconut_match_check_2:  #265 (line in Coconut source)
                    spec = _coconut_match_set_name_spec  #265 (line in Coconut source)
                    title = _coconut_match_set_name_title  #265 (line in Coconut source)
                    g = _coconut_match_set_name_g  #265 (line in Coconut source)

                    return HeaderHS(spec, g(title))  #265 (line in Coconut source)

            if not _coconut_match_check_2:  #266 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #266 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #266 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #266 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[1]  #266 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, NoneHS):  #266 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is NoneHS and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, NoneHS, 'NoneHS', 1)  #266 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #266 (line in Coconut source)
                            _coconut_match_set_name_sep = _coconut_match_temp_30[0]  #266 (line in Coconut source)
                            if not _coconut_match_kwargs:  #266 (line in Coconut source)
                                _coconut_match_check_2 = True  #266 (line in Coconut source)
                if _coconut_match_check_2:  #266 (line in Coconut source)
                    sep = _coconut_match_set_name_sep  #266 (line in Coconut source)
                    f = _coconut_match_set_name_f  #266 (line in Coconut source)

                    return NoneHS(f(sep))  #266 (line in Coconut source)


            if _coconut_match_check_2 is False:  #260 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bimap__', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)




    def __toList__(self: _coconut.typing.Union[GroupHS[_coconut_typevar_S_0, _coconut_typevar_A_2], HeaderHS[_coconut_typevar_S_0, _coconut_typevar_A_2], NoneHS[_coconut_typevar_S_0, _coconut_typevar_A_2]]) -> T.List[_coconut_typevar_A_2]:  # pyright: ignore[reportGeneralTypeIssues]  #268 (line in Coconut source)
        return [title for _, title in headerContents(self)]  #268 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #243 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HeaderSpec = _coconut.class_named(_coconut_py_str('HeaderSpec'))(_coconut_union_HeaderSpec)  #243 (line in Coconut source)
if TYPE_CHECKING:  #249 (line in Coconut source)
    class _coconut_data_tuple_GroupHS(_coconut.typing.Tuple['_coconut_typevar_S_0', 'T.List[HeaderSpec[_coconut_typevar_S_0, _coconut_typevar_A_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_2]):  #249 (line in Coconut source)
        pass  #249 (line in Coconut source)
    class _coconut_data_fields_GroupHS(_coconut_type_first_HeaderSpec, _coconut_data_tuple_GroupHS[_coconut_typevar_S_0, _coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_2]):  #249 (line in Coconut source)
        __match_args__ = ('sep', 'headers')  #249 (line in Coconut source)
        def __new__(cls, sep: '_coconut_typevar_S_0', headers: 'T.List[HeaderSpec[_coconut_typevar_S_0, _coconut_typevar_A_2]]'):  #249 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #249 (line in Coconut source)
        @_coconut.property  #249 (line in Coconut source)
        def sep(self) -> '_coconut_typevar_S_0':  #249 (line in Coconut source)
            raise _coconut.NotImplementedError()  #249 (line in Coconut source)
        @_coconut.property  #249 (line in Coconut source)
        def headers(self) -> 'T.List[HeaderSpec[_coconut_typevar_S_0, _coconut_typevar_A_2]]':  #249 (line in Coconut source)
            raise _coconut.NotImplementedError()  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    class _coconut_data_fields_GroupHS(_coconut.NamedTuple("GroupHS", [("sep", '_coconut_typevar_S_0'), ("headers", 'T.List[HeaderSpec[_coconut_typevar_S_0, _coconut_typevar_A_2]]')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_2]):  #249 (line in Coconut source)
        __slots__ = ()  #249 (line in Coconut source)
class GroupHS(_coconut_union_HeaderSpec[_coconut_typevar_S_0, _coconut_typevar_A_2], _coconut_data_fields_GroupHS[_coconut_typevar_S_0, _coconut_typevar_A_2], _coconut.union_variant):  #249 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('sep', 'headers')  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        sep: _coconut_typevar_S_0  #249 (line in Coconut source)
        headers: T.List[HeaderSpec[_coconut_typevar_S_0, _coconut_typevar_A_2]]  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sep, headers,) = _coconut.data_field_getters(2)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sep', 'headers'))  #249 (line in Coconut source)
if TYPE_CHECKING:  #250 (line in Coconut source)
    class _coconut_data_tuple_HeaderHS(_coconut.typing.Tuple['HeaderColSpec', '_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_2]):  #250 (line in Coconut source)
        pass  #250 (line in Coconut source)
    class _coconut_data_fields_HeaderHS(_coconut_type_first_HeaderSpec, _coconut_data_tuple_HeaderHS[_coconut_typevar_S_0, _coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_2]):  #250 (line in Coconut source)
        __match_args__ = ('spec', 'title')  #250 (line in Coconut source)
        def __new__(cls, spec: 'HeaderColSpec', title: '_coconut_typevar_A_2') -> 'HeaderHS[_coconut.typing.Any, _coconut_typevar_A_2]':  #250 (line in Coconut source)
            raise _coconut.NotImplementedError()  #250 (line in Coconut source)
        @_coconut.property  #250 (line in Coconut source)
        def spec(self) -> 'HeaderColSpec':  #250 (line in Coconut source)
            raise _coconut.NotImplementedError()  #250 (line in Coconut source)
        @_coconut.property  #250 (line in Coconut source)
        def title(self) -> '_coconut_typevar_A_2':  #250 (line in Coconut source)
            raise _coconut.NotImplementedError()  #250 (line in Coconut source)
else:  #250 (line in Coconut source)
    class _coconut_data_fields_HeaderHS(_coconut.NamedTuple("HeaderHS", [("spec", 'HeaderColSpec'), ("title", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_2]):  #250 (line in Coconut source)
        __slots__ = ()  #250 (line in Coconut source)
class HeaderHS(_coconut_union_HeaderSpec[_coconut_typevar_S_0, _coconut_typevar_A_2], _coconut_data_fields_HeaderHS[_coconut_typevar_S_0, _coconut_typevar_A_2], _coconut.union_variant):  #250 (line in Coconut source)
    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ('spec', 'title')  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        spec: HeaderColSpec  #250 (line in Coconut source)
        title: _coconut_typevar_A_2  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #250 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (spec, title,) = _coconut.data_field_getters(2)  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('spec', 'title'))  #250 (line in Coconut source)
if TYPE_CHECKING:  #251 (line in Coconut source)
    class _coconut_data_tuple_NoneHS(_coconut.typing.Tuple['_coconut_typevar_S_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_2]):  #251 (line in Coconut source)
        pass  #251 (line in Coconut source)
    class _coconut_data_fields_NoneHS(_coconut_type_first_HeaderSpec, _coconut_data_tuple_NoneHS[_coconut_typevar_S_0, _coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_2]):  #251 (line in Coconut source)
        __match_args__ = ('sep',)  #251 (line in Coconut source)
        def __new__(cls, sep: '_coconut_typevar_S_0') -> 'NoneHS[_coconut_typevar_S_0, _coconut.typing.Any]':  #251 (line in Coconut source)
            raise _coconut.NotImplementedError()  #251 (line in Coconut source)
        @_coconut.property  #251 (line in Coconut source)
        def sep(self) -> '_coconut_typevar_S_0':  #251 (line in Coconut source)
            raise _coconut.NotImplementedError()  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    class _coconut_data_fields_NoneHS(_coconut.NamedTuple("NoneHS", [("sep", '_coconut_typevar_S_0')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_2]):  #251 (line in Coconut source)
        __slots__ = ()  #251 (line in Coconut source)
class NoneHS(_coconut_union_HeaderSpec[_coconut_typevar_S_0, _coconut_typevar_A_2], _coconut_data_fields_NoneHS[_coconut_typevar_S_0, _coconut_typevar_A_2], _coconut.union_variant):  #251 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ('sep',)  #251 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        sep: _coconut_typevar_S_0  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #251 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sep,) = _coconut.data_field_getters(1)  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sep',))  #251 (line in Coconut source)

if TYPE_CHECKING:  #243 (line in Coconut source)
    _coconut_never_type_HeaderSpec: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_GroupHS[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_HeaderHS[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_NoneHS[_coconut.typing.Any, _coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #243 (line in Coconut source)
    HeaderSpec: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_HeaderSpec, GroupHS[_coconut_typevar_S_0, _coconut_typevar_A_2], HeaderHS[_coconut_typevar_S_0, _coconut_typevar_A_2], NoneHS[_coconut_typevar_S_0, _coconut_typevar_A_2]]  #243 (line in Coconut source)
else:  #243 (line in Coconut source)
    _coconut_union_HeaderSpec.__union_variants__ = (GroupHS, HeaderHS, NoneHS)  #243 (line in Coconut source)
    _coconut_union_HeaderSpec.__union__ = _coconut_union_HeaderSpec  #243 (line in Coconut source)
    HeaderSpec = _coconut_union_HeaderSpec  #243 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #271 (line in Coconut source)

def noneSepH(sep: _coconut_typevar_S_1) -> HeaderSpec[_coconut_typevar_S_1, str]:  #271 (line in Coconut source)
    """
    noneSepH :: sep -> HeaderSpec sep String
    -- no titles, and sep between everything
    """  #275 (line in Coconut source)
    return NoneHS(sep)  #276 (line in Coconut source)


#: noneH :: Default sep => HeaderSpec sep String
#: -- (for the separators that are LineStyles)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneSepH)  #271 (line in Coconut source)


noneH: HeaderSpec[LineStyle, str] = noneSepH(SingleLine())  #281 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #281 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #284 (line in Coconut source)

def fullSepH(sep: _coconut_typevar_S_2, specs: _coconut.typing.Iterable[HeaderColSpec], titles: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> HeaderSpec[_coconut_typevar_S_2, _coconut_typevar_A_3]:  #284 (line in Coconut source)
    """
    fullSepH :: sep -> [HeaderColSpec] -> [a] -> HeaderSpec sep a
    """  #287 (line in Coconut source)
    return GroupHS(sep, list(map(HeaderHS, specs, titles)))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullSepH)  #284 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #291 (line in Coconut source)

@_coconut_tco  #294 (line in Coconut source)
def fullH(specs: _coconut.typing.Iterable[HeaderColSpec], titles: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> HeaderSpec[LineStyle, _coconut_typevar_A_4]:  #291 (line in Coconut source)
    """
    fullH :: Default sep => [HeaderColSpec] -> [a] -> HeaderSpec sep a
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(fullSepH)(SingleLine(), specs, titles)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullH)  #291 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def titlesH(titles: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> HeaderSpec[LineStyle, _coconut_typevar_A_5]:  #298 (line in Coconut source)
    """
    titlesH :: Default sep => [a] -> HeaderSpec sep a
    -- titles in the middle of their columns
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(fullH)(cycle([defHeaderColSpec,]), titles)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(titlesH)  #298 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #306 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #306 (line in Coconut source)

def groupH(sep: _coconut_typevar_S_3, headers: _coconut.typing.Iterable[HeaderSpec[_coconut_typevar_S_3, _coconut_typevar_A_6]]) -> HeaderSpec[_coconut_typevar_S_3, _coconut_typevar_A_6]:  #306 (line in Coconut source)
    """
    groupH :: sep -> [HeaderSpec sep a] -> HeaderSpec sep a
    """  #309 (line in Coconut source)
    return GroupHS(sep, list(headers))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupH)  #306 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #313 (line in Coconut source)

def headerH(spec: HeaderColSpec, title: _coconut_typevar_A_7) -> HeaderSpec[T.Any, _coconut_typevar_A_7]:  #313 (line in Coconut source)
    """
    headerH :: HeaderColSpec -> a -> HeaderSpec sep a
    """  #316 (line in Coconut source)
    return HeaderHS(spec, title)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerH)  #313 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #320 (line in Coconut source)
_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #320 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #320 (line in Coconut source)

@_coconut_tco  #328 (line in Coconut source)
def zipHeader(  #320 (line in Coconut source)
    missing: _coconut_typevar_B_1,  #321 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_B_1],  #322 (line in Coconut source)
    header: HeaderSpec[_coconut_typevar_S_4, _coconut_typevar_A_8]  #323 (line in Coconut source)
    ) -> HeaderSpec[_coconut_typevar_S_4, (_coconut.typing.Tuple[_coconut_typevar_B_1, _coconut_typevar_A_8])]:  #324 (line in Coconut source)
    """
    zipHeader :: b -> [b] -> HeaderSpec sep a -> HeaderSpec sep (b, a)
    -- each title with an x, or missing if there aren't enough of them
    """  #328 (line in Coconut source)
    _coconut_where_supply_0 = iter(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: xs), lambda: cycle([missing,])))))  #330 (line in Coconut source)


    return _coconut_tail_call_of(header.__fmap__)(lambda title: (next(_coconut_where_supply_0), title))  #329 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipHeader)  #320 (line in Coconut source)


if TYPE_CHECKING:  #333 (line in Coconut source)
    _coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #333 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #333 (line in Coconut source)
    def flattenHeader(header: HeaderSpec[_coconut_typevar_S_5, _coconut_typevar_A_9]) -> T.List[Either[_coconut_typevar_S_5, _coconut_typevar_A_9]]:  #333 (line in Coconut source)
        """
    flattenHeader :: HeaderSpec sep a -> [Either sep a]
    -- the titles, with the separators between them
    """  #333 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #333 (line in Coconut source)
            if _coconut.isinstance(header, GroupHS) or _coconut.isinstance(header, HeaderHS) or _coconut.isinstance(header, NoneHS):  #333 (line in Coconut source)
                pass  #333 (line in Coconut source)
            else:  #333 (line in Coconut source)
                _coconut.match_must_be_total(header)  #333 (line in Coconut source)
        if _coconut.isinstance(header, GroupHS):  #339 (line in Coconut source)
            sep = header.sep  #339 (line in Coconut source)
            hs = header.headers  #340 (line in Coconut source)
            return [x  #340 (line in Coconut source)
                for i, h in enumerate(hs)  #341 (line in Coconut source)
                for x in ([Left(sep),] if i else []) + flattenHeader(h)]  #342 (line in Coconut source)
        if _coconut.isinstance(header, HeaderHS):  #344 (line in Coconut source)
            title = header.title  #344 (line in Coconut source)
            return [Right(title),]  #344 (line in Coconut source)
        if _coconut.isinstance(header, NoneHS):  #345 (line in Coconut source)
            return []  #345 (line in Coconut source)


        raise _coconut.NotImplementedError  #333 (line in Coconut source)
else:  #333 (line in Coconut source)
    @_coconut_match_params('1 header')  #333 (line in Coconut source)
    def flattenHeader(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #333 (line in Coconut source)
        """
    flattenHeader :: HeaderSpec sep a -> [Either sep a]
    -- the titles, with the separators between them
    """  #333 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #333 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #333 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #333 (line in Coconut source)
        if not _coconut_match_check_3:  #339 (line in Coconut source)
            if _coconut_match_args_len == 1:  #339 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #339 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, GroupHS):  #339 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is GroupHS and _coconut.len(_coconut_match_temp_31) == 2 else _coconut_match_data_fields(_coconut_match_temp_31, GroupHS, 'GroupHS', 2)  #339 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #339 (line in Coconut source)
                        _coconut_match_set_name_sep = _coconut_match_temp_32[0]  #339 (line in Coconut source)
                        _coconut_match_set_name_hs = _coconut_match_temp_32[1]  #339 (line in Coconut source)
                        if not _coconut_match_kwargs:  #339 (line in Coconut source)
                            _coconut_match_check_3 = True  #339 (line in Coconut source)
            if _coconut_match_check_3:  #339 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #339 (line in Coconut source)
                hs = _coconut_match_set_name_hs  #339 (line in Coconut source)

                return [x  #340 (line in Coconut source)
                    for i, h in enumerate(hs)  #341 (line in Coconut source)
                    for x in ([Left(sep),] if i else []) + flattenHeader(h)]  #342 (line in Coconut source)

        if not _coconut_match_check_3:  #344 (line in Coconut source)
            if _coconut_match_args_len == 1:  #344 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #344 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, HeaderHS):  #344 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is HeaderHS and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, HeaderHS, 'HeaderHS', 2)  #344 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #344 (line in Coconut source)
                        _coconut_match_set_name_title = _coconut_match_temp_34[1]  #344 (line in Coconut source)
                        if not _coconut_match_kwargs:  #344 (line in Coconut source)
                            _coconut_match_check_3 = True  #344 (line in Coconut source)
            if _coconut_match_check_3:  #344 (line in Coconut source)
                title = _coconut_match_set_name_title  #344 (line in Coconut source)

                return [Right(title),]  #344 (line in Coconut source)

        if not _coconut_match_check_3:  #345 (line in Coconut source)
            if _coconut_match_args_len == 1:  #345 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #345 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, NoneHS):  #345 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is NoneHS and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, NoneHS, 'NoneHS', 1)  #345 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_3 = True  #345 (line in Coconut source)
            if _coconut_match_check_3:  #345 (line in Coconut source)

                return []  #345 (line in Coconut source)



        if _coconut_match_check_3 is False:  #333 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def flattenHeader[S, A]', _coconut_match_args, _coconut_match_kwargs)  #333 (line in Coconut source)




if TYPE_CHECKING:  #348 (line in Coconut source)
    _coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #348 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #348 (line in Coconut source)
    def headerContents(header: HeaderSpec[_coconut_typevar_S_6, _coconut_typevar_A_10]) -> T.List[(_coconut.typing.Tuple[HeaderColSpec, _coconut_typevar_A_10])]:  #348 (line in Coconut source)
        """
    headerContents :: HeaderSpec sep a -> [(HeaderColSpec, a)]
    """  #348 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #348 (line in Coconut source)
            if _coconut.isinstance(header, GroupHS) or _coconut.isinstance(header, HeaderHS) or _coconut.isinstance(header, NoneHS):  #348 (line in Coconut source)
                pass  #348 (line in Coconut source)
            else:  #348 (line in Coconut source)
                _coconut.match_must_be_total(header)  #348 (line in Coconut source)
        if _coconut.isinstance(header, GroupHS):  #353 (line in Coconut source)
            hs = header.headers  #353 (line in Coconut source)
            return [x for h in hs for x in headerContents(h)]  #353 (line in Coconut source)
        if _coconut.isinstance(header, HeaderHS):  #354 (line in Coconut source)
            spec = header.spec  #354 (line in Coconut source)
            title = header.title  #354 (line in Coconut source)
            return [(spec, title),]  #354 (line in Coconut source)
        if _coconut.isinstance(header, NoneHS):  #355 (line in Coconut source)
            return []  #355 (line in Coconut source)


        # Tables:


        raise _coconut.NotImplementedError  #348 (line in Coconut source)
else:  #348 (line in Coconut source)
    @_coconut_match_params('1 header')  #348 (line in Coconut source)
    def headerContents(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #348 (line in Coconut source)
        """
    headerContents :: HeaderSpec sep a -> [(HeaderColSpec, a)]
    """  #348 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #348 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #348 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #348 (line in Coconut source)
        if not _coconut_match_check_4:  #353 (line in Coconut source)
            if _coconut_match_args_len == 1:  #353 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #353 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, GroupHS):  #353 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is GroupHS and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, GroupHS, 'GroupHS', 2)  #353 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #353 (line in Coconut source)
                        _coconut_match_set_name_hs = _coconut_match_temp_38[1]  #353 (line in Coconut source)
                        if not _coconut_match_kwargs:  #353 (line in Coconut source)
                            _coconut_match_check_4 = True  #353 (line in Coconut source)
            if _coconut_match_check_4:  #353 (line in Coconut source)
                hs = _coconut_match_set_name_hs  #353 (line in Coconut source)

                return [x for h in hs for x in headerContents(h)]  #353 (line in Coconut source)

        if not _coconut_match_check_4:  #354 (line in Coconut source)
            if _coconut_match_args_len == 1:  #354 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #354 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, HeaderHS):  #354 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is HeaderHS and _coconut.len(_coconut_match_temp_39) == 2 else _coconut_match_data_fields(_coconut_match_temp_39, HeaderHS, 'HeaderHS', 2)  #354 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #354 (line in Coconut source)
                        _coconut_match_set_name_spec = _coconut_match_temp_40[0]  #354 (line in Coconut source)
                        _coconut_match_set_name_title = _coconut_match_temp_40[1]  #354 (line in Coconut source)
                        if not _coconut_match_kwargs:  #354 (line in Coconut source)
                            _coconut_match_check_4 = True  #354 (line in Coconut source)
            if _coconut_match_check_4:  #354 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #354 (line in Coconut source)
                title = _coconut_match_set_name_title  #354 (line in Coconut source)

                return [(spec, title),]  #354 (line in Coconut source)

        if not _coconut_match_check_4:  #355 (line in Coconut source)
            if _coconut_match_args_len == 1:  #355 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #355 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, NoneHS):  #355 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is NoneHS and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, NoneHS, 'NoneHS', 1)  #355 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #355 (line in Coconut source)
                        if not _coconut_match_kwargs:  #355 (line in Coconut source)
                            _coconut_match_check_4 = True  #355 (line in Coconut source)
            if _coconut_match_check_4:  #355 (line in Coconut source)

                return []  #355 (line in Coconut source)






        if _coconut_match_check_4 is False:  #348 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def headerContents[S, A]', _coconut_match_args, _coconut_match_kwargs)  #348 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #361 (line in Coconut source)
if TYPE_CHECKING:  #361 (line in Coconut source)
    class _coconut_data_fields_RowGroup(_coconut.typing.Tuple['T.List[T.List[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_11]):  #361 (line in Coconut source)
        __match_args__ = ('rows',)  #361 (line in Coconut source)
        def __new__(cls, rows: 'T.List[T.List[T.Any]]') -> 'RowGroup[_coconut.typing.Any]':  #361 (line in Coconut source)
            raise _coconut.NotImplementedError()  #361 (line in Coconut source)
        @_coconut.property  #361 (line in Coconut source)
        def rows(self) -> 'T.List[T.List[T.Any]]':  #361 (line in Coconut source)
            raise _coconut.NotImplementedError()  #361 (line in Coconut source)
else:  #361 (line in Coconut source)
    class _coconut_data_fields_RowGroup(_coconut.NamedTuple("RowGroup", [("rows", 'T.List[T.List[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_11]):  #361 (line in Coconut source)
        __slots__ = ()  #361 (line in Coconut source)
class RowGroup(_coconut_data_fields_RowGroup[_coconut_typevar_A_11], _coconut.typing.Generic[_coconut_typevar_A_11]):  #361 (line in Coconut source)
    """
    data RowGroup a
    -- rows without lines between them, some of whose cells can be Nothing
    """  #365 (line in Coconut source)


    __slots__ = ()  #361 (line in Coconut source)
    _coconut_is_data = True  #361 (line in Coconut source)
    __match_args__ = ('rows',)  #361 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #361 (line in Coconut source)
    def __eq__(self, other):  #361 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #361 (line in Coconut source)
    def __hash__(self):  #361 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #361 (line in Coconut source)
    if not TYPE_CHECKING:  #361 (line in Coconut source)
        rows: T.List[T.List[T.Any]]  #361 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #361 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #361 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #361 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #361 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #361 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #361 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rows,) = _coconut.data_field_getters(1)  #361 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #361 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rows',))  #361 (line in Coconut source)

_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #368 (line in Coconut source)

def rowsG(rows: _coconut.typing.Iterable[Row[_coconut_typevar_A_12]]) -> RowGroup[_coconut_typevar_A_12]:  #368 (line in Coconut source)
    """
    rowsG :: [Row a] -> RowGroup a
    """  #371 (line in Coconut source)
    return RowGroup(list(_coconut.map(list, rows)))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowsG)  #368 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #375 (line in Coconut source)

@_coconut_tco  #378 (line in Coconut source)
def rowG(row: Row[_coconut_typevar_A_13]) -> RowGroup[_coconut_typevar_A_13]:  #375 (line in Coconut source)
    """
    rowG :: Row a -> RowGroup a
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(rowsG)([row,])  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowG)  #375 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #382 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #382 (line in Coconut source)
_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #382 (line in Coconut source)
if TYPE_CHECKING:  #382 (line in Coconut source)
    class _coconut_data_fields_TableSpec(_coconut.typing.Tuple['_coconut.typing.Iterable[ColSpec]', 'TableStyle[_coconut_typevar_R_0, _coconut_typevar_C_0]', 'HeaderSpec[_coconut_typevar_R_0, T.Any]', 'HeaderSpec[_coconut_typevar_C_0, T.Any]', 'T.List[RowGroup[_coconut_typevar_A_14]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_C_0, _coconut_typevar_A_14]):  #382 (line in Coconut source)
        __match_args__ = ('colSpecs', 'tableStyle', 'rowHeader', 'colHeader', 'rowGroups')  #382 (line in Coconut source)
        def __new__(cls,  #382 (line in Coconut source)
            colSpecs: '_coconut.typing.Iterable[ColSpec]',  #383 (line in Coconut source)
            tableStyle: 'TableStyle[_coconut_typevar_R_0, _coconut_typevar_C_0]',  #384 (line in Coconut source)
            rowHeader: 'HeaderSpec[_coconut_typevar_R_0, T.Any]',  #385 (line in Coconut source)
            colHeader: 'HeaderSpec[_coconut_typevar_C_0, T.Any]',  #386 (line in Coconut source)
            rowGroups: 'T.List[RowGroup[_coconut_typevar_A_14]]'):  #387 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #382 (line in Coconut source)
        @_coconut.property  #382 (line in Coconut source)
        def colSpecs(self) -> '_coconut.typing.Iterable[ColSpec]':  #382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #382 (line in Coconut source)
        @_coconut.property  #382 (line in Coconut source)
        def tableStyle(self) -> 'TableStyle[_coconut_typevar_R_0, _coconut_typevar_C_0]':  #382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #382 (line in Coconut source)
        @_coconut.property  #382 (line in Coconut source)
        def rowHeader(self) -> 'HeaderSpec[_coconut_typevar_R_0, T.Any]':  #382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #382 (line in Coconut source)
        @_coconut.property  #382 (line in Coconut source)
        def colHeader(self) -> 'HeaderSpec[_coconut_typevar_C_0, T.Any]':  #382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #382 (line in Coconut source)
        @_coconut.property  #382 (line in Coconut source)
        def rowGroups(self) -> 'T.List[RowGroup[_coconut_typevar_A_14]]':  #382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #382 (line in Coconut source)
else:  #382 (line in Coconut source)
    class _coconut_data_fields_TableSpec(_coconut.NamedTuple("TableSpec", [("colSpecs", '_coconut.typing.Iterable[ColSpec]'), ("tableStyle", 'TableStyle[_coconut_typevar_R_0, _coconut_typevar_C_0]'), ("rowHeader", 'HeaderSpec[_coconut_typevar_R_0, T.Any]'), ("colHeader", 'HeaderSpec[_coconut_typevar_C_0, T.Any]'), ("rowGroups", 'T.List[RowGroup[_coconut_typevar_A_14]]')]), _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_C_0, _coconut_typevar_A_14]):  #382 (line in Coconut source)
        __slots__ = ()  #382 (line in Coconut source)
class TableSpec(_coconut_data_fields_TableSpec[_coconut_typevar_R_0, _coconut_typevar_C_0, _coconut_typevar_A_14], _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_C_0, _coconut_typevar_A_14]):  #382 (line in Coconut source)
    """
    data TableSpec rowSep colSep r c a
    -- a whole table
    """  #392 (line in Coconut source)


    __slots__ = ()  #382 (line in Coconut source)
    _coconut_is_data = True  #382 (line in Coconut source)
    __match_args__ = ('colSpecs', 'tableStyle', 'rowHeader', 'colHeader', 'rowGroups')  #382 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #382 (line in Coconut source)
    def __eq__(self, other):  #382 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #382 (line in Coconut source)
    def __hash__(self):  #382 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #382 (line in Coconut source)
    if not TYPE_CHECKING:  #382 (line in Coconut source)
        colSpecs: _coconut.typing.Iterable[ColSpec]  #382 (line in Coconut source)
        tableStyle: TableStyle[_coconut_typevar_R_0, _coconut_typevar_C_0]  #382 (line in Coconut source)
        rowHeader: HeaderSpec[_coconut_typevar_R_0, T.Any]  #382 (line in Coconut source)
        colHeader: HeaderSpec[_coconut_typevar_C_0, T.Any]  #382 (line in Coconut source)
        rowGroups: T.List[RowGroup[_coconut_typevar_A_14]]  #382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #382 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #382 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #382 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (colSpecs, tableStyle, rowHeader, colHeader, rowGroups,) = _coconut.data_field_getters(5)  #382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #382 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('colSpecs', 'tableStyle', 'rowHeader', 'colHeader', 'rowGroups'))  #382 (line in Coconut source)

_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #395 (line in Coconut source)

@_coconut_tco  #405 (line in Coconut source)
def simpleTableS(  #395 (line in Coconut source)
    style: TableStyle[LineStyle, LineStyle],  #396 (line in Coconut source)
    groups: _coconut.typing.Iterable[RowGroup[_coconut_typevar_A_15]]  #397 (line in Coconut source)
    ) -> TableSpec[LineStyle, LineStyle, _coconut_typevar_A_15]:  #398 (line in Coconut source)
    """
    simpleTableS
        :: (Default rowSep, Default colSep)
        => TableStyle rowSep colSep
        -> [RowGroup a]
        -> TableSpec rowSep colSep String String a
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(headerlessTableS)(cycle([defColSpec,]), style, groups)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleTableS)  #395 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #409 (line in Coconut source)

@_coconut_tco  #421 (line in Coconut source)
def headerlessTableS(  #409 (line in Coconut source)
    specs: _coconut.typing.Iterable[ColSpec],  #410 (line in Coconut source)
    style: TableStyle[LineStyle, LineStyle],  #411 (line in Coconut source)
    groups: _coconut.typing.Iterable[RowGroup[_coconut_typevar_A_16]]  #412 (line in Coconut source)
    ) -> TableSpec[LineStyle, LineStyle, _coconut_typevar_A_16]:  #413 (line in Coconut source)
    """
    headerlessTableS
        :: (Default rowSep, Default colSep)
        => [ColSpec]
        -> TableStyle rowSep colSep
        -> [RowGroup a]
        -> TableSpec rowSep colSep String String a
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(fullTableS)(specs, style, noneH, noneH, groups)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerlessTableS)  #409 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #425 (line in Coconut source)
_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #425 (line in Coconut source)

@_coconut_tco  #439 (line in Coconut source)
def columnHeaderTableS(  #425 (line in Coconut source)
    specs: _coconut.typing.Iterable[ColSpec],  #426 (line in Coconut source)
    style: TableStyle[LineStyle, _coconut_typevar_C_1],  #427 (line in Coconut source)
    header: HeaderSpec[_coconut_typevar_C_1, T.Any],  #428 (line in Coconut source)
    groups: _coconut.typing.Iterable[RowGroup[_coconut_typevar_A_17]]  #429 (line in Coconut source)
    ) -> TableSpec[LineStyle, _coconut_typevar_C_1, _coconut_typevar_A_17]:  #430 (line in Coconut source)
    """
    columnHeaderTableS
        :: Default rowSep
        => [ColSpec]
        -> TableStyle rowSep colSep
        -> HeaderSpec colSep c
        -> [RowGroup a]
        -> TableSpec rowSep colSep String c a
    """  #439 (line in Coconut source)
    return _coconut_tail_call_of(fullTableS)(specs, style, noneH, header, groups)  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnHeaderTableS)  #425 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #443 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #443 (line in Coconut source)
_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #443 (line in Coconut source)

def fullTableS(  #443 (line in Coconut source)
    specs: _coconut.typing.Iterable[ColSpec],  #444 (line in Coconut source)
    style: TableStyle[_coconut_typevar_R_1, _coconut_typevar_C_2],  #445 (line in Coconut source)
    rowHeader: HeaderSpec[_coconut_typevar_R_1, T.Any],  #446 (line in Coconut source)
    colHeader: HeaderSpec[_coconut_typevar_C_2, T.Any],  #447 (line in Coconut source)
    groups: _coconut.typing.Iterable[RowGroup[_coconut_typevar_A_18]]  #448 (line in Coconut source)
    ) -> TableSpec[_coconut_typevar_R_1, _coconut_typevar_C_2, _coconut_typevar_A_18]:  #449 (line in Coconut source)
    """
    fullTableS
        :: [ColSpec]
        -> TableStyle rowSep colSep
        -> HeaderSpec rowSep r
        -> HeaderSpec colSep c
        -> [RowGroup a]
        -> TableSpec rowSep colSep r c a
    """  #458 (line in Coconut source)
    return TableSpec(specs, style, rowHeader, colHeader, list(groups))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullTableS)  #443 (line in Coconut source)


__all__ = [  #462 (line in Coconut source)
    "Row",  #463 (line in Coconut source)
    "Col",  #464 (line in Coconut source)
    "Position",  #465 (line in Coconut source)
    "Start",  #466 (line in Coconut source)
    "Center",  #467 (line in Coconut source)
    "End",  #468 (line in Coconut source)
    "left",  #469 (line in Coconut source)
    "right",  #470 (line in Coconut source)
    "center",  #471 (line in Coconut source)
    "top",  #472 (line in Coconut source)
    "bottom",  #473 (line in Coconut source)
    "beginning",  #474 (line in Coconut source)
    "LenSpec",  #475 (line in Coconut source)
    "expand",  #476 (line in Coconut source)
    "fixed",  #477 (line in Coconut source)
    "expandUntil",  #478 (line in Coconut source)
    "fixedUntil",  #479 (line in Coconut source)
    "expandBetween",  #480 (line in Coconut source)
    "widthWhenFixed",  #481 (line in Coconut source)
    "OccSpec", "AlignSpec", "noAlign", "predAlign", "charAlign", "dotAlign",  #482 (line in Coconut source)
    "CutMark", "noCutMark", "singleCutMark", "doubleCutMark", "ellipsisCutMark",  #483 (line in Coconut source)
    "ColSpec", "column", "defColSpec", "numCol", "fixedCol", "fixedLeftCol",  #484 (line in Coconut source)
    "HeaderColSpec", "headerColumn", "defHeaderColSpec",  #485 (line in Coconut source)
    "HeaderSpec",  #486 (line in Coconut source)
    "GroupHS",  #487 (line in Coconut source)
    "HeaderHS",  #488 (line in Coconut source)
    "NoneHS",  #489 (line in Coconut source)
    "noneSepH",  #490 (line in Coconut source)
    "noneH",  #491 (line in Coconut source)
    "fullSepH",  #492 (line in Coconut source)
    "fullH",  #493 (line in Coconut source)
    "titlesH",  #494 (line in Coconut source)
    "groupH",  #495 (line in Coconut source)
    "headerH",  #496 (line in Coconut source)
    "zipHeader", "flattenHeader", "headerContents",  #497 (line in Coconut source)
    "RowGroup", "rowsG", "rowG",  #498 (line in Coconut source)
    "TableSpec", "simpleTableS", "headerlessTableS", "columnHeaderTableS", "fullTableS"]  #499 (line in Coconut source)
