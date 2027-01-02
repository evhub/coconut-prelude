#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x74dd3574

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Text/Layout/Table/Cell/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Layout.Table.Cell (the table-layout package): what can be in a table, and
how to make it as wide as it has to be.

A cell can be a string, a number, or a Maybe or Either of them; a WideString
(prelude.Text.Layout.Table.Cell.WideString), some of whose characters are two
columns wide; or Formatted text (prelude.Text.Layout.Table.Cell.Formatted), with
colors, for example. For another type, define __visibleLength__(),
__measureAlignment__(pred), and __buildCell__(l, r), the text with l and r
columns added to or, if they're negative, taken from its sides.

Haskell's functions make any StringBuilder, and these a str.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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

from prelude.base.instances import defines  #17 (line in Coconut source)
from prelude.base.instances import method  #17 (line in Coconut source)
from prelude.base.instances import noInstance  #17 (line in Coconut source)
from prelude.base.show import show  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import maybe  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import Center  #20 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import CutMark  #20 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import End  #20 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import OccSpec  #20 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import Position  #20 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import Start  #20 (line in Coconut source)


class AlignInfo(_coconut.NamedTuple("AlignInfo", [("before", 'int'), ("after", 'Maybe[int]')])):  #23 (line in Coconut source)
    """
    data AlignInfo = AlignInfo Int (Maybe Int)
    -- how much is before the character that a column is lined up by, and how
    --  much is after it, if it's there
    """  #28 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('before', 'after')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        before: int  #23 (line in Coconut source)
        after: Maybe[int]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    @staticmethod  #29 (line in Coconut source)
    def __mempty__() -> AlignInfo:  #30 (line in Coconut source)
        return AlignInfo(0, nothing)  #30 (line in Coconut source)


    def __mappend__(self, other: AlignInfo) -> AlignInfo:  #32 (line in Coconut source)
        _coconut_where_afters_0 = [*self.after, *other.after]  #36 (line in Coconut source)


        return AlignInfo(  #33 (line in Coconut source)
            max(self.before, other.before), Just(max(_coconut_where_afters_0)) if _coconut_where_afters_0 else nothing)  #34 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after'))  #36 (line in Coconut source)

def widthAI(info: AlignInfo) -> int:  #39 (line in Coconut source)
    """
    widthAI :: AlignInfo -> Int
    """  #42 (line in Coconut source)
    return info.before + _rest(info)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(widthAI)  #39 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _rest(info: AlignInfo) -> int:  #46 (line in Coconut source)
    """How much there is from the character on."""  #47 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(0, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), info.after)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest)  #46 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #51 (line in Coconut source)
if TYPE_CHECKING:  #51 (line in Coconut source)
    class _coconut_data_fields_CellView(_coconut.typing.Tuple['_coconut_typevar_A_0', 'int', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #51 (line in Coconut source)
        __match_args__ = ('baseCell', 'leftAdjustment', 'rightAdjustment')  #51 (line in Coconut source)
        def __new__(cls, baseCell: '_coconut_typevar_A_0', leftAdjustment: 'int', rightAdjustment: 'int'):  #51 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def baseCell(self) -> '_coconut_typevar_A_0':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def leftAdjustment(self) -> 'int':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def rightAdjustment(self) -> 'int':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    class _coconut_data_fields_CellView(_coconut.NamedTuple("CellView", [("baseCell", '_coconut_typevar_A_0'), ("leftAdjustment", 'int'), ("rightAdjustment", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #51 (line in Coconut source)
        __slots__ = ()  #51 (line in Coconut source)
class CellView(_coconut_data_fields_CellView[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #51 (line in Coconut source)
    """
    data CellView a = CellView {baseCell :: a, leftAdjustment :: Int, rightAdjustment :: Int}
    -- a cell with spaces added to its sides, or some of it left out
    """  #55 (line in Coconut source)

    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('baseCell', 'leftAdjustment', 'rightAdjustment')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        baseCell: _coconut_typevar_A_0  #51 (line in Coconut source)
        leftAdjustment: int  #51 (line in Coconut source)
        rightAdjustment: int  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (baseCell, leftAdjustment, rightAdjustment,) = _coconut.data_field_getters(3)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

    def __visibleLength__(self) -> int:  #57 (line in Coconut source)
        return visibleLength(self.baseCell) + self.leftAdjustment + self.rightAdjustment  #58 (line in Coconut source)


    def __measureAlignment__(self, pred: _coconut.typing.Callable[[str], bool]) -> AlignInfo:  #60 (line in Coconut source)
        before, after = measureAlignment(pred, self.baseCell)  #61 (line in Coconut source)
        l, r = self.leftAdjustment, self.rightAdjustment  #62 (line in Coconut source)
        found = (isinstance)(after, Just) and before >= -l and after.x >= -r  #63 (line in Coconut source)
        return (  #64 (line in Coconut source)
            AlignInfo(before + l, Just(after.x + r))  #65 (line in Coconut source)
            if (isinstance)(after, Just) and found  #66 (line in Coconut source)
            else AlignInfo(max(0, before + maybe(0, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), after) + l + r), nothing))  #67 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __buildCell__(self, l: int, r: int) -> str:  #70 (line in Coconut source)
        return _coconut_tail_call_of(buildCellView)(  #71 (line in Coconut source)
            CellView(self.baseCell, self.leftAdjustment + l, self.rightAdjustment + r))  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('baseCell', 'leftAdjustment', 'rightAdjustment'))  #71 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #76 (line in Coconut source)

def adjustCell(l: int, r: int, cell: _coconut_typevar_A_1) -> CellView[_coconut_typevar_A_1]:  #76 (line in Coconut source)
    """
    adjustCell :: Int -> Int -> a -> CellView a
    """  #79 (line in Coconut source)
    return CellView(cell, l, r)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustCell)  #76 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def dropLeft(n: int, cell: _coconut_typevar_A_2) -> CellView[_coconut_typevar_A_2]:  #83 (line in Coconut source)
    """
    dropLeft :: Int -> a -> CellView a
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(dropBoth)(n, 0, cell)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropLeft)  #83 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def dropRight(n: int, cell: _coconut_typevar_A_3) -> CellView[_coconut_typevar_A_3]:  #90 (line in Coconut source)
    """
    dropRight :: Int -> a -> CellView a
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(dropBoth)(0, n, cell)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropRight)  #90 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #97 (line in Coconut source)

def dropBoth(l: int, r: int, cell: _coconut_typevar_A_4) -> CellView[_coconut_typevar_A_4]:  #97 (line in Coconut source)
    """
    dropBoth :: Int -> Int -> a -> CellView a
    """  #100 (line in Coconut source)
    return CellView(cell, -max(0, l), -max(0, r))  #101 (line in Coconut source)


# class Cell


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropBoth)  #97 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def visibleLength(cell: T.Any) -> int:  #107 (line in Coconut source)
        """
    visibleLength :: Cell a => a -> Int
    -- how many columns wide it is
    """  #107 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_cell_0 = cell  #113 (line in Coconut source)
        if (defines)(_coconut_case_cell_0, "__visibleLength__"):  #115 (line in Coconut source)
            return method(_coconut_case_cell_0, "__visibleLength__")()  #116 (line in Coconut source)
        if _coconut.isinstance(cell, str):  #117 (line in Coconut source)
            _coconut_case_cell_1 = _coconut_sentinel  #117 (line in Coconut source)
            return len(_coconut_case_cell_1)  #117 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #118 (line in Coconut source)
        if _coconut.is_instance(cell, _coconut_case_instance_0):  #118 (line in Coconut source)
            return 0  #118 (line in Coconut source)
        if (_coconut.isinstance(cell, Just) or _coconut.isinstance(cell, Left) or _coconut.isinstance(cell, Right)):  #119 (line in Coconut source)
            _coconut_case_cell_2 = _coconut_sentinel  #119 (line in Coconut source)
            return visibleLength(_coconut_case_cell_2)  #119 (line in Coconut source)
        _coconut_case_item_0 = cell  #120 (line in Coconut source)
        if _coconut.bool():  #120 (line in Coconut source)
            _coconut_case_cell_3 = _coconut_sentinel  #120 (line in Coconut source)
            return len(show(_coconut_case_cell_3))  #120 (line in Coconut source)
        return noInstance("Cell", cell)  #121 (line in Coconut source)


