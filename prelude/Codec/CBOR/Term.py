#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x38a898a5

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Codec/CBOR/Term.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.CBOR.Term (the cborg package): CBOR (RFC 8949), a binary format like JSON.

    encodeTerm({"a": [1, 2.5, None]})       # b"\\xa1aa\\x83\\x01\\xf9A\\x00\\xf6"
    decodeTerm(b"\\x82\\x01aa")               # Right([1, "a"])

Terms are Python's own values: ints, floats, bools, None, strs, bytes, lists,
and dicts (and tuples, which are encoded as lists). TTagged is a term with a
tag, and TSimple one of the values that don't have a meaning, or undefined (23).
Numbers and lengths are written in as few bytes as they can be, as are floats
that lose nothing by it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import struct as _struct  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    Term = _coconut.TypeAliasType("Term", 'T.Any')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    Term = _coconut_type_alias('Term', 'T.Any', _coconut.globals())  #19 (line in Coconut source)



class TTagged(_coconut.NamedTuple("TTagged", [("tag", 'int'), ("term", 'Term')])):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('tag', 'term')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        tag: int  #22 (line in Coconut source)
        term: Term  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag, term,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag', 'term'))  #22 (line in Coconut source)
class TSimple(_coconut.NamedTuple("TSimple", [("value", 'int')])):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('value',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        value: int  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #23 (line in Coconut source)


# Encoding:


def encodeTerm(term: Term) -> bytes:  #29 (line in Coconut source)
    """
    encodeTerm :: Term -> Encoding
    """  #32 (line in Coconut source)
    return b"".join(_encoded(term))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeTerm)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def _encoded(term: Term) -> _coconut.typing.Iterable[bytes]:  #36 (line in Coconut source)
    while True:  #36 (line in Coconut source)
        _coconut_case_match_to_0 = term  #37 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        if TYPE_CHECKING:  #38 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #38 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #38 (line in Coconut source)
            x = _coconut.unmatched  #38 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_match_to_0, str):  #38 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_case_match_to_0  #38 (line in Coconut source)
            _coconut_case_match_check_0 = True  #38 (line in Coconut source)
        if _coconut_case_match_check_0:  #38 (line in Coconut source)
            x = _coconut_match_set_name_x  #38 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #38 (line in Coconut source)
            text = x.encode("utf-8")  #39 (line in Coconut source)
            return (_head(3, len(text)), text)  #40 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #41 (line in Coconut source)
            if TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #41 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #41 (line in Coconut source)
                x = _coconut.unmatched  #41 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_0, bool):  #41 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_0  #41 (line in Coconut source)
                _coconut_case_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_case_match_check_0:  #41 (line in Coconut source)
                x = _coconut_match_set_name_x  #41 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #41 (line in Coconut source)
                return (b"\xf5" if x else b"\xf4",)  #42 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #43 (line in Coconut source)
            if _coconut_case_match_to_0 is None:  #43 (line in Coconut source)
                _coconut_case_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #43 (line in Coconut source)
                return (b"\xf6",)  #44 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #45 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #45 (line in Coconut source)
                x = _coconut.unmatched  #45 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_0, int):  #45 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_0  #45 (line in Coconut source)
                _coconut_case_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_case_match_check_0:  #45 (line in Coconut source)
                x = _coconut_match_set_name_x  #45 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #45 (line in Coconut source)
                if 0 <= x < 1 << 64:  #47 (line in Coconut source)
                    return (_head(0, x),)  #47 (line in Coconut source)
                if -1 << 64 <= x < 0:  #48 (line in Coconut source)
                    return (_head(1, -1 - x),)  #48 (line in Coconut source)
                try:  #49 (line in Coconut source)
                    _coconut_tre_check_0 = _encoded is _coconut_recursive_func_0  #49 (line in Coconut source)
                except _coconut.NameError:  #49 (line in Coconut source)
                    _coconut_tre_check_0 = False  #49 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #49 (line in Coconut source)
                    (term,) = (  #49 (line in Coconut source)
                            TTagged(2 if x > 0 else 3, _big_endian(x if x > 0 else -1 - x)),)  #50 (line in Coconut source)
                    continue  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    return _coconut_tail_call_of(_encoded)(  #49 (line in Coconut source)
                            TTagged(2 if x > 0 else 3, _big_endian(x if x > 0 else -1 - x)))  #50 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #53 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #53 (line in Coconut source)
                x = _coconut.unmatched  #53 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_0, float):  #53 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_0  #53 (line in Coconut source)
                _coconut_case_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_case_match_check_0:  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #53 (line in Coconut source)
                return (_float(x),)  #54 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #55 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #55 (line in Coconut source)
                x = _coconut.unmatched  #55 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_0, bytes):  #55 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_0  #55 (line in Coconut source)
                _coconut_case_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_case_match_check_0:  #55 (line in Coconut source)
                x = _coconut_match_set_name_x  #55 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #55 (line in Coconut source)
                return (_head(2, len(x)), x)  #56 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #57 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #57 (line in Coconut source)
                x = _coconut.unmatched  #57 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_0, dict):  #57 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_0  #57 (line in Coconut source)
                _coconut_case_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_case_match_check_0:  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
                return (  #58 (line in Coconut source)
                    _head(5, len(x)), *(  #59 (line in Coconut source)
                        part  #61 (line in Coconut source)
                        for key, y in x.items()  #62 (line in Coconut source)
                        for z in (key, y)  #63 (line in Coconut source)
                        for part in _encoded(z)))  #64 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #67 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut.unmatched  #67 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #67 (line in Coconut source)
                tag = _coconut.unmatched  #67 (line in Coconut source)
                inner = _coconut.unmatched  #67 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, TTagged):  #67 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is TTagged and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, TTagged, 'TTagged', 2)  #67 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #67 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_0[0]  #67 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_0[1]  #67 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_case_match_check_0:  #67 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #67 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #67 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #67 (line in Coconut source)
                return (_head(6, tag), *_encoded(inner))  #68 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #69 (line in Coconut source)
                n = _coconut.unmatched  #69 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, TSimple):  #69 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is TSimple and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, TSimple, 'TSimple', 1)  #69 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #69 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1[0]  #69 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_case_match_check_0:  #69 (line in Coconut source)
                n = _coconut_match_set_name_n  #69 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #69 (line in Coconut source)
                return (_head(7, n) if n < 24 else bytes((0xF8, n)),)  #70 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #71 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0, (TTagged, TSimple)) and _coconut_case_match_to_0 is not None  #71 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #71 (line in Coconut source)
                x = _coconut.unmatched  #71 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_0, (list, tuple)):  #71 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_0  #71 (line in Coconut source)
                _coconut_case_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_case_match_check_0:  #71 (line in Coconut source)
                x = _coconut_match_set_name_x  #71 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #71 (line in Coconut source)
                return (_head(4, len(x)), *(part for y in x for part in _encoded(y)))  #72 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                assert not _coconut.isinstance(term, (TTagged, TSimple)) and term is not None  #73 (line in Coconut source)
            raise TypeError(f"encodeTerm: {type(term).__name__} isn't in CBOR")  #74 (line in Coconut source)
        return None  #36 (line in Coconut source)

