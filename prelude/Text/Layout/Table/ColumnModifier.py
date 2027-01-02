#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6fb5c54b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/Layout/Table/ColumnModifier.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Layout.Table.ColumnModifier (from the table-layout package's internals):
how to change the cells of a column so that they're all as wide as each other.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.Data.List import transpose  #9 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import AlignInfo  #10 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import align  #10 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import alignFixed  #10 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import buildCellMod  #10 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import measureAlignment  #10 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import pad  #10 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import trimOrPad  #10 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import visibleLength  #10 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import widthAI  #10 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import Center  #21 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import Col  #21 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import ColSpec  #21 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import CutMark  #21 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import End  #21 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import HeaderColSpec  #21 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import OccSpec  #21 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import Position  #21 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import Row  #21 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import Start  #21 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import widthWhenFixed  #21 (line in Coconut source)


class _coconut_union_ColModInfo(_coconut.union_base):  #36 (line in Coconut source)
    """
    data ColModInfo
        = FillAligned OccSpec AlignInfo | FillTo Int | FitTo Int (Maybe (OccSpec, AlignInfo))
    -- how wide a column is, and what its cells are lined up by
    """  #41 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FillAligned], _coconut.typing.Type[FillTo], _coconut.typing.Type[FitTo]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ColModInfo]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('FillAligned', 'FillTo', 'FitTo')  #36 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ColModInfo = _coconut.class_named(_coconut_py_str('ColModInfo'))(_coconut_union_ColModInfo)  #36 (line in Coconut source)
