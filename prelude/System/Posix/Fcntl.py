#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x84ed26e1

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/System/Posix/Fcntl.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Posix.Fcntl: telling the system how files will be used.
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



import os as _os  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.System.Posix.Internal import _unsupported  #10 (line in Coconut source)
from prelude.System.Posix.Internal import fcntl  #10 (line in Coconut source)
from prelude.System.Posix.Internal import system_call  #10 (line in Coconut source)
from prelude.System.Posix.Internal import system_call_  #10 (line in Coconut source)


class _coconut_union_Advice(_coconut.union_base):  #13 (line in Coconut source)
    """
    data Advice = AdviceNormal | AdviceRandom | AdviceSequential | AdviceWillNeed
                | AdviceDontNeed | AdviceNoReuse
    """  #17 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    if TYPE_CHECKING:  #13 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AdviceNormal], _coconut.typing.Type[AdviceRandom], _coconut.typing.Type[AdviceSequential], _coconut.typing.Type[AdviceWillNeed], _coconut.typing.Type[AdviceDontNeed], _coconut.typing.Type[AdviceNoReuse]], ...]]'  #13 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Advice]]'  #13 (line in Coconut source)
    else:  #13 (line in Coconut source)
        _coconut_union_variants = ('AdviceNormal', 'AdviceRandom', 'AdviceSequential', 'AdviceWillNeed', 'AdviceDontNeed', 'AdviceNoReuse')  #13 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Advice = _coconut.class_named(_coconut_py_str('Advice'))(_coconut_union_Advice)  #13 (line in Coconut source)