_coconut_recursive_func_0 = _encoded  #36 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #36 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _big_endian(n: int) -> bytes:  #77 (line in Coconut source)
    return _coconut_tail_call_of(n.to_bytes)((n.bit_length() + 7) // 8, "big")  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_big_endian)  #77 (line in Coconut source)


def _head(major: int, n: int) -> bytes:  #80 (line in Coconut source)
    """The kind of what follows, with a number (such as its length)."""  #81 (line in Coconut source)
    kind = major << 5  #82 (line in Coconut source)
    if n < 24:  #83 (line in Coconut source)
        return bytes((kind | n,))  #84 (line in Coconut source)
    size, format_ = (  #85 (line in Coconut source)
        (24, "B")  #86 (line in Coconut source)
        if n < 1 << 8  #87 (line in Coconut source)
        else (25, ">H")  #88 (line in Coconut source)
        if n < 1 << 16  #89 (line in Coconut source)
        else (26, ">I")  #90 (line in Coconut source)
        if n < 1 << 32  #91 (line in Coconut source)
        else (27, ">Q"))  #92 (line in Coconut source)
    return bytes((kind | size,)) + _struct.pack(format_, n)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_head)  #80 (line in Coconut source)


_FLOATS: _coconut.typing.Sequence[((_coconut.typing.Tuple[bytes, str]))] = [(b"\xf9", ">e"), (b"\xfa", ">f"), (b"\xfb", ">d")]  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