class FillAligned(_coconut_union_ColModInfo, _coconut.NamedTuple("FillAligned", [("occ", 'OccSpec'), ("info", 'AlignInfo')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('occ', 'info')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        occ: OccSpec  #42 (line in Coconut source)
        info: AlignInfo  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (occ, info,) = _coconut.data_field_getters(2)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('occ', 'info'))  #42 (line in Coconut source)
class FillTo(_coconut_union_ColModInfo, _coconut.NamedTuple("FillTo", [("n", 'int')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('n',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        n: int  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #43 (line in Coconut source)
class FitTo(_coconut_union_ColModInfo, _coconut.NamedTuple("FitTo", [("n", 'int'), ("lined_up", '_coconut.typing.Optional[(_coconut.typing.Tuple[OccSpec, AlignInfo])]')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('n', 'lined_up')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        n: int  #44 (line in Coconut source)
        lined_up: _coconut.typing.Optional[(_coconut.typing.Tuple[OccSpec, AlignInfo])]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n, lined_up,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n', 'lined_up'))  #44 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    ColModInfo: _coconut.typing.TypeAlias = FillAligned | FillTo | FitTo  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_ColModInfo.__union_variants__ = (FillAligned, FillTo, FitTo)  #36 (line in Coconut source)
    _coconut_union_ColModInfo.__union__ = _coconut_union_ColModInfo  #36 (line in Coconut source)
    ColModInfo = _coconut_union_ColModInfo  #36 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def widthCMI(cmi: ColModInfo) -> int:  #47 (line in Coconut source)
        """
    widthCMI :: ColModInfo -> Int
    """  #47 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #47 (line in Coconut source)
            if _coconut.isinstance(cmi, FillAligned) or _coconut.isinstance(cmi, FillTo) or _coconut.isinstance(cmi, FitTo):  #47 (line in Coconut source)
                pass  #47 (line in Coconut source)
            else:  #47 (line in Coconut source)
                _coconut.match_must_be_total(cmi)  #47 (line in Coconut source)
        if _coconut.isinstance(cmi, FillAligned):  #52 (line in Coconut source)
            info = cmi.info  #52 (line in Coconut source)
            return widthAI(info)  #52 (line in Coconut source)
        if (_coconut.isinstance(cmi, FillTo) or _coconut.isinstance(cmi, FitTo)):  #53 (line in Coconut source)
            n = _coconut_sentinel  #53 (line in Coconut source)
            return n  #53 (line in Coconut source)


        raise _coconut.NotImplementedError  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    @_coconut_match_params('1 cmi', {"cmi": 'ColModInfo', "return": 'int'})  #47 (line in Coconut source)
    def widthCMI(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)
        """
    widthCMI :: ColModInfo -> Int
    """  #47 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FillAligned):  #52 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is FillAligned and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, FillAligned, 'FillAligned', 2)  #52 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_info = _coconut_match_temp_1[1]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                info = _coconut_match_set_name_info  #52 (line in Coconut source)

                return _coconut_tail_call_of(widthAI)(info)  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                _coconut_match_check_0 = False  #53 (line in Coconut source)
                if not _coconut_match_check_0:  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, FillTo):  #53 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is FillTo and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, FillTo, 'FillTo', 1)  #53 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #53 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_3[0]  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
                    if _coconut_match_check_0:  #53 (line in Coconut source)
                        n = _coconut_match_set_name_n  #53 (line in Coconut source)

                if not _coconut_match_check_0:  #53 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, FitTo):  #53 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is FitTo and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, FitTo, 'FitTo', 2)  #53 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #53 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_5[0]  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
                    if _coconut_match_check_0:  #53 (line in Coconut source)
                        n = _coconut_match_set_name_n  #53 (line in Coconut source)

            if _coconut_match_check_0:  #53 (line in Coconut source)

                return n  #53 (line in Coconut source)



        if _coconut_match_check_0 is False:  #47 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def widthCMI', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)




if TYPE_CHECKING:  #56 (line in Coconut source)
    def unalignedCMI(cmi: ColModInfo) -> ColModInfo:  #56 (line in Coconut source)
        """
    unalignedCMI :: ColModInfo -> ColModInfo
    -- as wide, but without lining anything up
    """  #56 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #56 (line in Coconut source)
            if _coconut.isinstance(cmi, FillAligned) or _coconut.isinstance(cmi, FillTo) or _coconut.isinstance(cmi, FitTo):  #56 (line in Coconut source)
                pass  #56 (line in Coconut source)
            else:  #56 (line in Coconut source)
                _coconut.match_must_be_total(cmi)  #56 (line in Coconut source)
        if _coconut.isinstance(cmi, FillAligned):  #62 (line in Coconut source)
            info = cmi.info  #62 (line in Coconut source)
            return FillTo(widthAI(info))  #62 (line in Coconut source)
        if _coconut.isinstance(cmi, FillTo):  #63 (line in Coconut source)
            _coconut_case_cmi_0 = cmi  #63 (line in Coconut source)
            return _coconut_case_cmi_0  #63 (line in Coconut source)
        if _coconut.isinstance(cmi, FitTo):  #64 (line in Coconut source)
            n = cmi.n  #64 (line in Coconut source)
            return FitTo(n, None)  #64 (line in Coconut source)


        raise _coconut.NotImplementedError  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    @_coconut_match_params('0 cmi', {"cmi": 'ColModInfo', "return": 'ColModInfo'})  #56 (line in Coconut source)
    def unalignedCMI(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        """
    unalignedCMI :: ColModInfo -> ColModInfo
    -- as wide, but without lining anything up
    """  #56 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #56 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #56 (line in Coconut source)
        if not _coconut_match_check_1:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, FillAligned):  #62 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is FillAligned and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, FillAligned, 'FillAligned', 2)  #62 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_info = _coconut_match_temp_7[1]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                info = _coconut_match_set_name_info  #62 (line in Coconut source)

                return FillTo(widthAI(info))  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cmi" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cmi")  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, FillTo):  #63 (line in Coconut source)
                    _coconut_match_set_name_cmi = _coconut_match_temp_8  #63 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is FillTo and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, FillTo, 'FillTo', 1)  #63 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                cmi = _coconut_match_set_name_cmi  #63 (line in Coconut source)

                return cmi  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, FitTo):  #64 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is FitTo and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, FitTo, 'FitTo', 2)  #64 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_11[0]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                n = _coconut_match_set_name_n  #64 (line in Coconut source)

                return FitTo(n, None)  #64 (line in Coconut source)



        if _coconut_match_check_1 is False:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unalignedCMI', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)




if TYPE_CHECKING:  #67 (line in Coconut source)
    def ensureWidthCMI(n: int, position: Position, cmi: ColModInfo) -> ColModInfo:  #67 (line in Coconut source)
        """
    ensureWidthCMI :: Int -> Position H -> ColModInfo -> ColModInfo
    -- at least n wide, unless its width is fixed. (Haskell loses where the
    --  character is that a column in the center is lined up by)
    """  #67 (line in Coconut source)

        if _coconut.isinstance(cmi, FillAligned):  #74 (line in Coconut source)
            occ = cmi.occ  #74 (line in Coconut source)
            info = cmi.info  #74 (line in Coconut source)
            if n > widthAI(info):  #74 (line in Coconut source)
                return FillAligned(occ, _widened(position, n - widthAI(info), info))  #75 (line in Coconut source)
        if _coconut.isinstance(cmi, FillTo):  #76 (line in Coconut source)
            m = cmi.n  #76 (line in Coconut source)
            return FillTo(max(n, m))  #76 (line in Coconut source)
        return cmi  #77 (line in Coconut source)


else:  #67 (line in Coconut source)
    @_coconut_match_params('0 n, position, cmi', {"n": 'int', "position": 'Position', "cmi": 'ColModInfo', "return": 'ColModInfo'})  #67 (line in Coconut source)
    def ensureWidthCMI(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """
    ensureWidthCMI :: Int -> Position H -> ColModInfo -> ColModInfo
    -- at least n wide, unless its width is fixed. (Haskell loses where the
    --  character is that a column in the center is lined up by)
    """  #67 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        if not _coconut_match_check_2:  #74 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("position" not in _coconut_match_kwargs):  #74 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_set_name_position = _coconut_match_args[1]  #74 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, FillAligned):  #74 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is FillAligned and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, FillAligned, 'FillAligned', 2)  #74 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_occ = _coconut_match_temp_13[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_info = _coconut_match_temp_13[1]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_2 = True  #74 (line in Coconut source)
            if _coconut_match_check_2:  #74 (line in Coconut source)
                n = _coconut_match_set_name_n  #74 (line in Coconut source)
                position = _coconut_match_set_name_position  #74 (line in Coconut source)
                occ = _coconut_match_set_name_occ  #74 (line in Coconut source)
                info = _coconut_match_set_name_info  #74 (line in Coconut source)
                if n > widthAI(info):  #74 (line in Coconut source)

                    return FillAligned(occ, _widened(position, n - widthAI(info), info))  #75 (line in Coconut source)
                else:  #74 (line in Coconut source)
                    _coconut_match_check_2 = False  #74 (line in Coconut source)

        if not _coconut_match_check_2:  #76 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs):  #76 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, FillTo):  #76 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is FillTo and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, FillTo, 'FillTo', 1)  #76 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_15[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_2 = True  #76 (line in Coconut source)
            if _coconut_match_check_2:  #76 (line in Coconut source)
                n = _coconut_match_set_name_n  #76 (line in Coconut source)
                m = _coconut_match_set_name_m  #76 (line in Coconut source)

                return FillTo(max(n, m))  #76 (line in Coconut source)

        if not _coconut_match_check_2:  #77 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("cmi" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cmi")  #77 (line in Coconut source)
                _coconut_match_set_name_cmi = _coconut_match_temp_16  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_2 = True  #77 (line in Coconut source)
            if _coconut_match_check_2:  #77 (line in Coconut source)
                cmi = _coconut_match_set_name_cmi  #77 (line in Coconut source)

                return cmi  #77 (line in Coconut source)



        if _coconut_match_check_2 is False:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ensureWidthCMI', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)




if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def _widened(position: Position, n: int, info: AlignInfo) -> AlignInfo:  #80 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #80 (line in Coconut source)
            if _coconut.isinstance(position, _coconut.unhandled_data_type(End, 0)[0] or End) and (_coconut.isinstance(position, _coconut.unhandled_data_type(Start, 0)[0] or Start) or _coconut.isinstance(position, _coconut.unhandled_data_type(Center, 0)[0] or Center)) or _coconut.isinstance(position, _coconut.unhandled_data_type(Start, 0)[0] or Start) and _coconut.isinstance(position, _coconut.unhandled_data_type(Center, 0)[0] or Center):  #80 (line in Coconut source)
                pass  #80 (line in Coconut source)
            elif _coconut.isinstance(position, _coconut.unhandled_data_type(End, 0)[0] or End):  #80 (line in Coconut source)
                _coconut.match_unhandled(position)  #80 (line in Coconut source)
                if _coconut.isinstance(info, _coconut.unhandled_data_type(AlignInfo, 2)[0] or AlignInfo):  #80 (line in Coconut source)
                    pass  #80 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut.match_must_be_total(info)  #80 (line in Coconut source)
            elif _coconut.isinstance(position, _coconut.unhandled_data_type(Start, 0)[0] or Start):  #80 (line in Coconut source)
                _coconut.match_unhandled(position)  #80 (line in Coconut source)
                if _coconut.isinstance(info, _coconut.unhandled_data_type(AlignInfo, 2)[0] or AlignInfo):  #80 (line in Coconut source)
                    pass  #80 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut.match_must_be_total(info)  #80 (line in Coconut source)
            elif _coconut.isinstance(position, _coconut.unhandled_data_type(Center, 0)[0] or Center):  #80 (line in Coconut source)
                _coconut.match_unhandled(position)  #80 (line in Coconut source)
                if _coconut.isinstance(info, _coconut.unhandled_data_type(AlignInfo, 2)[0] or AlignInfo):  #80 (line in Coconut source)
                    pass  #80 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut.match_must_be_total(info)  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(position)  #80 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, End, 'End', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, AlignInfo, 'AlignInfo', 2)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Start, 'Start', 0)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, AlignInfo, 'AlignInfo', 2)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Center, 'Center', 0)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, AlignInfo, 'AlignInfo', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(End, _coconut.typing.cast(End, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #82 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_0) and _coconut.isinstance(info, AlignInfo):  #82 (line in Coconut source)
            _coconut_case_before_0 = _coconut.data_fields_tuple(_coconut.fields_of(AlignInfo)(info))[0]  #82 (line in Coconut source)
            _coconut_case_after_0 = _coconut.data_fields_tuple(_coconut.fields_of(AlignInfo)(info))[1]  #82 (line in Coconut source)
            return AlignInfo(_coconut_case_before_0 + n, _coconut_case_after_0)  #82 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Start, _coconut.typing.cast(Start, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #83 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_1) and _coconut.isinstance(info, AlignInfo):  #84 (line in Coconut source)
            _coconut_case_before_1 = _coconut.data_fields_tuple(_coconut.fields_of(AlignInfo)(info))[0]  #84 (line in Coconut source)
            _coconut_case_after_1 = _coconut.data_fields_tuple(_coconut.fields_of(AlignInfo)(info))[1]  #84 (line in Coconut source)
            return (maybe(  #84 (line in Coconut source)
                    AlignInfo(_coconut_case_before_1 + n, _coconut_case_after_1),  #85 (line in Coconut source)
                    (lambda _: AlignInfo(_coconut_case_before_1, fmap((_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ())), _coconut_case_after_1))), _coconut_case_after_1))  #86 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Center, _coconut.typing.cast(Center, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #90 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_2) and _coconut.isinstance(info, AlignInfo):  #90 (line in Coconut source)
            _coconut_case_before_2 = _coconut.data_fields_tuple(_coconut.fields_of(AlignInfo)(info))[0]  #90 (line in Coconut source)
            _coconut_case_after_2 = _coconut.data_fields_tuple(_coconut.fields_of(AlignInfo)(info))[1]  #90 (line in Coconut source)
            return maybe(  #90 (line in Coconut source)
                AlignInfo(_coconut_case_before_2 + n, _coconut_case_after_2),  #91 (line in Coconut source)
                (lambda _: AlignInfo(_coconut_case_before_2 + n // 2, fmap((_coconut_complex_partial(_coconut.operator.add, {1: (n - n // 2)}, 2, ())), _coconut_case_after_2))), _coconut_case_after_2)  #92 (line in Coconut source)


        raise _coconut.NotImplementedError  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('3 position, n, info', {"position": 'Position', "n": 'int', "info": 'AlignInfo', "return": 'AlignInfo'})  #80 (line in Coconut source)
    def _widened(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_sentinel  #80 (line in Coconut source)
        if not _coconut_match_check_3:  #82 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #82 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[1]  #82 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #82 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, End if TYPE_CHECKING or _coconut_type(End) is _coconut_type else _coconut_checkable(End))) and (_coconut.isinstance(_coconut_match_temp_19, AlignInfo if TYPE_CHECKING or _coconut_type(AlignInfo) is _coconut_type else _coconut_checkable(AlignInfo))):  #82 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, End, 'End', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_19, AlignInfo, 'AlignInfo', 2)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_17 is not None):  #82 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_17[0]  #82 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_17[1]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_3 = True  #82 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #82 (line in Coconut source)
                        _coconut_match_check_3 = None  #82 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, End, 'End', 0, ())  #82 (line in Coconut source)
            if _coconut_match_check_3:  #82 (line in Coconut source)
                n = _coconut_match_set_name_n  #82 (line in Coconut source)
                before = _coconut_match_set_name_before  #82 (line in Coconut source)
                after = _coconut_match_set_name_after  #82 (line in Coconut source)

                return _coconut_tail_call_of(AlignInfo)(before + n, after)  #82 (line in Coconut source)

        if not _coconut_match_check_3:  #83 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[1]  #83 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2]  #83 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_21, Start if TYPE_CHECKING or _coconut_type(Start) is _coconut_type else _coconut_checkable(Start))) and ((not TYPE_CHECKING and _coconut_match_temp_17 is _coconut_match_temp_22 or _coconut.isinstance(_coconut_match_temp_22, AlignInfo if TYPE_CHECKING or  #83 (line in Coconut source)
                    _coconut_type(  #84 (line in Coconut source)
                        AlignInfo) is _coconut_type else  #85 (line in Coconut source)
                        _coconut_checkable(AlignInfo)))):  #86 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Start, 'Start', 0)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, AlignInfo, 'AlignInfo', 2) if TYPE_CHECKING or _coconut_match_temp_17 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #83 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_24[0]  #83 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_24[1]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_3 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #83 (line in Coconut source)
                        _coconut_match_check_3 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, Start, 'Start', 0, ())  #83 (line in Coconut source)
            if _coconut_match_check_3:  #83 (line in Coconut source)
                n = _coconut_match_set_name_n  #83 (line in Coconut source)
                before = _coconut_match_set_name_before  #83 (line in Coconut source)
                after = _coconut_match_set_name_after  #83 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(  #84 (line in Coconut source)
                        AlignInfo(before + n, after),  #85 (line in Coconut source)
                        (lambda _: AlignInfo(before, fmap((_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ())), after))),  #86 (line in Coconut source)
                        after)  #87 (line in Coconut source)

        if not _coconut_match_check_3:  #90 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[1]  #90 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2]  #90 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_25, Center if TYPE_CHECKING or _coconut_type(Center) is _coconut_type else _coconut_checkable(Center))) and ((not TYPE_CHECKING and _coconut_match_temp_17 is _coconut_match_temp_26 or _coconut.isinstance(_coconut_match_temp_26, AlignInfo if TYPE_CHECKING or _coconut_type(  #90 (line in Coconut source)
                    AlignInfo) is _coconut_type else  #91 (line in Coconut source)
                    _coconut_checkable(AlignInfo)))):  #92 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, Center, 'Center', 0)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_26, AlignInfo, 'AlignInfo', 2) if TYPE_CHECKING or _coconut_match_temp_17 is not _coconut_match_temp_26 else _coconut_match_temp_26  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_28 is not None):  #90 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_28[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_28[1]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_3 = True  #90 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #90 (line in Coconut source)
                        _coconut_match_check_3 = None  #90 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_25, Center, 'Center', 0, ())  #90 (line in Coconut source)
            if _coconut_match_check_3:  #90 (line in Coconut source)
                n = _coconut_match_set_name_n  #90 (line in Coconut source)
                before = _coconut_match_set_name_before  #90 (line in Coconut source)
                after = _coconut_match_set_name_after  #90 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(  #90 (line in Coconut source)
                    AlignInfo(before + n, after),  #91 (line in Coconut source)
                    (lambda _: AlignInfo(before + n // 2, fmap((_coconut_complex_partial(_coconut.operator.add, {1: (n - n // 2)}, 2, ())), after))),  #92 (line in Coconut source)
                    after)  #93 (line in Coconut source)



        if not _coconut_match_check_3:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _widened', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #80 (line in Coconut source)




@_coconut_tco  #97 (line in Coconut source)
def ensureWidthOfCMI(cell: T.Any, position: Position, cmi: ColModInfo) -> ColModInfo:  #97 (line in Coconut source)
    """
    ensureWidthOfCMI :: Cell a => a -> Position H -> ColModInfo -> ColModInfo
    -- at least as wide as cell
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(ensureWidthCMI)(visibleLength(cell), position, cmi)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensureWidthOfCMI)  #97 (line in Coconut source)


def fitTitlesCMI(  #105 (line in Coconut source)
    titles: _coconut.typing.Iterable[T.Any],  #106 (line in Coconut source)
    positions: _coconut.typing.Iterable[Position],  #107 (line in Coconut source)
    cmis: _coconut.typing.Iterable[ColModInfo]  #108 (line in Coconut source)
    ) -> T.List[ColModInfo]:  #109 (line in Coconut source)
    """
    fitTitlesCMI :: Cell a => [a] -> [Position H] -> [ColModInfo] -> [ColModInfo]
    """  #112 (line in Coconut source)
    return list(map(ensureWidthOfCMI, titles, positions, cmis))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fitTitlesCMI)  #105 (line in Coconut source)


def columnModifier(position: Position, mark: CutMark, cmi: ColModInfo) -> _coconut.typing.Callable[[T.Any], str]:  #116 (line in Coconut source)
    """
    columnModifier
        :: (Cell a, StringBuilder b) => Position H -> CutMark -> ColModInfo -> a -> b
    -- a cell's text, once it's as wide as its column
    """  #121 (line in Coconut source)
    return _coconut_base_compose(_coconut_partial(_modified, position, mark, cmi), (_coconut_partial(buildCellMod, mark), 0, False))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnModifier)  #116 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _modified(position: Position, mark: CutMark, cmi: ColModInfo, cell: T.Any) -> T.Any:  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(cmi, FillAligned) or _coconut.isinstance(cmi, FillTo):  #125 (line in Coconut source)
                pass  #125 (line in Coconut source)
            elif _coconut.isinstance(cmi, FitTo):  #125 (line in Coconut source)
                _coconut.match_unhandled(cmi)  #125 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = cmi[1]  #125 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 is None or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #125 (line in Coconut source)
                    pass  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(cmi)  #125 (line in Coconut source)
        if _coconut.isinstance(cmi, FillAligned):  #127 (line in Coconut source)
            _coconut_case_occ_0 = cmi.occ  #127 (line in Coconut source)
            _coconut_case_info_0 = cmi.info  #127 (line in Coconut source)
            return align(_coconut_case_occ_0, _coconut_case_info_0, cell)  #127 (line in Coconut source)
        if _coconut.isinstance(cmi, FillTo):  #128 (line in Coconut source)
            _coconut_case_n_0 = cmi.n  #128 (line in Coconut source)
            return pad(position, _coconut_case_n_0, cell)  #128 (line in Coconut source)
        if _coconut.isinstance(cmi, FitTo) and cmi.lined_up is None and _coconut.bool():  #129 (line in Coconut source)
            _coconut_case_n_1 = cmi.n  #129 (line in Coconut source)
            return trimOrPad(position, mark, _coconut_case_n_1, cell)  #129 (line in Coconut source)
        if _coconut.isinstance(cmi, FitTo) and _coconut.isinstance(cmi.lined_up, _coconut.abc.Sequence) and not _coconut.isinstance(cmi.lined_up, (_coconut.str, _coconut.bytes)) and _coconut.len(cmi.lined_up) == 2 and _coconut.bool():  #130 (line in Coconut source)
            _coconut_case_n_2 = cmi.n  #130 (line in Coconut source)
            _coconut_case_occ_1 = cmi.lined_up[0]  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)
            _coconut_case_info_1 = cmi.lined_up[1]  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)
            return alignFixed(position, mark, _coconut_case_n_2, _coconut_case_occ_1, _coconut_case_info_1, cell)  #131 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('3 position, mark, cmi, cell', {"position": 'Position', "mark": 'CutMark', "cmi": 'ColModInfo', "cell": 'T.Any', "return": 'T.Any'})  #125 (line in Coconut source)
    def _modified(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #125 (line in Coconut source)
        if not _coconut_match_check_4:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("cell" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2]  #127 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("cell")  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, FillAligned):  #127 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is FillAligned and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, FillAligned, 'FillAligned', 2)  #127 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_30  #127 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_occ = _coconut_match_temp_31[0]  #127 (line in Coconut source)
                        _coconut_match_set_name_info = _coconut_match_temp_31[1]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_4 = True  #127 (line in Coconut source)
            if _coconut_match_check_4:  #127 (line in Coconut source)
                occ = _coconut_match_set_name_occ  #127 (line in Coconut source)
                info = _coconut_match_set_name_info  #127 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #127 (line in Coconut source)

                return _coconut_tail_call_of(align)(occ, info, cell)  #127 (line in Coconut source)

        if not _coconut_match_check_4:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("position" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("cell" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_set_name_position = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2]  #128 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("cell")  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, FillTo):  #128 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is FillTo and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, FillTo, 'FillTo', 1)  #128 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_33  #128 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_34[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_4 = True  #128 (line in Coconut source)
            if _coconut_match_check_4:  #128 (line in Coconut source)
                position = _coconut_match_set_name_position  #128 (line in Coconut source)
                n = _coconut_match_set_name_n  #128 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #128 (line in Coconut source)

                return _coconut_tail_call_of(pad)(position, n, cell)  #128 (line in Coconut source)

        if not _coconut_match_check_4:  #129 (line in Coconut source)
            if not TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], FitTo)) if 3 <= _coconut_match_args_len <= 4 else False  #129 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #129 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("position" not in _coconut_match_kwargs) and ("mark" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("cell" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_match_args[0]  #129 (line in Coconut source)
                    _coconut_match_set_name_mark = _coconut_match_args[1]  #129 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2]  #129 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("cell")  #129 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_35, FitTo)):  #129 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is FitTo and _coconut.len(_coconut_match_temp_35) == 2 else _coconut_match_data_fields(_coconut_match_temp_35, FitTo, 'FitTo', 2)  #129 (line in Coconut source)
                        _coconut_match_set_name_cell = _coconut_match_temp_36  #129 (line in Coconut source)
                        if (_coconut_match_temp_37 is not None) and (_coconut_match_temp_37[1] is None):  #129 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_37[0]  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_4 = True  #129 (line in Coconut source)
                if _coconut_match_check_4:  #129 (line in Coconut source)
                    position = _coconut_match_set_name_position  #129 (line in Coconut source)
                    mark = _coconut_match_set_name_mark  #129 (line in Coconut source)
                    n = _coconut_match_set_name_n  #129 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #129 (line in Coconut source)

                    return _coconut_tail_call_of(trimOrPad)(position, mark, n, cell)  #129 (line in Coconut source)

        if not _coconut_match_check_4:  #130 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #130 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("position" not in _coconut_match_kwargs) and ("mark" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("cell" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_match_args[0]  #130 (line in Coconut source)
                    _coconut_match_set_name_mark = _coconut_match_args[1]  #130 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2]  #130 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("cell")  #130 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_38, FitTo)):  #130 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is FitTo and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, FitTo, 'FitTo', 2)  #130 (line in Coconut source)
                        _coconut_match_set_name_cell = _coconut_match_temp_39  #130 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #130 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_40[0]  #130 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_40[1]  #130 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_41, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_41) == 2):  #130 (line in Coconut source)
                                _coconut_match_set_name_occ = _coconut_match_temp_41[0]  #130 (line in Coconut source)
                                _coconut_match_set_name_info = _coconut_match_temp_41[1]  #130 (line in Coconut source)
                                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                    _coconut_match_check_4 = True  #130 (line in Coconut source)
                if _coconut_match_check_4:  #130 (line in Coconut source)
                    position = _coconut_match_set_name_position  #130 (line in Coconut source)
                    mark = _coconut_match_set_name_mark  #130 (line in Coconut source)
                    n = _coconut_match_set_name_n  #130 (line in Coconut source)
                    occ = _coconut_match_set_name_occ  #130 (line in Coconut source)
                    info = _coconut_match_set_name_info  #130 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #130 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #130 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(position, mark, FitTo(n, (occ, info)), cell)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #130 (line in Coconut source)

                    return _coconut_tail_call_of(alignFixed)(position, mark, n, occ, info, cell)  #131 (line in Coconut source)



        if _coconut_match_check_4 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _modified', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




@_coconut_tco  #134 (line in Coconut source)
def headerCellModifier(  #134 (line in Coconut source)
    spec: HeaderColSpec,  #135 (line in Coconut source)
    mark: CutMark,  #136 (line in Coconut source)
    cmi: ColModInfo) -> _coconut.typing.Callable[[T.Any], str]:  #137 (line in Coconut source)
    """
    headerCellModifier
        :: (Cell a, StringBuilder b) => HeaderColSpec -> CutMark -> ColModInfo -> a -> b
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(columnModifier)(spec.position, maybe(mark, ident, spec.cutMark), unalignedCMI(cmi))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerCellModifier)  #134 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def deriveAlignInfo(occ: OccSpec, cell: T.Any) -> AlignInfo:  #146 (line in Coconut source)
    """
    deriveAlignInfo :: Cell a => OccSpec -> a -> AlignInfo
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(measureAlignment)(occ.predicate, cell)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveAlignInfo)  #146 (line in Coconut source)


def deriveColModInfoFromColumn(spec: ColSpec, column: Col[T.Any]) -> ColModInfo:  #153 (line in Coconut source)
    """
    deriveColModInfoFromColumn :: Cell a => ColSpec -> Col a -> ColModInfo
    """  #156 (line in Coconut source)
    occ = spec.alignSpec  #157 (line in Coconut source)
    if occ is None:  #158 (line in Coconut source)
        width = max([0, *map(visibleLength, column)])  #159 (line in Coconut source)
        n = widthWhenFixed(spec.lenSpec, width)  #160 (line in Coconut source)
        return FillTo(width) if n is None else FitTo(n, None)  #161 (line in Coconut source)
    info = reduce(  #162 (line in Coconut source)
        (lambda a, b: a.__mappend__(b)),  #163 (line in Coconut source)
        map(_coconut_partial(deriveAlignInfo, occ), column),  #164 (line in Coconut source)
        AlignInfo.__mempty__())  #165 (line in Coconut source)
    aligned = widthWhenFixed(spec.lenSpec, widthAI(info))  #167 (line in Coconut source)
    return FillAligned(occ, info) if aligned is None else FitTo(aligned, (occ, info))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveColModInfoFromColumn)  #153 (line in Coconut source)


def deriveColModInfosFromColumns(  #171 (line in Coconut source)
    specs: _coconut.typing.Iterable[ColSpec],  #172 (line in Coconut source)
    columns: _coconut.typing.Iterable[Col[T.Any]]  #173 (line in Coconut source)
    ) -> T.List[ColModInfo]:  #174 (line in Coconut source)
    """
    deriveColModInfosFromColumns
        :: (Foldable col, Cell a) => [ColSpec] -> [col a] -> [ColModInfo]
    """  #178 (line in Coconut source)
    return list(map(deriveColModInfoFromColumn, specs, columns))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveColModInfosFromColumns)  #171 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def deriveColModInfosFromGrid(  #182 (line in Coconut source)
    specs: _coconut.typing.Iterable[ColSpec],  #183 (line in Coconut source)
    rows: _coconut.typing.Iterable[Row[T.Any]]  #184 (line in Coconut source)
    ) -> T.List[ColModInfo]:  #185 (line in Coconut source)
    """
    deriveColModInfosFromGrid :: Cell a => [ColSpec] -> [Row a] -> [ColModInfo]
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(deriveColModInfosFromColumns)(specs, transpose(rows))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveColModInfosFromGrid)  #182 (line in Coconut source)


__all__ = [  #192 (line in Coconut source)
    "ColModInfo",  #193 (line in Coconut source)
    "widthCMI",  #194 (line in Coconut source)
    "unalignedCMI",  #195 (line in Coconut source)
    "ensureWidthCMI",  #196 (line in Coconut source)
    "ensureWidthOfCMI",  #197 (line in Coconut source)
    "fitTitlesCMI",  #198 (line in Coconut source)
    "columnModifier",  #199 (line in Coconut source)
    "headerCellModifier",  #200 (line in Coconut source)
    "deriveAlignInfo",  #201 (line in Coconut source)
    "deriveColModInfoFromColumn",  #202 (line in Coconut source)
    "deriveColModInfosFromColumns",  #203 (line in Coconut source)
    "deriveColModInfosFromGrid"]  #204 (line in Coconut source)
