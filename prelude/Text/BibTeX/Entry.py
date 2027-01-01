#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1c4b1f58

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/BibTeX/Entry.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.BibTeX.Entry (the bibtex package): a reference, such as

    Entry("book", "sicp", [("title", "Structure and Interpretation of Computer Programs")])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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




class Entry(_coconut.NamedTuple("Entry", [("entryType", 'str'), ("identifier", 'str'), ("fields", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]')])):  #8 (line in Coconut source)
    """
    data T = Cons {entryType :: String, identifier :: String, fields :: [(String, String)]}
    """  #11 (line in Coconut source)


    __slots__ = ()  #8 (line in Coconut source)
    _coconut_is_data = True  #8 (line in Coconut source)
    __match_args__ = ('entryType', 'identifier', 'fields')  #8 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #8 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #8 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #8 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #8 (line in Coconut source)
    def __eq__(self, other):  #8 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #8 (line in Coconut source)
    def __hash__(self):  #8 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #8 (line in Coconut source)
    if not TYPE_CHECKING:  #8 (line in Coconut source)
        entryType: str  #8 (line in Coconut source)
        identifier: str  #8 (line in Coconut source)
        fields: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #8 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #8 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #8 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #8 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #8 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #8 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entryType, identifier, fields,) = _coconut.data_field_getters(3)  #8 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #8 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entryType', 'identifier', 'fields'))  #8 (line in Coconut source)

def flipName(name: str) -> str:  #14 (line in Coconut source)
    """
    flipName :: String -> String
    -- "Lovelace, Ada" as "Ada Lovelace"
    """  #18 (line in Coconut source)
    _coconut_where_surname_0, _coconut_where___0, _coconut_where_first_name_0 = name.partition(",")  #20 (line in Coconut source)


    return _coconut_where_first_name_0.lstrip(", ") + " " + _coconut_where_surname_0  #19 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(flipName)  #14 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    def lowerCaseFieldNames(entry: Entry) -> Entry:  #23 (line in Coconut source)
        """
    lowerCaseFieldNames :: T -> T
    """  #23 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #23 (line in Coconut source)
            if _coconut.isinstance(entry, Entry):  #23 (line in Coconut source)
                pass  #23 (line in Coconut source)
            else:  #23 (line in Coconut source)
                _coconut.match_must_be_total(entry)  #23 (line in Coconut source)
        if _coconut.isinstance(entry, Entry):  #28 (line in Coconut source)
            entry_type = entry.entryType  #28 (line in Coconut source)
            identifier = entry.identifier  #28 (line in Coconut source)
            fields = entry.fields  #28 (line in Coconut source)
            return Entry(  #28 (line in Coconut source)
                entry_type, identifier, [(name.lower(), value) for name, value in fields])  #29 (line in Coconut source)


        raise _coconut.NotImplementedError  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    @_coconut_match_params('1 entry', {"entry": 'Entry', "return": 'Entry'})  #23 (line in Coconut source)
    def lowerCaseFieldNames(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #23 (line in Coconut source)
        """
    lowerCaseFieldNames :: T -> T
    """  #23 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #23 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #23 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #23 (line in Coconut source)
        if not _coconut_match_check_0:  #28 (line in Coconut source)
            if _coconut_match_args_len == 1:  #28 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #28 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Entry):  #28 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Entry and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Entry, 'Entry', 3)  #28 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #28 (line in Coconut source)
                        _coconut_match_set_name_entry_type = _coconut_match_temp_1[0]  #28 (line in Coconut source)
                        _coconut_match_set_name_identifier = _coconut_match_temp_1[1]  #28 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_1[2]  #28 (line in Coconut source)
                        if not _coconut_match_kwargs:  #28 (line in Coconut source)
                            _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                entry_type = _coconut_match_set_name_entry_type  #28 (line in Coconut source)
                identifier = _coconut_match_set_name_identifier  #28 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #28 (line in Coconut source)

                return Entry(  #28 (line in Coconut source)
                    entry_type, identifier, [(name.lower(), value) for name, value in fields])  #29 (line in Coconut source)



        if _coconut_match_check_0 is False:  #23 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lowerCaseFieldNames', _coconut_match_args, _coconut_match_kwargs)  #23 (line in Coconut source)




__all__ = [  #33 (line in Coconut source)
    "Entry",  #34 (line in Coconut source)
    "flipName",  #35 (line in Coconut source)
    "lowerCaseFieldNames"]  #36 (line in Coconut source)