def _float(x: float) -> bytes:  #100 (line in Coconut source)
    if x != x:  #101 (line in Coconut source)
        return b"\xf9\x7e\x00"  #102 (line in Coconut source)
    return next(  #103 (line in Coconut source)
        (head + packed for head, format_ in _FLOATS for packed in _packed(format_, x)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float)  #100 (line in Coconut source)


def _packed(format_: str, x: float) -> _coconut.typing.Sequence[bytes]:  #108 (line in Coconut source)
    """A float in this format, if that's the same number."""  #109 (line in Coconut source)
    try:  #110 (line in Coconut source)
        packed = _struct.pack(format_, x)  #111 (line in Coconut source)
    except OverflowError:  #112 (line in Coconut source)
        return []  #113 (line in Coconut source)
    return [packed,] if _struct.unpack(format_, packed)[0] == x else []  #114 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_packed)  #108 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def decodeTerm(encoded: bytes) -> Either[str, Term]:  #120 (line in Coconut source)
    """
    decodeTerm :: Decoder s Term
    -- the only term in some bytes
    """  #124 (line in Coconut source)
    try:  #125 (line in Coconut source)
        term, end = _whole(encoded, 0)  #126 (line in Coconut source)
    except (ValueError, IndexError, _struct.error, TypeError, RecursionError) as err:  #127 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #128 (line in Coconut source)
            str(err)  #129 (line in Coconut source)
            if (_coconut.isinstance)(err, ValueError)  #130 (line in Coconut source)
            else "the end of the input is missing")  #131 (line in Coconut source)
    if end == len(encoded):  #135 (line in Coconut source)
        return _coconut_tail_call_of(Right)(term)  #134 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"there are {len(encoded) - end} bytes left after the term")  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeTerm)  #120 (line in Coconut source)


class _Break(_coconut.collections.namedtuple("_Break", ())):  #140 (line in Coconut source)
    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ()  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)


_break = _Break()  #142 (line in Coconut source)
_SIZES: T.Dict[int, (_coconut.typing.Tuple[int, str])] = {  #143 (line in Coconut source)
    24: (1, "B"), 25: (2, ">H"), 26: (4, ">I"), 27: (8, ">Q")}  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)
_FLOAT_SIZES: T.Dict[int, (_coconut.typing.Tuple[int, str])] = {25: (2, ">e"), 26: (4, ">f"), 27: (8, ">d")}  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _decoded(data_: bytes, start: int) -> (_coconut.typing.Tuple[Term, int]):  #149 (line in Coconut source)
    """The term at an index, and the index after it."""  #150 (line in Coconut source)
    major, info = data_[start] >> 5, data_[start] & 31  #151 (line in Coconut source)
    after = start + 1  #152 (line in Coconut source)
    if major == 7:  #153 (line in Coconut source)
        return _coconut_tail_call_of(_simple)(data_, info, after)  #154 (line in Coconut source)
    if info == 31:  #155 (line in Coconut source)
        return _coconut_tail_call_of(_indefinite)(data_, major, after)  #156 (line in Coconut source)
    n, end = _number(data_, info, after)  #157 (line in Coconut source)
    if major == 0:  #159 (line in Coconut source)
        return (n, end)  #159 (line in Coconut source)
    if major == 1:  #160 (line in Coconut source)
        return (-1 - n, end)  #160 (line in Coconut source)
    if major == 2:  #161 (line in Coconut source)
        return (_slice(data_, end, n), end + n)  #161 (line in Coconut source)
    if major == 3:  #162 (line in Coconut source)
        return (_slice(data_, end, n).decode("utf-8"), end + n)  #162 (line in Coconut source)
    if major == 4:  #163 (line in Coconut source)
        return _coconut_tail_call_of(_items)(data_, end, n)  #163 (line in Coconut source)
    if major == 5:  #164 (line in Coconut source)
        return _coconut_tail_call_of(_mapping)(*_items(data_, end, 2 * n))  #164 (line in Coconut source)
    return _coconut_tail_call_of(_tagged)(n, *_whole(data_, end))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #149 (line in Coconut source)


def _whole(data_: bytes, start: int) -> (_coconut.typing.Tuple[Term, int]):  #169 (line in Coconut source)
    """The term at an index, where there has to be one."""  #170 (line in Coconut source)
    term, end = _decoded(data_, start)  #171 (line in Coconut source)
    if term is _break:  #172 (line in Coconut source)
        raise ValueError("a break that doesn't end anything")  #173 (line in Coconut source)
    return (term, end)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #169 (line in Coconut source)


def _number(data_: bytes, info: int, start: int) -> (_coconut.typing.Tuple[int, int]):  #177 (line in Coconut source)
    if info < 24:  #178 (line in Coconut source)
        return (info, start)  #179 (line in Coconut source)
    if info not in _SIZES:  #180 (line in Coconut source)
        raise ValueError(f"unknown length {info} at byte {start - 1}")  #181 (line in Coconut source)
    size, format_ = _SIZES[info]  #182 (line in Coconut source)
    return (_struct.unpack_from(format_, data_, start)[0], start + size)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #177 (line in Coconut source)