else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('0 cell', {"cell": 'T.Any', "return": 'int'})  #107 (line in Coconut source)
    def visibleLength(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
        """
    visibleLength :: Cell a => a -> Int
    -- how many columns wide it is
    """  #107 (line in Coconut source)
        while True:  #107 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #107 (line in Coconut source)
            if not _coconut_match_check_0:  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cell" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cell")  #113 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_0  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_0 = True  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #113 (line in Coconut source)
                    if (defines)(cell, "__visibleLength__"):  #115 (line in Coconut source)

                        return _coconut_tail_call_of(method(cell, "__visibleLength__"))()  #116 (line in Coconut source)
                    else:  #115 (line in Coconut source)
                        _coconut_match_check_0 = False  #113 (line in Coconut source)

            if not _coconut_match_check_0:  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cell" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cell")  #117 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_1, str):  #117 (line in Coconut source)
                        _coconut_match_set_name_cell = _coconut_match_temp_1  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_0 = True  #117 (line in Coconut source)
                if _coconut_match_check_0:  #117 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #117 (line in Coconut source)

                    return len(cell)  #117 (line in Coconut source)

            if not _coconut_match_check_0:  #118 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
                if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #118 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #118 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_0 = True  #118 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #118 (line in Coconut source)
                            _coconut_match_check_0 = None  #118 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #118 (line in Coconut source)
                if _coconut_match_check_0:  #118 (line in Coconut source)

                    return 0  #118 (line in Coconut source)

            if not _coconut_match_check_0:  #119 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
                if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_0 = True  #119 (line in Coconut source)
                if _coconut_match_check_0:  #119 (line in Coconut source)
                    _coconut_match_check_0 = False  #119 (line in Coconut source)
                    if not _coconut_match_check_0:  #119 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #119 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #119 (line in Coconut source)
                                _coconut_match_set_name_cell = _coconut_match_temp_5[0]  #119 (line in Coconut source)
                                _coconut_match_check_0 = True  #119 (line in Coconut source)
                        if _coconut_match_check_0:  #119 (line in Coconut source)
                            cell = _coconut_match_set_name_cell  #119 (line in Coconut source)

                    if not _coconut_match_check_0:  #119 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4  #119 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #119 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #119 (line in Coconut source)
                                _coconut_match_set_name_cell = _coconut_match_temp_7[0]  #119 (line in Coconut source)
                                _coconut_match_check_0 = True  #119 (line in Coconut source)
                        if _coconut_match_check_0:  #119 (line in Coconut source)
                            cell = _coconut_match_set_name_cell  #119 (line in Coconut source)

                    if not _coconut_match_check_0:  #119 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_4  #119 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #119 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #119 (line in Coconut source)
                                _coconut_match_set_name_cell = _coconut_match_temp_9[0]  #119 (line in Coconut source)
                                _coconut_match_check_0 = True  #119 (line in Coconut source)
                        if _coconut_match_check_0:  #119 (line in Coconut source)
                            cell = _coconut_match_set_name_cell  #119 (line in Coconut source)

                if _coconut_match_check_0:  #119 (line in Coconut source)

                    try:  #119 (line in Coconut source)
                        _coconut_tre_check_0 = visibleLength is _coconut_recursive_func_0  #119 (line in Coconut source)
                    except _coconut.NameError:  #119 (line in Coconut source)
                        _coconut_tre_check_0 = False  #119 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #119 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (cell,), {}  #119 (line in Coconut source)
                        continue  #119 (line in Coconut source)
                    else:  #119 (line in Coconut source)
                        return _coconut_tail_call_of(visibleLength)(cell)  #119 (line in Coconut source)


            if not _coconut_match_check_0:  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cell" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cell")  #120 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_10, (int, float)):  #120 (line in Coconut source)
                        _coconut_match_set_name_cell = _coconut_match_temp_10  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_0 = True  #120 (line in Coconut source)
                if _coconut_match_check_0:  #120 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #120 (line in Coconut source)

                    return len(show(cell))  #120 (line in Coconut source)

            if not _coconut_match_check_0:  #121 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cell" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cell")  #121 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_11  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_0 = True  #121 (line in Coconut source)
                if _coconut_match_check_0:  #121 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #121 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Cell", cell)  #121 (line in Coconut source)



            if not _coconut_match_check_0:  #107 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def visibleLength', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #107 (line in Coconut source)
            return None  #107 (line in Coconut source)

    _coconut_recursive_func_0 = visibleLength  #107 (line in Coconut source)



if TYPE_CHECKING:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def measureAlignment(pred: _coconut.typing.Callable[[str], bool], cell: T.Any) -> AlignInfo:  #124 (line in Coconut source)
        """
    measureAlignment :: Cell a => (Char -> Bool) -> a -> AlignInfo
    """  #124 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_cell_4 = cell  #129 (line in Coconut source)
        if (defines)(_coconut_case_cell_4, "__measureAlignment__"):  #129 (line in Coconut source)
            return method(_coconut_case_cell_4, "__measureAlignment__")(pred)  #130 (line in Coconut source)
        if _coconut.isinstance(cell, str):  #131 (line in Coconut source)
            _coconut_case_cell_5 = _coconut_sentinel  #131 (line in Coconut source)
            return measure(len, pred, _coconut_case_cell_5)  #131 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #132 (line in Coconut source)
        if _coconut.is_instance(cell, _coconut_case_instance_1):  #132 (line in Coconut source)
            return AlignInfo(0, nothing)  #132 (line in Coconut source)
        if (_coconut.isinstance(cell, Just) or _coconut.isinstance(cell, Left) or _coconut.isinstance(cell, Right)):  #133 (line in Coconut source)
            _coconut_case_cell_6 = _coconut_sentinel  #133 (line in Coconut source)
            return measureAlignment(pred, _coconut_case_cell_6)  #133 (line in Coconut source)
        _coconut_case_item_1 = cell  #134 (line in Coconut source)
        if _coconut.bool():  #134 (line in Coconut source)
            _coconut_case_cell_7 = _coconut_sentinel  #134 (line in Coconut source)
            return measureAlignment(pred, show(_coconut_case_cell_7))  #134 (line in Coconut source)
        return noInstance("Cell", cell)  #135 (line in Coconut source)


else:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    @_coconut_match_params('0 pred, cell', {"pred": '_coconut.typing.Callable[[str], bool]', "cell": 'T.Any', "return": 'AlignInfo'})  #124 (line in Coconut source)
    def measureAlignment(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)
        """
    measureAlignment :: Cell a => (Char -> Bool) -> a -> AlignInfo
    """  #124 (line in Coconut source)
        while True:  #124 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #124 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #124 (line in Coconut source)
            if not _coconut_match_check_1:  #129 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("cell" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #129 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cell")  #129 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_12  #129 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_13  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_1 = True  #129 (line in Coconut source)
                if _coconut_match_check_1:  #129 (line in Coconut source)
                    pred = _coconut_match_set_name_pred  #129 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #129 (line in Coconut source)
                    if (defines)(cell, "__measureAlignment__"):  #129 (line in Coconut source)

                        return _coconut_tail_call_of(method(cell, "__measureAlignment__"))(pred)  #130 (line in Coconut source)
                    else:  #129 (line in Coconut source)
                        _coconut_match_check_1 = False  #129 (line in Coconut source)

            if not _coconut_match_check_1:  #131 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("cell" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #131 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cell")  #131 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_14  #131 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_15, str):  #131 (line in Coconut source)
                        _coconut_match_set_name_cell = _coconut_match_temp_15  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_1 = True  #131 (line in Coconut source)
                if _coconut_match_check_1:  #131 (line in Coconut source)
                    pred = _coconut_match_set_name_pred  #131 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #131 (line in Coconut source)

                    return _coconut_tail_call_of(measure)(len, pred, cell)  #131 (line in Coconut source)

            if not _coconut_match_check_1:  #132 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
                if _coconut_match_args_len == 2:  #132 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #132 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #132 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #132 (line in Coconut source)
                            if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                _coconut_match_check_1 = True  #132 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #132 (line in Coconut source)
                            _coconut_match_check_1 = None  #132 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_16, Nothing, 'Nothing', 0, ())  #132 (line in Coconut source)
                if _coconut_match_check_1:  #132 (line in Coconut source)

                    return AlignInfo(0, nothing)  #132 (line in Coconut source)

            if not _coconut_match_check_1:  #133 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_args[0]  #133 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_1 = True  #133 (line in Coconut source)
                if _coconut_match_check_1:  #133 (line in Coconut source)
                    _coconut_match_check_1 = False  #133 (line in Coconut source)
                    if not _coconut_match_check_1:  #133 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #133 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Just, 'Just', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #133 (line in Coconut source)
                                _coconut_match_set_name_cell = _coconut_match_temp_19[0]  #133 (line in Coconut source)
                                _coconut_match_check_1 = True  #133 (line in Coconut source)
                        if _coconut_match_check_1:  #133 (line in Coconut source)
                            cell = _coconut_match_set_name_cell  #133 (line in Coconut source)

                    if not _coconut_match_check_1:  #133 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_18  #133 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_20, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #133 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Left, 'Left', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #133 (line in Coconut source)
                                _coconut_match_set_name_cell = _coconut_match_temp_21[0]  #133 (line in Coconut source)
                                _coconut_match_check_1 = True  #133 (line in Coconut source)
                        if _coconut_match_check_1:  #133 (line in Coconut source)
                            cell = _coconut_match_set_name_cell  #133 (line in Coconut source)

                    if not _coconut_match_check_1:  #133 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_18  #133 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #133 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Right, 'Right', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #133 (line in Coconut source)
                                _coconut_match_set_name_cell = _coconut_match_temp_23[0]  #133 (line in Coconut source)
                                _coconut_match_check_1 = True  #133 (line in Coconut source)
                        if _coconut_match_check_1:  #133 (line in Coconut source)
                            cell = _coconut_match_set_name_cell  #133 (line in Coconut source)

                if _coconut_match_check_1:  #133 (line in Coconut source)
                    pred = _coconut_match_set_name_pred  #133 (line in Coconut source)

                    try:  #133 (line in Coconut source)
                        _coconut_tre_check_0 = measureAlignment is _coconut_recursive_func_1  #133 (line in Coconut source)
                    except _coconut.NameError:  #133 (line in Coconut source)
                        _coconut_tre_check_0 = False  #133 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #133 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (pred, cell,), {}  #133 (line in Coconut source)
                        continue  #133 (line in Coconut source)
                    else:  #133 (line in Coconut source)
                        return _coconut_tail_call_of(measureAlignment)(pred, cell)  #133 (line in Coconut source)


            if not _coconut_match_check_1:  #134 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("cell" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #134 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cell")  #134 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_24  #134 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_25, (int, float)):  #134 (line in Coconut source)
                        _coconut_match_set_name_cell = _coconut_match_temp_25  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_1 = True  #134 (line in Coconut source)
                if _coconut_match_check_1:  #134 (line in Coconut source)
                    pred = _coconut_match_set_name_pred  #134 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #134 (line in Coconut source)

                    try:  #134 (line in Coconut source)
                        _coconut_tre_check_0 = measureAlignment is _coconut_recursive_func_1  #134 (line in Coconut source)
                    except _coconut.NameError:  #134 (line in Coconut source)
                        _coconut_tre_check_0 = False  #134 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #134 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (pred, show(cell),), {}  #134 (line in Coconut source)
                        continue  #134 (line in Coconut source)
                    else:  #134 (line in Coconut source)
                        return _coconut_tail_call_of(measureAlignment)(pred, show(cell))  #134 (line in Coconut source)


            if not _coconut_match_check_1:  #135 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("cell" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cell")  #135 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_26  #135 (line in Coconut source)
                    if not _coconut_match_kwargs:  #135 (line in Coconut source)
                        _coconut_match_check_1 = True  #135 (line in Coconut source)
                if _coconut_match_check_1:  #135 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #135 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Cell", cell)  #135 (line in Coconut source)



            if not _coconut_match_check_1:  #124 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def measureAlignment', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #124 (line in Coconut source)
            return None  #124 (line in Coconut source)

    _coconut_recursive_func_1 = measureAlignment  #124 (line in Coconut source)



