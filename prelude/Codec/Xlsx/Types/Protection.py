#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5c323256

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Types/Protection.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Types.Protection (the xlsx package): what can't be done to a sheet.
It's only meant against mistakes: nothing is encrypted.

    noSheetProtection._replace(sheet=True, sort=True)
    fullSheetProtection._replace(password=legacyPassword("please"))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



from prelude.Codec.Xlsx.Types.Internal import Part  #9 (line in Coconut source)

#: newtype LegacyPassword = LegacyPassword Text
if TYPE_CHECKING:  #12 (line in Coconut source)
    LegacyPassword = _coconut.TypeAliasType("LegacyPassword", 'str')  # type: _coconut.typing.TypeAlias  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    LegacyPassword = _coconut_type_alias('LegacyPassword', 'str', _coconut.globals())  #12 (line in Coconut source)



class SheetProtection(_coconut.NamedTuple("SheetProtection", [("password", '_coconut.typing.Optional[LegacyPassword]'), ("sheet", 'bool'), ("autoFilter", 'bool'), ("deleteColumns", 'bool'), ("deleteRows", 'bool'), ("formatCells", 'bool'), ("formatColumns", 'bool'), ("formatRows", 'bool'), ("insertColumns", 'bool'), ("insertHyperlinks", 'bool'), ("insertRows", 'bool'), ("objects", 'bool'), ("pivotTables", 'bool'), ("scenarios", 'bool'), ("selectLockedCells", 'bool'), ("selectUnlockedCells", 'bool'), ("sort", 'bool')]),  #15 (line in Coconut source)
    Part):  #33 (line in Coconut source)
    """
    data SheetProtection
    -- sheet is whether it's protected at all, and the others what can't be done
    """  #37 (line in Coconut source)


    #: noSheetProtection :: SheetProtection
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('password', 'sheet', 'autoFilter', 'deleteColumns', 'deleteRows', 'formatCells', 'formatColumns', 'formatRows', 'insertColumns', 'insertHyperlinks', 'insertRows', 'objects', 'pivotTables', 'scenarios', 'selectLockedCells', 'selectUnlockedCells', 'sort')  #15 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        password: _coconut.typing.Optional[LegacyPassword]  #15 (line in Coconut source)
        sheet: bool  #15 (line in Coconut source)
        autoFilter: bool  #15 (line in Coconut source)
        deleteColumns: bool  #15 (line in Coconut source)
        deleteRows: bool  #15 (line in Coconut source)
        formatCells: bool  #15 (line in Coconut source)
        formatColumns: bool  #15 (line in Coconut source)
        formatRows: bool  #15 (line in Coconut source)
        insertColumns: bool  #15 (line in Coconut source)
        insertHyperlinks: bool  #15 (line in Coconut source)
        insertRows: bool  #15 (line in Coconut source)
        objects: bool  #15 (line in Coconut source)
        pivotTables: bool  #15 (line in Coconut source)
        scenarios: bool  #15 (line in Coconut source)
        selectLockedCells: bool  #15 (line in Coconut source)
        selectUnlockedCells: bool  #15 (line in Coconut source)
        sort: bool  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (password, sheet, autoFilter, deleteColumns, deleteRows, formatCells, formatColumns, formatRows, insertColumns, insertHyperlinks, insertRows, objects, pivotTables, scenarios, selectLockedCells, selectUnlockedCells, sort,) = _coconut.data_field_getters(17)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #15 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #15 (line in Coconut source)
        __iter_getitem__ = None  #15 (line in Coconut source)
    def __new__(cls,  #15 (line in Coconut source)
        password: _coconut.typing.Optional[LegacyPassword]=None,  #16 (line in Coconut source)
        sheet: bool=False,  #17 (line in Coconut source)
        autoFilter: bool=True,  #18 (line in Coconut source)
        deleteColumns: bool=True,  #19 (line in Coconut source)
        deleteRows: bool=True,  #20 (line in Coconut source)
        formatCells: bool=True,  #21 (line in Coconut source)
        formatColumns: bool=True,  #22 (line in Coconut source)
        formatRows: bool=True,  #23 (line in Coconut source)
        insertColumns: bool=True,  #24 (line in Coconut source)
        insertHyperlinks: bool=True,  #25 (line in Coconut source)
        insertRows: bool=True,  #26 (line in Coconut source)
        objects: bool=False,  #27 (line in Coconut source)
        pivotTables: bool=True,  #28 (line in Coconut source)
        scenarios: bool=False,  #29 (line in Coconut source)
        selectLockedCells: bool=False,  #30 (line in Coconut source)
        selectUnlockedCells: bool=False,  #31 (line in Coconut source)
        sort: bool=True):  #32 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (password, sheet, autoFilter, deleteColumns, deleteRows, formatCells, formatColumns, formatRows, insertColumns, insertHyperlinks, insertRows, objects, pivotTables, scenarios, selectLockedCells, selectUnlockedCells, sort))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16]}  #15 (line in Coconut source)
        _field_defaults = {"password": __new__.__defaults__[0], "sheet": __new__.__defaults__[1], "autoFilter": __new__.__defaults__[2], "deleteColumns": __new__.__defaults__[3], "deleteRows": __new__.__defaults__[4], "formatCells": __new__.__defaults__[5], "formatColumns": __new__.__defaults__[6], "formatRows": __new__.__defaults__[7], "insertColumns": __new__.__defaults__[8], "insertHyperlinks": __new__.__defaults__[9], "insertRows": __new__.__defaults__[10], "objects": __new__.__defaults__[11], "pivotTables": __new__.__defaults__[12], "scenarios": __new__.__defaults__[13], "selectLockedCells": __new__.__defaults__[14], "selectUnlockedCells": __new__.__defaults__[15], "sort": __new__.__defaults__[16]}  #15 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('password', 'sheet', 'autoFilter', 'deleteColumns', 'deleteRows', 'formatCells', 'formatColumns', 'formatRows', 'insertColumns', 'insertHyperlinks', 'insertRows', 'objects', 'pivotTables', 'scenarios', 'selectLockedCells', 'selectUnlockedCells', 'sort'))  #15 (line in Coconut source)

noSheetProtection = SheetProtection(None, *[False,] * 16)  #41 (line in Coconut source)
#: fullSheetProtection :: SheetProtection
fullSheetProtection = SheetProtection(None, *[True,] * 16)  #43 (line in Coconut source)


def legacyPassword(password: str) -> LegacyPassword:  #46 (line in Coconut source)
    """
    legacyPassword :: Text -> LegacyPassword
    -- what's kept of a password, which is hardly anything
    """  #50 (line in Coconut source)
    def _coconut_where_rotated_0(x: int) -> int:  #51 (line in Coconut source)
        return x >> 14 & 1 | x << 1 & 0x7FFF  #52 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_rotated_0, None, lambda: {"int": lambda: int})  #52 (line in Coconut source)


    _coconut_where_hashed_0 = reduce(lambda acc, c: ord(c) ^ _coconut_where_rotated_0(acc), reversed(password), 0)  #53 (line in Coconut source)


    return f"{_coconut_where_rotated_0(_coconut_where_hashed_0) ^ len(password) ^ 0xCE4B:x}"  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(legacyPassword)  #46 (line in Coconut source)


__all__ = [  #56 (line in Coconut source)
    "LegacyPassword",  #57 (line in Coconut source)
    "SheetProtection",  #58 (line in Coconut source)
    "noSheetProtection",  #59 (line in Coconut source)
    "fullSheetProtection",  #60 (line in Coconut source)
    "legacyPassword"]  #61 (line in Coconut source)