def _slice(data_: bytes, start: int, n: int) -> bytes:  #186 (line in Coconut source)
    if start + n > len(data_):  #187 (line in Coconut source)
        raise ValueError("the end of the input is missing")  #188 (line in Coconut source)
    return data_[start:start + n]  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slice)  #186 (line in Coconut source)


def _simple(data_: bytes, info: int, start: int) -> (_coconut.typing.Tuple[Term, int]):  #192 (line in Coconut source)
    if info in _FLOAT_SIZES:  #193 (line in Coconut source)
        size, format_ = _FLOAT_SIZES[info]  #194 (line in Coconut source)
        return (_struct.unpack_from(format_, data_, start)[0], start + size)  #195 (line in Coconut source)
    known: T.Dict[int, Term] = {20: False, 21: True, 22: None, 31: _break}  #196 (line in Coconut source)
    return (  #197 (line in Coconut source)
        (known[info], start)  #198 (line in Coconut source)
        if info in known  #199 (line in Coconut source)
        else (TSimple(data_[start]), start + 1)  #200 (line in Coconut source)
        if info == 24  #201 (line in Coconut source)
        else (TSimple(info), start))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple)  #192 (line in Coconut source)


def _items(data_: bytes, start: int, n: int) -> (_coconut.typing.Tuple[T.List[Term], int]):  #206 (line in Coconut source)
    if n > len(data_) - start:  #207 (line in Coconut source)
        raise ValueError("the end of the input is missing")  #208 (line in Coconut source)
    if TYPE_CHECKING:  #209 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([(_decoded(data_, end)) for [_coconut_wildcard, end] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #210 (line in Coconut source)
    else:  #209 (line in Coconut source)
        @_coconut_tco  #209 (line in Coconut source)
        @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #209 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_set_name_end = _coconut.unmatched  #209 (line in Coconut source)
                end = _coconut.unmatched  #210 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
            if not (_coconut_match_args_len == 2):  #209 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, end), _)', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #209 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #209 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, end), _)', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
            _coconut_match_set_name_end = _coconut_match_temp_2[1]  #209 (line in Coconut source)
            if _coconut_match_kwargs:  #209 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, end), _)', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
            end = _coconut_match_set_name_end  #209 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #209 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, end), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
            return _coconut_tail_call_of(_decoded)(data_, end)  #210 (line in Coconut source)

    found = (  #209 (line in Coconut source)
        (list)(  #211 (line in Coconut source)
        scan((((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([(_decoded(data_, end)) for [_coconut_wildcard, end] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), range(n), (None, start))))  #210 (line in Coconut source)
    items = [term for term, _ in found[1:]]  #213 (line in Coconut source)
    if _break in items:  #214 (line in Coconut source)
        raise ValueError("a break that doesn't end anything")  #215 (line in Coconut source)
    return (items, found[-1][1])  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #206 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def _indefinite(data_: bytes, major: int, start: int) -> (_coconut.typing.Tuple[Term, int]):  #219 (line in Coconut source)
    """What goes on until a break."""  #220 (line in Coconut source)
    if major not in (2, 3, 4, 5):  #221 (line in Coconut source)
        raise ValueError(f"unknown length 31 at byte {start - 1}")  #222 (line in Coconut source)
    items, end = _until_break(data_, start, ())  #223 (line in Coconut source)
    if major == 4:  #225 (line in Coconut source)
        return (items, end)  #225 (line in Coconut source)
    if major == 5:  #226 (line in Coconut source)
        return _coconut_tail_call_of(_mapping)(items, end)  #226 (line in Coconut source)
    return ((b"" if major == 2 else "").join(items), end)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indefinite)  #219 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def _until_break(data_: bytes, start: int, done: T.Any) -> (_coconut.typing.Tuple[T.List[Term], int]):  #231 (line in Coconut source)
    while True:  #231 (line in Coconut source)
        term, end = _decoded(data_, start)  #232 (line in Coconut source)
        if term is _break:  #235 (line in Coconut source)
            return ([*unfold(ident, done or None),][::-1], end)  #234 (line in Coconut source)
        try:  #236 (line in Coconut source)
            _coconut_tre_check_0 = _until_break is _coconut_recursive_func_1  #236 (line in Coconut source)
        except _coconut.NameError:  #236 (line in Coconut source)
            _coconut_tre_check_0 = False  #236 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #236 (line in Coconut source)
            (data_, start, done,) = (data_, end, (term, done or None),)  #236 (line in Coconut source)
            continue  #236 (line in Coconut source)
        else:  #236 (line in Coconut source)
            return _coconut_tail_call_of(_until_break)(data_, end, (term, done or None))  #236 (line in Coconut source)
        return None  #231 (line in Coconut source)


_coconut_recursive_func_1 = _until_break  #231 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_break)  #231 (line in Coconut source)


def _mapping(items: T.List[Term], end: int) -> (_coconut.typing.Tuple[T.Dict[Term, Term], int]):  #240 (line in Coconut source)
    if len(items) % 2:  #241 (line in Coconut source)
        raise ValueError("a map with a key without a value")  #242 (line in Coconut source)
    return (dict(zip(_coconut_iter_getitem(items, _coconut.slice(None, None, 2)), _coconut_iter_getitem(items, _coconut.slice(1, None, 2)))), end)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping)  #240 (line in Coconut source)


if TYPE_CHECKING:  #246 (line in Coconut source)
    def _tagged(tag: int, term: Term, end: int) -> (_coconut.typing.Tuple[Term, int]):  #246 (line in Coconut source)

        if tag == 2 and _coconut.isinstance(term, bytes):  #248 (line in Coconut source)
            _coconut_case_digits_0 = term  #248 (line in Coconut source)
            return (int.from_bytes(_coconut_case_digits_0, "big"), end)  #248 (line in Coconut source)
        if tag == 3 and _coconut.isinstance(term, bytes):  #249 (line in Coconut source)
            _coconut_case_digits_1 = term  #249 (line in Coconut source)
            return (-1 - int.from_bytes(_coconut_case_digits_1, "big"), end)  #249 (line in Coconut source)
        return (TTagged(tag, term), end)  #250 (line in Coconut source)


else:  #246 (line in Coconut source)
    @_coconut_match_params('0 tag, term, end', {"tag": 'int', "term": 'Term', "end": 'int', "return": '(_coconut.typing.Tuple[Term, int])'})  #246 (line in Coconut source)
    def _tagged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #246 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #246 (line in Coconut source)
        if not _coconut_match_check_0:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("digits" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                if _coconut_match_args[0] == 2:  #248 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("digits")  #248 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #248 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, bytes):  #248 (line in Coconut source)
                        _coconut_match_temp_5 = (_coconut_match_temp_3,) if bytes is _coconut.bytes else _coconut_match_fields(_coconut_match_temp_3, bytes, 'bytes', 1)  #248 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_4  #248 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #248 (line in Coconut source)
                            _coconut_match_set_name_digits = _coconut_match_temp_5[0]  #248 (line in Coconut source)
                            if not _coconut_match_kwargs:  #248 (line in Coconut source)
                                _coconut_match_check_0 = True  #248 (line in Coconut source)
            if _coconut_match_check_0:  #248 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #248 (line in Coconut source)
                end = _coconut_match_set_name_end  #248 (line in Coconut source)

                return (int.from_bytes(digits, "big"), end)  #248 (line in Coconut source)

        if not _coconut_match_check_0:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("digits" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                if _coconut_match_args[0] == 3:  #249 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("digits")  #249 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #249 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, bytes):  #249 (line in Coconut source)
                        _coconut_match_temp_8 = (_coconut_match_temp_6,) if bytes is _coconut.bytes else _coconut_match_fields(_coconut_match_temp_6, bytes, 'bytes', 1)  #249 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_7  #249 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #249 (line in Coconut source)
                            _coconut_match_set_name_digits = _coconut_match_temp_8[0]  #249 (line in Coconut source)
                            if not _coconut_match_kwargs:  #249 (line in Coconut source)
                                _coconut_match_check_0 = True  #249 (line in Coconut source)
            if _coconut_match_check_0:  #249 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #249 (line in Coconut source)
                end = _coconut_match_set_name_end  #249 (line in Coconut source)

                return (-1 - int.from_bytes(digits, "big"), end)  #249 (line in Coconut source)

        if not _coconut_match_check_0:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tag" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("term" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tag")  #250 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("term")  #250 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #250 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_9  #250 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_match_temp_10  #250 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_11  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_0 = True  #250 (line in Coconut source)
            if _coconut_match_check_0:  #250 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #250 (line in Coconut source)
                term = _coconut_match_set_name_term  #250 (line in Coconut source)
                end = _coconut_match_set_name_end  #250 (line in Coconut source)

                return (TTagged(tag, term), end)  #250 (line in Coconut source)



        if _coconut_match_check_0 is False:  #246 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tagged', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)




__all__ = [  #253 (line in Coconut source)
    "Term",  #254 (line in Coconut source)
    "TTagged",  #255 (line in Coconut source)
    "TSimple",  #256 (line in Coconut source)
    "encodeTerm",  #257 (line in Coconut source)
    "decodeTerm"]  #258 (line in Coconut source)