class AdviceNormal(_coconut_union_Advice, _coconut.collections.namedtuple("AdviceNormal", ()), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ()  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

class AdviceRandom(_coconut_union_Advice, _coconut.collections.namedtuple("AdviceRandom", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class AdviceSequential(_coconut_union_Advice, _coconut.collections.namedtuple("AdviceSequential", ()), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

class AdviceWillNeed(_coconut_union_Advice, _coconut.collections.namedtuple("AdviceWillNeed", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

class AdviceDontNeed(_coconut_union_Advice, _coconut.collections.namedtuple("AdviceDontNeed", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class AdviceNoReuse(_coconut_union_Advice, _coconut.collections.namedtuple("AdviceNoReuse", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)



if TYPE_CHECKING:  #13 (line in Coconut source)
    Advice: _coconut.typing.TypeAlias = AdviceNormal | AdviceRandom | AdviceSequential | AdviceWillNeed | AdviceDontNeed | AdviceNoReuse  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _coconut_union_Advice.__union_variants__ = (AdviceNormal, AdviceRandom, AdviceSequential, AdviceWillNeed, AdviceDontNeed, AdviceNoReuse)  #13 (line in Coconut source)
    _coconut_union_Advice.__union__ = _coconut_union_Advice  #13 (line in Coconut source)
    Advice = _coconut_union_Advice  #13 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    def _constant(advice: Advice) -> int:  #26 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #26 (line in Coconut source)
            if _coconut.isinstance(advice, AdviceNormal) or _coconut.isinstance(advice, AdviceRandom) or _coconut.isinstance(advice, AdviceSequential) or _coconut.isinstance(advice, AdviceWillNeed) or _coconut.isinstance(advice, AdviceDontNeed) or _coconut.isinstance(advice, AdviceNoReuse):  #26 (line in Coconut source)
                pass  #26 (line in Coconut source)
            else:  #26 (line in Coconut source)
                _coconut.match_must_be_total(advice)  #26 (line in Coconut source)
        if _coconut.isinstance(advice, AdviceNormal):  #28 (line in Coconut source)
            return _os.POSIX_FADV_NORMAL  #28 (line in Coconut source)
        if _coconut.isinstance(advice, AdviceRandom):  #29 (line in Coconut source)
            return _os.POSIX_FADV_RANDOM  #29 (line in Coconut source)
        if _coconut.isinstance(advice, AdviceSequential):  #30 (line in Coconut source)
            return _os.POSIX_FADV_SEQUENTIAL  #30 (line in Coconut source)
        if _coconut.isinstance(advice, AdviceWillNeed):  #31 (line in Coconut source)
            return _os.POSIX_FADV_WILLNEED  #31 (line in Coconut source)
        if _coconut.isinstance(advice, AdviceDontNeed):  #32 (line in Coconut source)
            return _os.POSIX_FADV_DONTNEED  #32 (line in Coconut source)
        if _coconut.isinstance(advice, AdviceNoReuse):  #33 (line in Coconut source)
            return _os.POSIX_FADV_NOREUSE  #33 (line in Coconut source)


        raise _coconut.NotImplementedError  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    @_coconut_match_params('1 advice', {"advice": 'Advice', "return": 'int'})  #26 (line in Coconut source)
    def _constant(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #26 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #26 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
        if not _coconut_match_check_0:  #28 (line in Coconut source)
            if _coconut_match_args_len == 1:  #28 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #28 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, AdviceNormal):  #28 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is AdviceNormal and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, AdviceNormal, 'AdviceNormal', 0)  #28 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #28 (line in Coconut source)
                        if not _coconut_match_kwargs:  #28 (line in Coconut source)
                            _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)

                return _os.POSIX_FADV_NORMAL  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            if _coconut_match_args_len == 1:  #29 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #29 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, AdviceRandom):  #29 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is AdviceRandom and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, AdviceRandom, 'AdviceRandom', 0)  #29 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #29 (line in Coconut source)
                        if not _coconut_match_kwargs:  #29 (line in Coconut source)
                            _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)

                return _os.POSIX_FADV_RANDOM  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #30 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, AdviceSequential):  #30 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is AdviceSequential and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, AdviceSequential, 'AdviceSequential', 0)  #30 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #30 (line in Coconut source)
                        if not _coconut_match_kwargs:  #30 (line in Coconut source)
                            _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)

                return _os.POSIX_FADV_SEQUENTIAL  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            if _coconut_match_args_len == 1:  #31 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #31 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, AdviceWillNeed):  #31 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is AdviceWillNeed and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, AdviceWillNeed, 'AdviceWillNeed', 0)  #31 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #31 (line in Coconut source)
                        if not _coconut_match_kwargs:  #31 (line in Coconut source)
                            _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)

                return _os.POSIX_FADV_WILLNEED  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            if _coconut_match_args_len == 1:  #32 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #32 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, AdviceDontNeed):  #32 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is AdviceDontNeed and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, AdviceDontNeed, 'AdviceDontNeed', 0)  #32 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #32 (line in Coconut source)
                        if not _coconut_match_kwargs:  #32 (line in Coconut source)
                            _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)

                return _os.POSIX_FADV_DONTNEED  #32 (line in Coconut source)

        if not _coconut_match_check_0:  #33 (line in Coconut source)
            if _coconut_match_args_len == 1:  #33 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #33 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, AdviceNoReuse):  #33 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is AdviceNoReuse and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, AdviceNoReuse, 'AdviceNoReuse', 0)  #33 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #33 (line in Coconut source)
                        if not _coconut_match_kwargs:  #33 (line in Coconut source)
                            _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)

                return _os.POSIX_FADV_NOREUSE  #33 (line in Coconut source)



        if _coconut_match_check_0 is False:  #26 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _constant', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)




def _advise(fd: int, offset: int, length: int, advice: Advice) -> None:  #36 (line in Coconut source)
    if hasattr(_os, "posix_fadvise"):  #37 (line in Coconut source)
        _os.posix_fadvise(fd, offset, length, _constant(advice))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advise)  #36 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def fileAdvise(fd: int, offset: int, length: int, advice: Advice) -> IO[Unit]:  #41 (line in Coconut source)
    """
    fileAdvise :: Fd -> FileOffset -> FileOffset -> Advice -> IO ()
    -- says how part of a file will be read, or all that's after the offset if
    --  length is 0; it changes only how fast that is, and does nothing where
    --  the system can't be told
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("fileAdvise", lambda: _advise(fd, offset, length, advice))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileAdvise)  #41 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def fileAllocate(fd: int, offset: int, length: int) -> IO[Unit]:  #51 (line in Coconut source)
    """
    fileAllocate :: Fd -> FileOffset -> FileOffset -> IO ()
    -- makes sure that there's space on the disk for part of a file
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("fileAllocate", lambda: _os.posix_fallocate(fd, offset, length))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileAllocate)  #51 (line in Coconut source)


def _is_cached(fd: int) -> bool:  #59 (line in Coconut source)
    return fcntl.fcntl(fd, fcntl.F_GETFL) & _os.O_DIRECT == 0  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_cached)  #59 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def fileGetCaching(fd: int) -> IO[bool]:  #63 (line in Coconut source)
    """
    fileGetCaching :: Fd -> IO Bool
    -- whether the system keeps what's read and written in memory; macOS can't
    --  say, which is an IOError
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("fileGetCaching", lambda: _is_cached(fd))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileGetCaching)  #63 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _set_caching(fd: int, on: bool) -> T.Any:  #72 (line in Coconut source)
    if hasattr(_os, "O_DIRECT"):  #73 (line in Coconut source)
        flags = fcntl.fcntl(fd, fcntl.F_GETFL)  #74 (line in Coconut source)
        return _coconut_tail_call_of(fcntl.fcntl)(  #75 (line in Coconut source)
            fd, fcntl.F_SETFL, flags & ~_os.O_DIRECT if on else flags | _os.O_DIRECT)  #76 (line in Coconut source)
    if hasattr(fcntl, "F_NOCACHE"):  #78 (line in Coconut source)
        return _coconut_tail_call_of(fcntl.fcntl)(fd, fcntl.F_NOCACHE, 0 if on else 1)  #79 (line in Coconut source)
    raise _unsupported("fileSetCaching")  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_caching)  #72 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def fileSetCaching(fd: int, on: bool) -> IO[Unit]:  #83 (line in Coconut source)
    """
    fileSetCaching :: Fd -> Bool -> IO ()
    -- without it, Linux wants reads and writes to be of whole blocks
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("fileSetCaching", lambda: _set_caching(fd, on))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileSetCaching)  #83 (line in Coconut source)


__all__ = [  #91 (line in Coconut source)
    "Advice",  #92 (line in Coconut source)
    "AdviceDontNeed",  #93 (line in Coconut source)
    "AdviceNoReuse",  #94 (line in Coconut source)
    "AdviceNormal",  #95 (line in Coconut source)
    "AdviceRandom",  #96 (line in Coconut source)
    "AdviceSequential",  #97 (line in Coconut source)
    "AdviceWillNeed",  #98 (line in Coconut source)
    "fileAdvise",  #99 (line in Coconut source)
    "fileAllocate",  #100 (line in Coconut source)
    "fileGetCaching",  #101 (line in Coconut source)
    "fileSetCaching"]  #102 (line in Coconut source)