def measure(width: _coconut.typing.Callable[[str], int], pred: _coconut.typing.Callable[[str], bool], s: str) -> AlignInfo:  #138 (line in Coconut source)
    """measureAlignment of a string, given how to find how wide one is."""  #139 (line in Coconut source)
    i = next((i for i, c in enumerate(s) if pred(c)), None)  #140 (line in Coconut source)
    return (  #141 (line in Coconut source)
        AlignInfo(width(s), nothing)  #142 (line in Coconut source)
        if i is None  #143 (line in Coconut source)
        else AlignInfo(width(s[:i]), Just(width(s[i + 1:]))))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measure)  #138 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def buildCell(cell: T.Any) -> str:  #148 (line in Coconut source)
    """
    buildCell :: (Cell a, StringBuilder b) => a -> b
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(buildCellView)(CellView(cell, 0, 0))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildCell)  #148 (line in Coconut source)


if TYPE_CHECKING:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def buildCellView(view: CellView[T.Any]) -> str:  #155 (line in Coconut source)
        """
    buildCellView :: (Cell a, StringBuilder b) => CellView a -> b
    """  #155 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        _coconut_case_item_2 = view  #160 (line in Coconut source)
        if _coconut.bool():  #160 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, CellView)  #160 (line in Coconut source)
            _coconut_case_cell_8 = _coconut_case_item_2.baseCell  #160 (line in Coconut source)
            _coconut_case_l_0 = _coconut_case_item_2.leftAdjustment  #160 (line in Coconut source)
            _coconut_case_r_0 = _coconut_case_item_2.rightAdjustment  #160 (line in Coconut source)
            if (defines)(_coconut_case_cell_8, "__buildCell__"):  #160 (line in Coconut source)
                return method(_coconut_case_cell_8, "__buildCell__")(_coconut_case_l_0, _coconut_case_r_0)  #161 (line in Coconut source)
        if _coconut.isinstance(view, CellView) and _coconut.isinstance(view.baseCell, str) and _coconut.bool():  #162 (line in Coconut source)
            _coconut_case_cell_9 = _coconut_sentinel  #162 (line in Coconut source)
            _coconut_case_l_1 = view.leftAdjustment  #162 (line in Coconut source)
            _coconut_case_r_1 = view.rightAdjustment  #162 (line in Coconut source)
            return " " * _coconut_case_l_1 + _coconut_case_cell_9[max(0, -_coconut_case_l_1):max(0, len(_coconut_case_cell_9) + min(0, _coconut_case_r_1))] + " " * _coconut_case_r_1  #163 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #164 (line in Coconut source)
        if _coconut.isinstance(view, CellView) and _coconut.is_instance(view.baseCell, _coconut_case_instance_2) and _coconut.bool():  #164 (line in Coconut source)
            _coconut_case_l_2 = view.leftAdjustment  #164 (line in Coconut source)
            _coconut_case_r_2 = view.rightAdjustment  #164 (line in Coconut source)
            return " " * (_coconut_case_l_2 + _coconut_case_r_2)  #164 (line in Coconut source)
        if _coconut.isinstance(view, CellView) and (_coconut.isinstance(view.baseCell, Just) or _coconut.isinstance(view.baseCell, Left) or _coconut.isinstance(view.baseCell, Right)) and _coconut.bool():  #165 (line in Coconut source)
            _coconut_case_cell_10 = _coconut_sentinel  #165 (line in Coconut source)
            _coconut_case_l_3 = view.leftAdjustment  #165 (line in Coconut source)
            _coconut_case_r_3 = view.rightAdjustment  #165 (line in Coconut source)
            return buildCellView(CellView(_coconut_case_cell_10, _coconut_case_l_3, _coconut_case_r_3))  #166 (line in Coconut source)
        _coconut_case_item_3 = view  #167 (line in Coconut source)
        if _coconut.bool():  #167 (line in Coconut source)
            _coconut_case_cell_11 = _coconut_sentinel  #167 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, CellView)  #167 (line in Coconut source)
            _coconut_case_l_4 = _coconut_case_item_3.leftAdjustment  #167 (line in Coconut source)
            _coconut_case_r_4 = _coconut_case_item_3.rightAdjustment  #167 (line in Coconut source)
            return buildCellView(CellView(show(_coconut_case_cell_11), _coconut_case_l_4, _coconut_case_r_4))  #168 (line in Coconut source)
        if _coconut.isinstance(view, CellView):  #169 (line in Coconut source)
            _coconut_case_cell_12 = _coconut_sentinel  #169 (line in Coconut source)
            return noInstance("Cell", _coconut_case_cell_12)  #169 (line in Coconut source)


        # Fitting a cell into a column:


        raise _coconut.NotImplementedError  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('1 view', {"view": 'CellView[T.Any]', "return": 'str'})  #155 (line in Coconut source)
    def buildCellView(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """
    buildCellView :: (Cell a, StringBuilder b) => CellView a -> b
    """  #155 (line in Coconut source)
        while True:  #155 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #155 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
            if not _coconut_match_check_2:  #160 (line in Coconut source)
                if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #160 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, CellView):  #160 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is CellView and _coconut.len(_coconut_match_temp_27) == 3 else _coconut_match_data_fields(_coconut_match_temp_27, CellView, 'CellView', 3)  #160 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #160 (line in Coconut source)
                            _coconut_match_set_name_cell = _coconut_match_temp_28[0]  #160 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_28[1]  #160 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_28[2]  #160 (line in Coconut source)
                            if not _coconut_match_kwargs:  #160 (line in Coconut source)
                                _coconut_match_check_2 = True  #160 (line in Coconut source)
                if _coconut_match_check_2:  #160 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #160 (line in Coconut source)
                    l = _coconut_match_set_name_l  #160 (line in Coconut source)
                    r = _coconut_match_set_name_r  #160 (line in Coconut source)
                    if (defines)(cell, "__buildCell__"):  #160 (line in Coconut source)

                        return _coconut_tail_call_of(method(cell, "__buildCell__"))(l, r)  #161 (line in Coconut source)
                    else:  #160 (line in Coconut source)
                        _coconut_match_check_2 = False  #160 (line in Coconut source)

            if not _coconut_match_check_2:  #162 (line in Coconut source)
                if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #162 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, CellView):  #162 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is CellView and _coconut.len(_coconut_match_temp_29) == 3 else _coconut_match_data_fields(_coconut_match_temp_29, CellView, 'CellView', 3)  #162 (line in Coconut source)
                        if (_coconut_match_temp_30 is not None) and ((_coconut.isinstance)(_coconut_match_temp_30[0], str)):  #162 (line in Coconut source)
                            _coconut_match_set_name_cell = _coconut_match_temp_30[0]  #162 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_30[1]  #162 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_30[2]  #162 (line in Coconut source)
                            if not _coconut_match_kwargs:  #162 (line in Coconut source)
                                _coconut_match_check_2 = True  #162 (line in Coconut source)
                if _coconut_match_check_2:  #162 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #162 (line in Coconut source)
                    l = _coconut_match_set_name_l  #162 (line in Coconut source)
                    r = _coconut_match_set_name_r  #162 (line in Coconut source)

                    return " " * l + cell[max(0, -l):max(0, len(cell) + min(0, r))] + " " * r  #163 (line in Coconut source)

            if not _coconut_match_check_2:  #164 (line in Coconut source)
                if not TYPE_CHECKING:  #164 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], CellView)) if _coconut_match_args_len == 1 else False  #164 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #164 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_args[0]  #164 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_31, CellView)):  #164 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is CellView and _coconut.len(_coconut_match_temp_31) == 3 else _coconut_match_data_fields(_coconut_match_temp_31, CellView, 'CellView', 3)  #164 (line in Coconut source)
                            if _coconut_match_temp_32 is not None:  #164 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_temp_32[0]  #164 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_match_temp_32[1]  #164 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_32[2]  #164 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_33, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #164 (line in Coconut source)
                                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                                    if _coconut_match_temp_34 is not None:  #164 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                                            _coconut_match_check_2 = True  #164 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #164 (line in Coconut source)
                                        _coconut_match_check_2 = None  #164 (line in Coconut source)
                                        _coconut_match_left_out_2 = (_coconut_match_temp_33, Nothing, 'Nothing', 0, ())  #164 (line in Coconut source)
                    if _coconut_match_check_2:  #164 (line in Coconut source)
                        l = _coconut_match_set_name_l  #164 (line in Coconut source)
                        r = _coconut_match_set_name_r  #164 (line in Coconut source)

                        return " " * (l + r)  #164 (line in Coconut source)

            if not _coconut_match_check_2:  #165 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #165 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_args[0]  #165 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_35, CellView)):  #165 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is CellView and _coconut.len(_coconut_match_temp_35) == 3 else _coconut_match_data_fields(_coconut_match_temp_35, CellView, 'CellView', 3)  #165 (line in Coconut source)
                            if _coconut_match_temp_36 is not None:  #165 (line in Coconut source)
                                _coconut_match_temp_37 = _coconut_match_temp_36[0]  #165 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_match_temp_36[1]  #165 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_36[2]  #165 (line in Coconut source)
                                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                                    _coconut_match_check_2 = True  #165 (line in Coconut source)
                    if _coconut_match_check_2:  #165 (line in Coconut source)
                        _coconut_match_check_2 = False  #165 (line in Coconut source)
                        if not _coconut_match_check_2:  #165 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_37, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #165 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Just, 'Just', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                                if _coconut_match_temp_38 is not None:  #165 (line in Coconut source)
                                    _coconut_match_set_name_cell = _coconut_match_temp_38[0]  #165 (line in Coconut source)
                                    _coconut_match_check_2 = True  #165 (line in Coconut source)
                            if _coconut_match_check_2:  #165 (line in Coconut source)
                                cell = _coconut_match_set_name_cell  #165 (line in Coconut source)

                        if not _coconut_match_check_2:  #165 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_temp_37  #165 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_39, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #165 (line in Coconut source)
                                _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Left, 'Left', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                                if _coconut_match_temp_40 is not None:  #165 (line in Coconut source)
                                    _coconut_match_set_name_cell = _coconut_match_temp_40[0]  #165 (line in Coconut source)
                                    _coconut_match_check_2 = True  #165 (line in Coconut source)
                            if _coconut_match_check_2:  #165 (line in Coconut source)
                                cell = _coconut_match_set_name_cell  #165 (line in Coconut source)

                        if not _coconut_match_check_2:  #165 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_37  #165 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_41, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #165 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Right, 'Right', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                                if _coconut_match_temp_42 is not None:  #165 (line in Coconut source)
                                    _coconut_match_set_name_cell = _coconut_match_temp_42[0]  #165 (line in Coconut source)
                                    _coconut_match_check_2 = True  #165 (line in Coconut source)
                            if _coconut_match_check_2:  #165 (line in Coconut source)
                                cell = _coconut_match_set_name_cell  #165 (line in Coconut source)

                    if _coconut_match_check_2:  #165 (line in Coconut source)
                        l = _coconut_match_set_name_l  #165 (line in Coconut source)
                        r = _coconut_match_set_name_r  #165 (line in Coconut source)

                        try:  #166 (line in Coconut source)
                            _coconut_tre_check_0 = buildCellView is _coconut_recursive_func_2  #166 (line in Coconut source)
                        except _coconut.NameError:  #166 (line in Coconut source)
                            _coconut_tre_check_0 = False  #166 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #166 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (CellView(cell, l, r),), {}  #166 (line in Coconut source)
                            continue  #166 (line in Coconut source)
                        else:  #166 (line in Coconut source)
                            return _coconut_tail_call_of(buildCellView)(CellView(cell, l, r))  #166 (line in Coconut source)


            if not _coconut_match_check_2:  #167 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #167 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_args[0]  #167 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_43, CellView)):  #167 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is CellView and _coconut.len(_coconut_match_temp_43) == 3 else _coconut_match_data_fields(_coconut_match_temp_43, CellView, 'CellView', 3)  #167 (line in Coconut source)
                            if (_coconut_match_temp_44 is not None) and ((_coconut.isinstance)(_coconut_match_temp_44[0], (int, float))):  #167 (line in Coconut source)
                                _coconut_match_set_name_cell = _coconut_match_temp_44[0]  #167 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_match_temp_44[1]  #167 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_44[2]  #167 (line in Coconut source)
                                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                                    _coconut_match_check_2 = True  #167 (line in Coconut source)
                    if _coconut_match_check_2:  #167 (line in Coconut source)
                        cell = _coconut_match_set_name_cell  #167 (line in Coconut source)
                        l = _coconut_match_set_name_l  #167 (line in Coconut source)
                        r = _coconut_match_set_name_r  #167 (line in Coconut source)

                        try:  #168 (line in Coconut source)
                            _coconut_tre_check_0 = buildCellView is _coconut_recursive_func_2  #168 (line in Coconut source)
                        except _coconut.NameError:  #168 (line in Coconut source)
                            _coconut_tre_check_0 = False  #168 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #168 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (CellView(show(cell), l, r),), {}  #168 (line in Coconut source)
                            continue  #168 (line in Coconut source)
                        else:  #168 (line in Coconut source)
                            return _coconut_tail_call_of(buildCellView)(CellView(show(cell), l, r))  #168 (line in Coconut source)


            if not _coconut_match_check_2:  #169 (line in Coconut source)
                if _coconut_match_args_len == 1:  #169 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0]  #169 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, CellView):  #169 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is CellView and _coconut.len(_coconut_match_temp_45) == 3 else _coconut_match_data_fields(_coconut_match_temp_45, CellView, 'CellView', 3)  #169 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #169 (line in Coconut source)
                            _coconut_match_set_name_cell = _coconut_match_temp_46[0]  #169 (line in Coconut source)
                            if not _coconut_match_kwargs:  #169 (line in Coconut source)
                                _coconut_match_check_2 = True  #169 (line in Coconut source)
                if _coconut_match_check_2:  #169 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #169 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Cell", cell)  #169 (line in Coconut source)






            if not _coconut_match_check_2:  #155 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def buildCellView', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #155 (line in Coconut source)
            return None  #155 (line in Coconut source)

    _coconut_recursive_func_2 = buildCellView  #155 (line in Coconut source)



_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #175 (line in Coconut source)
if TYPE_CHECKING:  #175 (line in Coconut source)
    class _coconut_data_fields_CellMod(_coconut.typing.Tuple['_coconut_typevar_A_5', 'int', 'int', 'int', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #175 (line in Coconut source)
        __match_args__ = ('baseCellCM', 'leftAdjustmentCM', 'rightAdjustmentCM', 'leftCutMarkLenCM', 'rightCutMarkLenCM')  #175 (line in Coconut source)
        def __new__(cls,  #175 (line in Coconut source)
            baseCellCM: '_coconut_typevar_A_5',  #176 (line in Coconut source)
            leftAdjustmentCM: 'int',  #177 (line in Coconut source)
            rightAdjustmentCM: 'int',  #178 (line in Coconut source)
            leftCutMarkLenCM: 'int',  #179 (line in Coconut source)
            rightCutMarkLenCM: 'int'):  #180 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #175 (line in Coconut source)
        @_coconut.property  #175 (line in Coconut source)
        def baseCellCM(self) -> '_coconut_typevar_A_5':  #175 (line in Coconut source)
            raise _coconut.NotImplementedError()  #175 (line in Coconut source)
        @_coconut.property  #175 (line in Coconut source)
        def leftAdjustmentCM(self) -> 'int':  #175 (line in Coconut source)
            raise _coconut.NotImplementedError()  #175 (line in Coconut source)
        @_coconut.property  #175 (line in Coconut source)
        def rightAdjustmentCM(self) -> 'int':  #175 (line in Coconut source)
            raise _coconut.NotImplementedError()  #175 (line in Coconut source)
        @_coconut.property  #175 (line in Coconut source)
        def leftCutMarkLenCM(self) -> 'int':  #175 (line in Coconut source)
            raise _coconut.NotImplementedError()  #175 (line in Coconut source)
        @_coconut.property  #175 (line in Coconut source)
        def rightCutMarkLenCM(self) -> 'int':  #175 (line in Coconut source)
            raise _coconut.NotImplementedError()  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    class _coconut_data_fields_CellMod(_coconut.NamedTuple("CellMod", [("baseCellCM", '_coconut_typevar_A_5'), ("leftAdjustmentCM", 'int'), ("rightAdjustmentCM", 'int'), ("leftCutMarkLenCM", 'int'), ("rightCutMarkLenCM", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #175 (line in Coconut source)
        __slots__ = ()  #175 (line in Coconut source)
class CellMod(_coconut_data_fields_CellMod[_coconut_typevar_A_5], _coconut.typing.Generic[_coconut_typevar_A_5]):  #175 (line in Coconut source)
    """
    data CellMod a
    -- a cell with its sides adjusted, and how much of the marks that it's been
    --  cut there is to be seen
    """  #186 (line in Coconut source)


    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('baseCellCM', 'leftAdjustmentCM', 'rightAdjustmentCM', 'leftCutMarkLenCM', 'rightCutMarkLenCM')  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        baseCellCM: _coconut_typevar_A_5  #175 (line in Coconut source)
        leftAdjustmentCM: int  #175 (line in Coconut source)
        rightAdjustmentCM: int  #175 (line in Coconut source)
        leftCutMarkLenCM: int  #175 (line in Coconut source)
        rightCutMarkLenCM: int  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (baseCellCM, leftAdjustmentCM, rightAdjustmentCM, leftCutMarkLenCM, rightCutMarkLenCM,) = _coconut.data_field_getters(5)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    def __new__(cls,  #175 (line in Coconut source)
        baseCellCM: _coconut_typevar_A_5,  #176 (line in Coconut source)
        leftAdjustmentCM: int=0,  #177 (line in Coconut source)
        rightAdjustmentCM: int=0,  #178 (line in Coconut source)
        leftCutMarkLenCM: int=0,  #179 (line in Coconut source)
        rightCutMarkLenCM: int=0):  #180 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (baseCellCM, leftAdjustmentCM, rightAdjustmentCM, leftCutMarkLenCM, rightCutMarkLenCM))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #175 (line in Coconut source)
        _field_defaults = {"leftAdjustmentCM": __new__.__defaults__[0], "rightAdjustmentCM": __new__.__defaults__[1], "leftCutMarkLenCM": __new__.__defaults__[2], "rightCutMarkLenCM": __new__.__defaults__[3]}  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('baseCellCM', 'leftAdjustmentCM', 'rightAdjustmentCM', 'leftCutMarkLenCM', 'rightCutMarkLenCM'))  #175 (line in Coconut source)

def buildCellMod(mark: CutMark, mod: CellMod[T.Any]) -> str:  #189 (line in Coconut source)
    """
    buildCellMod :: (Cell c, StringBuilder s) => CutMark -> CellMod c -> s
    """  #192 (line in Coconut source)
    return (  #193 (line in Coconut source)
        mark.leftMark[:max(0, mod.leftCutMarkLenCM)]  #194 (line in Coconut source)
        + buildCellView(  #195 (line in Coconut source)
            CellView(mod.baseCellCM, mod.leftAdjustmentCM, mod.rightAdjustmentCM))  #196 (line in Coconut source)
        + mark.rightMark[max(0, len(mark.rightMark) - max(0, mod.rightCutMarkLenCM)):])  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildCellMod)  #189 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #206 (line in Coconut source)
def pad(position: Position, n: int, cell: _coconut_typevar_A_6) -> CellMod[_coconut_typevar_A_6]:  #202 (line in Coconut source)
    """
    pad :: Cell a => Position o -> Int -> a -> CellMod a
    -- a cell that's at least n wide
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(_pad)(position, n - visibleLength(cell), cell)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pad)  #202 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #210 (line in Coconut source)
    def _pad(position: Position, missing: int, cell: _coconut_typevar_A_7) -> CellMod[_coconut_typevar_A_7]:  #210 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #210 (line in Coconut source)
            if _coconut.isinstance(position, _coconut.unhandled_data_type(Start, 0)[0] or Start) or _coconut.isinstance(position, _coconut.unhandled_data_type(End, 0)[0] or End) or _coconut.isinstance(position, _coconut.unhandled_data_type(Center, 0)[0] or Center):  #210 (line in Coconut source)
                pass  #210 (line in Coconut source)
            else:  #210 (line in Coconut source)
                _coconut.match_must_be_total(position)  #210 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Start, 'Start', 0)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, End, 'End', 0)  # type: _coconut_matched_fields  #213 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Center, 'Center', 0)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Start, _coconut.typing.cast(Start, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #212 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_3):  #212 (line in Coconut source)
            return CellMod(cell, 0, max(0, missing))  #212 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(End, _coconut.typing.cast(End, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #213 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_4):  #213 (line in Coconut source)
            return CellMod(cell, max(0, missing), 0)  #213 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Center, _coconut.typing.cast(Center, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #214 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_5):  #214 (line in Coconut source)
            _coconut_where_l_0 = missing // 2  #215 (line in Coconut source)


            return CellMod(cell, _coconut_where_l_0, missing - _coconut_where_l_0)  #214 (line in Coconut source)

        raise _coconut.NotImplementedError  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    @_coconut_match_params('1 position, missing, cell', {"position": 'Position', "missing": 'int'})  #210 (line in Coconut source)
    def _pad(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #210 (line in Coconut source)
        if not _coconut_match_check_3:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("missing" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("cell" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("missing")  #212 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cell")  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Start if TYPE_CHECKING or _coconut_type(Start) is _coconut_type else _coconut_checkable(Start)):  #212 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_47, Start, 'Start', 0)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                    _coconut_match_set_name_missing = _coconut_match_temp_48  #212 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_49  #212 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_3 = True  #212 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #212 (line in Coconut source)
                        _coconut_match_check_3 = None  #212 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_47, Start, 'Start', 0, ())  #212 (line in Coconut source)
            if _coconut_match_check_3:  #212 (line in Coconut source)
                missing = _coconut_match_set_name_missing  #212 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #212 (line in Coconut source)

                return CellMod(cell, 0, max(0, missing))  #212 (line in Coconut source)

        if not _coconut_match_check_3:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("missing" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("cell" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("missing")  #213 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cell")  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, End if TYPE_CHECKING or _coconut_type(End) is _coconut_type else _coconut_checkable(End)):  #213 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_51, End, 'End', 0)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                    _coconut_match_set_name_missing = _coconut_match_temp_52  #213 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_53  #213 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_3 = True  #213 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #213 (line in Coconut source)
                        _coconut_match_check_3 = None  #213 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_51, End, 'End', 0, ())  #213 (line in Coconut source)
            if _coconut_match_check_3:  #213 (line in Coconut source)
                missing = _coconut_match_set_name_missing  #213 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #213 (line in Coconut source)

                return CellMod(cell, max(0, missing), 0)  #213 (line in Coconut source)

        if not _coconut_match_check_3:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("missing" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("cell" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #214 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("missing")  #214 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cell")  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Center if TYPE_CHECKING or _coconut_type(Center) is _coconut_type else _coconut_checkable(Center)):  #214 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_55, Center, 'Center', 0)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                    _coconut_match_set_name_missing = _coconut_match_temp_56  #214 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_57  #214 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_3 = True  #214 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_58 is None:  #214 (line in Coconut source)
                        _coconut_match_check_3 = None  #214 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_55, Center, 'Center', 0, ())  #214 (line in Coconut source)
            if _coconut_match_check_3:  #214 (line in Coconut source)
                missing = _coconut_match_set_name_missing  #214 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #214 (line in Coconut source)

                _coconut_where_l_0 = missing // 2  #215 (line in Coconut source)


                return CellMod(cell, _coconut_where_l_0, missing - _coconut_where_l_0)  #214 (line in Coconut source)


        if not _coconut_match_check_3:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pad[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #210 (line in Coconut source)




_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def trim(position: Position, mark: CutMark, n: int, cell: _coconut_typevar_A_8) -> CellMod[_coconut_typevar_A_8]:  #218 (line in Coconut source)
    """
    trim :: Cell a => Position o -> CutMark -> Int -> a -> CellMod a
    -- a cell that's at most n wide, by cutting off what's furthest from position
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(trimOrPadBetween)(position, mark, 0, n, cell)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trim)  #218 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #230 (line in Coconut source)
def trimOrPad(position: Position, mark: CutMark, n: int, cell: _coconut_typevar_A_9) -> CellMod[_coconut_typevar_A_9]:  #226 (line in Coconut source)
    """
    trimOrPad :: Cell a => Position o -> CutMark -> Int -> a -> CellMod a
    -- a cell that's exactly n wide
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(trimOrPadBetween)(position, mark, n, n, cell)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trimOrPad)  #226 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #234 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def trimOrPadBetween(  #234 (line in Coconut source)
    position: Position,  #235 (line in Coconut source)
    mark: CutMark,  #236 (line in Coconut source)
    low: int,  #237 (line in Coconut source)
    high: int,  #238 (line in Coconut source)
    cell:  #239 (line in Coconut source)
    _coconut_typevar_A_10) -> CellMod[_coconut_typevar_A_10]:  #240 (line in Coconut source)
    """
    trimOrPadBetween :: Cell a => Position o -> CutMark -> Int -> Int -> a -> CellMod a
    """  #243 (line in Coconut source)
    width = visibleLength(cell)  #244 (line in Coconut source)
    if width > high:  #249 (line in Coconut source)
        return _coconut_tail_call_of(_trim)(  #246 (line in Coconut source)
                position, len(mark.leftMark), len(mark.rightMark), high, width - high, cell)  #247 (line in Coconut source)
    if width < low:  #251 (line in Coconut source)
        return _coconut_tail_call_of(_pad)(position, low - width, cell)  #250 (line in Coconut source)
    return CellMod(cell)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trimOrPadBetween)  #234 (line in Coconut source)


if TYPE_CHECKING:  #256 (line in Coconut source)
    _coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #256 (line in Coconut source)
    def _trim(position: Position, l: int, r: int, n: int, surplus: int, cell: _coconut_typevar_A_11) -> CellMod[_coconut_typevar_A_11]:  #256 (line in Coconut source)
        """What's left of a cell that's surplus wider than n, given the lengths of the marks."""  #256 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #256 (line in Coconut source)
            if _coconut.isinstance(position, _coconut.unhandled_data_type(Start, 0)[0] or Start) or _coconut.isinstance(position, _coconut.unhandled_data_type(End, 0)[0] or End) or _coconut.isinstance(position, _coconut.unhandled_data_type(Center, 0)[0] or Center):  #256 (line in Coconut source)
                pass  #256 (line in Coconut source)
            else:  #256 (line in Coconut source)
                _coconut.match_must_be_total(position)  #256 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Start, 'Start', 0)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, End, 'End', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Center, 'Center', 0)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Center, 'Center', 0)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Center, 'Center', 0)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Start, _coconut.typing.cast(Start, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #259 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_6):  #259 (line in Coconut source)
            return CellMod(  #259 (line in Coconut source)
                cell, 0, -(surplus + r), 0, min(n, r))  #260 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(End, _coconut.typing.cast(End, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #262 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_7):  #262 (line in Coconut source)
            return CellMod(cell, -(l + surplus), 0, min(n, l), 0)  #262 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Center, _coconut.typing.cast(Center, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #263 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_8) and surplus == 1:  #263 (line in Coconut source)
            return CellMod(cell, -(1 + l), 0, n, 0)  #263 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Center, _coconut.typing.cast(Center, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #264 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_9):  #264 (line in Coconut source)
            if n >= l + r:  #264 (line in Coconut source)
                return CellMod(cell, -(l + surplus - surplus // 2), -(r + surplus // 2), l, r)  #265 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Center, _coconut.typing.cast(Center, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #266 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_10):  #266 (line in Coconut source)
            return CellMod(  #266 (line in Coconut source)
                cell, -(n + surplus), 0, *_marks(l, r, n))  #267 (line in Coconut source)


        raise _coconut.NotImplementedError  #256 (line in Coconut source)
else:  #256 (line in Coconut source)
    @_coconut_match_params('1 position, l, r, n, surplus, cell', {"position": 'Position', "l": 'int', "r": 'int', "n": 'int', "surplus": 'int'})  #256 (line in Coconut source)
    def _trim(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #256 (line in Coconut source)
        """What's left of a cell that's surplus wider than n, given the lengths of the marks."""  #256 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #256 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #256 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #256 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #256 (line in Coconut source)
        if not TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_match_temp_59 = _coconut_sentinel  #256 (line in Coconut source)
        if not _coconut_match_check_4:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 2) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("surplus" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("cell" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #259 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("r")  #259 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("n")  #259 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("surplus")  #259 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("cell")  #259 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Start if TYPE_CHECKING or _coconut_type(Start) is _coconut_type else _coconut_checkable(Start)):  #259 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_60, Start, 'Start', 0)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_61  #259 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_62  #259 (line in Coconut source)
                    _coconut_match_set_name_surplus = _coconut_match_temp_63  #259 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_64  #259 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_4 = True  #259 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_65 is None:  #259 (line in Coconut source)
                        _coconut_match_check_4 = None  #259 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_60, Start, 'Start', 0, ())  #259 (line in Coconut source)
            if _coconut_match_check_4:  #259 (line in Coconut source)
                r = _coconut_match_set_name_r  #259 (line in Coconut source)
                n = _coconut_match_set_name_n  #259 (line in Coconut source)
                surplus = _coconut_match_set_name_surplus  #259 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #259 (line in Coconut source)

                return CellMod(  #259 (line in Coconut source)
                    cell, 0, -(surplus + r), 0, min(n, r))  #260 (line in Coconut source)

        if not _coconut_match_check_4:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #262 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 6) and ("l" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("surplus" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("cell" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #262 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_args[1]  #262 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("n")  #262 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("surplus")  #262 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("cell")  #262 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, End if TYPE_CHECKING or _coconut_type(End) is _coconut_type else _coconut_checkable(End)):  #262 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_66, End, 'End', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_67  #262 (line in Coconut source)
                    _coconut_match_set_name_surplus = _coconut_match_temp_68  #262 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_69  #262 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #262 (line in Coconut source)
                        if not _coconut_match_kwargs:  #262 (line in Coconut source)
                            _coconut_match_check_4 = True  #262 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_70 is None:  #262 (line in Coconut source)
                        _coconut_match_check_4 = None  #262 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_66, End, 'End', 0, ())  #262 (line in Coconut source)
            if _coconut_match_check_4:  #262 (line in Coconut source)
                l = _coconut_match_set_name_l  #262 (line in Coconut source)
                n = _coconut_match_set_name_n  #262 (line in Coconut source)
                surplus = _coconut_match_set_name_surplus  #262 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #262 (line in Coconut source)

                return CellMod(cell, -(l + surplus), 0, min(n, l), 0)  #262 (line in Coconut source)

        if not _coconut_match_check_4:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #263 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("l" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("cell" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                if _coconut_match_args[4] == 1:  #263 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[0]  #263 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_args[1]  #263 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[3]  #263 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("cell")  #263 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Center if TYPE_CHECKING or _coconut_type(Center) is _coconut_type else _coconut_checkable(Center)):  #263 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_71, Center, 'Center', 0)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                        _coconut_match_set_name_cell = _coconut_match_temp_72  #263 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #263 (line in Coconut source)
                            if not _coconut_match_kwargs:  #263 (line in Coconut source)
                                _coconut_match_check_4 = True  #263 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #263 (line in Coconut source)
                            _coconut_match_check_4 = None  #263 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_71, Center, 'Center', 0, ())  #263 (line in Coconut source)
            if _coconut_match_check_4:  #263 (line in Coconut source)
                l = _coconut_match_set_name_l  #263 (line in Coconut source)
                n = _coconut_match_set_name_n  #263 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #263 (line in Coconut source)

                return CellMod(cell, -(1 + l), 0, n, 0)  #263 (line in Coconut source)

        if not _coconut_match_check_4:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("surplus" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("cell" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0]  #264 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("l")  #264 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("r")  #264 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("n")  #264 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("surplus")  #264 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("cell")  #264 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_59 is _coconut_match_temp_73 or _coconut.isinstance(_coconut_match_temp_73, Center if TYPE_CHECKING or _coconut_type(Center) is _coconut_type else _coconut_checkable(Center))):  #264 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_73, Center, 'Center', 0) if TYPE_CHECKING or _coconut_match_temp_59 is not _coconut_match_temp_73 else _coconut_match_temp_73  # type: _coconut_matched_fields  #264 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_74  #264 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_75  #264 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_76  #264 (line in Coconut source)
                    _coconut_match_set_name_surplus = _coconut_match_temp_77  #264 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_78  #264 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_4 = True  #264 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_79 is None:  #264 (line in Coconut source)
                        _coconut_match_check_4 = None  #264 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_73, Center, 'Center', 0, ())  #264 (line in Coconut source)
            if _coconut_match_check_4:  #264 (line in Coconut source)
                l = _coconut_match_set_name_l  #264 (line in Coconut source)
                r = _coconut_match_set_name_r  #264 (line in Coconut source)
                n = _coconut_match_set_name_n  #264 (line in Coconut source)
                surplus = _coconut_match_set_name_surplus  #264 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #264 (line in Coconut source)
                if n >= l + r:  #264 (line in Coconut source)

                    return CellMod(cell, -(l + surplus - surplus // 2), -(r + surplus // 2), l, r)  #265 (line in Coconut source)
                else:  #264 (line in Coconut source)
                    _coconut_match_check_4 = False  #264 (line in Coconut source)

        if not _coconut_match_check_4:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #266 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("surplus" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("cell" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0]  #266 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("l")  #266 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("r")  #266 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("n")  #266 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("surplus")  #266 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("cell")  #266 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_59 is _coconut_match_temp_80 or _coconut.isinstance(_coconut_match_temp_80, Center if TYPE_CHECKING or _coconut_type(Center) is _coconut_type else _coconut_checkable(Center))):  #266 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_fields(_coconut_match_temp_80, Center, 'Center', 0) if TYPE_CHECKING or _coconut_match_temp_59 is not _coconut_match_temp_80 else _coconut_match_temp_80  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_81  #266 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_82  #266 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_83  #266 (line in Coconut source)
                    _coconut_match_set_name_surplus = _coconut_match_temp_84  #266 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_85  #266 (line in Coconut source)
                    if _coconut_match_temp_86 is not None:  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_4 = True  #266 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_86 is None:  #266 (line in Coconut source)
                        _coconut_match_check_4 = None  #266 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_80, Center, 'Center', 0, ())  #266 (line in Coconut source)
            if _coconut_match_check_4:  #266 (line in Coconut source)
                l = _coconut_match_set_name_l  #266 (line in Coconut source)
                r = _coconut_match_set_name_r  #266 (line in Coconut source)
                n = _coconut_match_set_name_n  #266 (line in Coconut source)
                surplus = _coconut_match_set_name_surplus  #266 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #266 (line in Coconut source)

                return CellMod(  #266 (line in Coconut source)
                    cell, -(n + surplus), 0, *_marks(l, r, n))  #267 (line in Coconut source)



        if not _coconut_match_check_4:  #256 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _trim[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #256 (line in Coconut source)




def _marks(l: int, r: int, n: int) -> (_coconut.typing.Tuple[int, int]):  #271 (line in Coconut source)
    """How much of the marks on both sides fits into n (all of it, where Haskell can leave a gap)."""  #272 (line in Coconut source)
    _coconut_where_right_part_0 = min(r, max(n - n // 2, n - l))  #274 (line in Coconut source)


    return (min(l, n - _coconut_where_right_part_0), _coconut_where_right_part_0)  #273 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marks)  #271 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #277 (line in Coconut source)

def align(occ: OccSpec, info: AlignInfo, cell: _coconut_typevar_A_12) -> CellMod[_coconut_typevar_A_12]:  #277 (line in Coconut source)
    """
    align :: Cell a => OccSpec -> AlignInfo -> a -> CellMod a
    -- a cell lined up with others, given how much they have on both sides
    """  #281 (line in Coconut source)
    _coconut_where_own_0 = measureAlignment(occ.predicate, cell)  #285 (line in Coconut source)


    return CellMod(  #282 (line in Coconut source)
        cell, max(0, info.before - _coconut_where_own_0.before), max(0, _rest(info) - _rest(_coconut_where_own_0)))  #283 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(align)  #277 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #288 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def alignFixed(  #288 (line in Coconut source)
    position: Position,  #289 (line in Coconut source)
    mark: CutMark,  #290 (line in Coconut source)
    n: int,  #291 (line in Coconut source)
    occ: OccSpec,  #292 (line in Coconut source)
    info: AlignInfo,  #293 (line in Coconut source)
    cell:  #294 (line in Coconut source)
    _coconut_typevar_A_13) -> CellMod[_coconut_typevar_A_13]:  #295 (line in Coconut source)
    """
    alignFixed :: Cell a => Position o -> CutMark -> Int -> OccSpec -> AlignInfo -> a -> CellMod a
    -- align, in the n columns at position of what they all take up
    """  #299 (line in Coconut source)
    if (isinstance)(info.after, Nothing):  #300 (line in Coconut source)
        return _coconut_tail_call_of(trimOrPad)(position, mark, n, cell)  #301 (line in Coconut source)
    start = _view_start(position, widthAI(info) - n)  #302 (line in Coconut source)
    own = measureAlignment(occ.predicate, cell)  #303 (line in Coconut source)
    cell_start = info.before - own.before  #304 (line in Coconut source)
    cell_end = cell_start + widthAI(own)  #305 (line in Coconut source)
    return _coconut_tail_call_of(_fitted)(  #306 (line in Coconut source)
        len(mark.leftMark),  #307 (line in Coconut source)
        len(mark.rightMark),  #308 (line in Coconut source)
        n,  #309 (line in Coconut source)
        start,  #310 (line in Coconut source)
        start + n,  #311 (line in Coconut source)
        cell_start,  #312 (line in Coconut source)
        cell_end,  #313 (line in Coconut source)
        cell)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignFixed)  #288 (line in Coconut source)


if TYPE_CHECKING:  #318 (line in Coconut source)
    def _view_start(position: Position, surplus: int) -> int:  #318 (line in Coconut source)
        """Where the columns that can be seen start, given how many can't."""  #318 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #318 (line in Coconut source)
            if _coconut.isinstance(position, _coconut.unhandled_data_type(Start, 0)[0] or Start) or _coconut.isinstance(position, _coconut.unhandled_data_type(End, 0)[0] or End) or _coconut.isinstance(position, _coconut.unhandled_data_type(Center, 0)[0] or Center):  #318 (line in Coconut source)
                pass  #318 (line in Coconut source)
            else:  #318 (line in Coconut source)
                _coconut.match_must_be_total(position)  #318 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Start, 'Start', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, End, 'End', 0)  # type: _coconut_matched_fields  #322 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Center, 'Center', 0)  # type: _coconut_matched_fields  #323 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Start, _coconut.typing.cast(Start, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #321 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_11):  #321 (line in Coconut source)
            return 0  #321 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(End, _coconut.typing.cast(End, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #322 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_12):  #322 (line in Coconut source)
            return surplus  #322 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(Center, _coconut.typing.cast(Center, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #323 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_13):  #323 (line in Coconut source)
            return surplus - surplus // 2  #323 (line in Coconut source)


        raise _coconut.NotImplementedError  #318 (line in Coconut source)
else:  #318 (line in Coconut source)
    @_coconut_match_params('1 position, surplus', {"position": 'Position', "surplus": 'int', "return": 'int'})  #318 (line in Coconut source)
    def _view_start(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #318 (line in Coconut source)
        """Where the columns that can be seen start, given how many can't."""  #318 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #318 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #318 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #318 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #318 (line in Coconut source)
        if not _coconut_match_check_5:  #321 (line in Coconut source)
            if _coconut_match_args_len == 2:  #321 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0]  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_87, Start if TYPE_CHECKING or _coconut_type(Start) is _coconut_type else _coconut_checkable(Start)):  #321 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_fields(_coconut_match_temp_87, Start, 'Start', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                    if _coconut_match_temp_88 is not None:  #321 (line in Coconut source)
                        if not _coconut_match_kwargs:  #321 (line in Coconut source)
                            _coconut_match_check_5 = True  #321 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_88 is None:  #321 (line in Coconut source)
                        _coconut_match_check_5 = None  #321 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_87, Start, 'Start', 0, ())  #321 (line in Coconut source)
            if _coconut_match_check_5:  #321 (line in Coconut source)

                return 0  #321 (line in Coconut source)

        if not _coconut_match_check_5:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #322 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("surplus" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0]  #322 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("surplus")  #322 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_89, End if TYPE_CHECKING or _coconut_type(End) is _coconut_type else _coconut_checkable(End)):  #322 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_89, End, 'End', 0)  # type: _coconut_matched_fields  #322 (line in Coconut source)
                    _coconut_match_set_name_surplus = _coconut_match_temp_90  #322 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #322 (line in Coconut source)
                        if not _coconut_match_kwargs:  #322 (line in Coconut source)
                            _coconut_match_check_5 = True  #322 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_91 is None:  #322 (line in Coconut source)
                        _coconut_match_check_5 = None  #322 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_89, End, 'End', 0, ())  #322 (line in Coconut source)
            if _coconut_match_check_5:  #322 (line in Coconut source)
                surplus = _coconut_match_set_name_surplus  #322 (line in Coconut source)

                return surplus  #322 (line in Coconut source)

        if not _coconut_match_check_5:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #323 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("surplus" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0]  #323 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("surplus")  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_92, Center if TYPE_CHECKING or _coconut_type(Center) is _coconut_type else _coconut_checkable(Center)):  #323 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_fields(_coconut_match_temp_92, Center, 'Center', 0)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                    _coconut_match_set_name_surplus = _coconut_match_temp_93  #323 (line in Coconut source)
                    if _coconut_match_temp_94 is not None:  #323 (line in Coconut source)
                        if not _coconut_match_kwargs:  #323 (line in Coconut source)
                            _coconut_match_check_5 = True  #323 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_94 is None:  #323 (line in Coconut source)
                        _coconut_match_check_5 = None  #323 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_92, Center, 'Center', 0, ())  #323 (line in Coconut source)
            if _coconut_match_check_5:  #323 (line in Coconut source)
                surplus = _coconut_match_set_name_surplus  #323 (line in Coconut source)

                return surplus - surplus // 2  #323 (line in Coconut source)



        if not _coconut_match_check_5:  #318 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _view_start', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #318 (line in Coconut source)




_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #326 (line in Coconut source)

def _fitted(  #326 (line in Coconut source)
    l: int,  #327 (line in Coconut source)
    r: int,  #328 (line in Coconut source)
    n: int,  #329 (line in Coconut source)
    start: int,  #330 (line in Coconut source)
    end: int,  #331 (line in Coconut source)
    cell_start: int,  #332 (line in Coconut source)
    cell_end: int,  #333 (line in Coconut source)
    cell:  #334 (line in Coconut source)
    _coconut_typevar_A_14) -> CellMod[_coconut_typevar_A_14]:  #335 (line in Coconut source)
    """
    What there is of a cell in the n columns from start to end, given where it
    is and the lengths of the marks.
    """  #339 (line in Coconut source)
    width = cell_end - cell_start  #340 (line in Coconut source)
    if end <= cell_start:  #341 (line in Coconut source)
        return CellMod(cell, max(0, n - r), -width, 0, min(n, r))  #342 (line in Coconut source)
    if cell_end <= start:  #343 (line in Coconut source)
        return CellMod(cell, -width, max(0, n - l), min(n, l), 0)  #344 (line in Coconut source)
    # (how much space there is on each side, or, if it's negative, how much has to go)
    before, after = cell_start - start, end - cell_end  #346 (line in Coconut source)
    if before < 0 and after < 0:  #347 (line in Coconut source)
        return CellMod(cell, before - l, after - r, *_marks(l, r, n))  #348 (line in Coconut source)
    if before < 0:  #349 (line in Coconut source)
        return CellMod(cell, before - l, after + min(0, width + before - l), n, 0)  #350 (line in Coconut source)
    if after < 0:  #351 (line in Coconut source)
        return CellMod(cell, before + min(0, width + after - r), after - r, 0, n)  #352 (line in Coconut source)
    return CellMod(cell, before, after)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fitted)  #326 (line in Coconut source)


__all__ = [  #356 (line in Coconut source)
    "AlignInfo",  #357 (line in Coconut source)
    "widthAI",  #358 (line in Coconut source)
    "CellView",  #359 (line in Coconut source)
    "adjustCell",  #360 (line in Coconut source)
    "dropLeft",  #361 (line in Coconut source)
    "dropRight",  #362 (line in Coconut source)
    "dropBoth",  #363 (line in Coconut source)
    "visibleLength",  #364 (line in Coconut source)
    "measureAlignment",  #365 (line in Coconut source)
    "measure",  #366 (line in Coconut source)
    "buildCell",  #367 (line in Coconut source)
    "buildCellView",  #368 (line in Coconut source)
    "CellMod",  #369 (line in Coconut source)
    "buildCellMod",  #370 (line in Coconut source)
    "pad",  #371 (line in Coconut source)
    "trim",  #372 (line in Coconut source)
    "trimOrPad",  #373 (line in Coconut source)
    "trimOrPadBetween",  #374 (line in Coconut source)
    "align",  #375 (line in Coconut source)
    "alignFixed"]  #376 (line in Coconut source)
