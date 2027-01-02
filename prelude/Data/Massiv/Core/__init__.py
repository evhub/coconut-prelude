#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x937c2784

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Massiv/Core/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Core: the type of arrays, and how they're computed.

An array has a representation, which says what it is and what show calls it. A manifest one
(P, U, S, B, BN) has its elements in memory. They're all the same in Python, and B is the one to
take if nothing else says so. The others are delayed: D is a function from indices to elements, DW
one that has an easier function for what's inside of it, DL what's put together from other arrays,
and DS a stream of elements, whose number isn't known before all of them are there.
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



import os as _os  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import liftA2  #14 (line in Coconut source)
from prelude.base.classes import mappend  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.show import showParen  #15 (line in Coconut source)
from prelude.base.show import show  #15 (line in Coconut source)
from prelude.base.show import showsPrec  #15 (line in Coconut source)
from prelude.base.show import showString  #15 (line in Coconut source)
from prelude.Data.Massiv.Core import Index as _Index  #16 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Massiv.Core.Index")  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Massiv.Core.Index import *  # NOQA (re-exported)  #17 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #17 (line in Coconut source)


# How to compute:


class _coconut_union_Comp(_coconut.union_base):  #23 (line in Coconut source)
    """
    data Comp = Seq | ParOn [Int] | ParN Word16
    -- Par is for as many threads as there are processors. In Python, threads only make things
    --  faster if the elements wait for something, or there's no global interpreter lock
    """  #28 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Seq], _coconut.typing.Type[ParOn], _coconut.typing.Type[ParN]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Comp]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('Seq', 'ParOn', 'ParN')  #23 (line in Coconut source)

    if TYPE_CHECKING:  #34 (line in Coconut source)
        @_coconut_tco  #34 (line in Coconut source)
        def __showsPrec__(self: Comp, d: int) -> _coconut.typing.Callable[[str], str]:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #34 (line in Coconut source)
                if _coconut.isinstance(self, Seq) or _coconut.isinstance(self, ParN) or _coconut.isinstance(self, ParOn):  #34 (line in Coconut source)
                    pass  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #34 (line in Coconut source)
            if _coconut.isinstance(self, Seq):  #36 (line in Coconut source)
                return showString("Seq")  #36 (line in Coconut source)
            if _coconut.isinstance(self, ParN):  #37 (line in Coconut source)
                n = self.workers  #37 (line in Coconut source)
                return showParen(d > 10, showString(f"ParN {n}"))  #37 (line in Coconut source)
            if _coconut.isinstance(self, ParOn):  #38 (line in Coconut source)
                cores = self.cores  #38 (line in Coconut source)
                return (showParen(d > 10, showString(f"ParOn {show(list(cores))}")) if cores  #39 (line in Coconut source)
                    else showString("Par"))  #40 (line in Coconut source)

            raise _coconut.NotImplementedError  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        @_coconut_tco  #34 (line in Coconut source)
        @_coconut_match_params('1 self, d', {"d": 'int', "return": '_coconut.typing.Callable[[str], str]'}, classdict=_coconut.locals())  #34 (line in Coconut source)
        def __showsPrec__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #34 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #34 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
            if not _coconut_match_check_0:  #36 (line in Coconut source)
                if _coconut_match_args_len == 2:  #36 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Seq if TYPE_CHECKING or _coconut_type(Seq) is _coconut_type else _coconut_checkable(Seq)):  #36 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Seq and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Seq, 'Seq', 0)  #36 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)

                    return _coconut_tail_call_of(showString)("Seq")  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #37 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #37 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, ParN if TYPE_CHECKING or _coconut_type(ParN) is _coconut_type else _coconut_checkable(ParN)):  #37 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ParN and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, ParN, 'ParN', 1)  #37 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_3  #37 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #37 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_4[0]  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    n = _coconut_match_set_name_n  #37 (line in Coconut source)
                    d = _coconut_match_set_name_d  #37 (line in Coconut source)

                    return _coconut_tail_call_of(showParen)(d > 10, showString(f"ParN {n}"))  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #38 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, ParOn if TYPE_CHECKING or _coconut_type(ParOn) is _coconut_type else _coconut_checkable(ParOn)):  #38 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is ParOn and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, ParOn, 'ParOn', 1)  #38 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_6  #38 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #38 (line in Coconut source)
                            _coconut_match_set_name_cores = _coconut_match_temp_7[0]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    cores = _coconut_match_set_name_cores  #38 (line in Coconut source)
                    d = _coconut_match_set_name_d  #38 (line in Coconut source)

                    if cores:  #39 (line in Coconut source)
                        return _coconut_tail_call_of(showParen)(d > 10, showString(f"ParOn {show(list(cores))}"))  #39 (line in Coconut source)
                    return _coconut_tail_call_of(showString)("Par")  #40 (line in Coconut source)


            if _coconut_match_check_0 is False:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __showsPrec__', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)




    def __mempty__(self: Comp) -> Comp:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)
        return Seq()  #43 (line in Coconut source)


    def __mappend__(self: Comp, other: Comp) -> Comp:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
        return (other if self == Seq()  #46 (line in Coconut source)
            else self if other == Seq()  #47 (line in Coconut source)
            else ParN(max(numWorkers(self), numWorkers(other))))  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #23 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Comp = _coconut.class_named(_coconut_py_str('Comp'))(_coconut_union_Comp)  #23 (line in Coconut source)
class Seq(_coconut_union_Comp, _coconut.collections.namedtuple("Seq", ()), _coconut.union_variant):  #29 (line in Coconut source)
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

class ParOn(_coconut_union_Comp, _coconut.NamedTuple("ParOn", [("cores", '_coconut.typing.Sequence[int]')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('cores',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        cores: _coconut.typing.Sequence[int]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cores,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cores',))  #30 (line in Coconut source)
class ParN(_coconut_union_Comp, _coconut.NamedTuple("ParN", [("workers", 'int')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('workers',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        workers: int  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (workers,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('workers',))  #31 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    Comp: _coconut.typing.TypeAlias = Seq | ParOn | ParN  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_Comp.__union_variants__ = (Seq, ParOn, ParN)  #23 (line in Coconut source)
    _coconut_union_Comp.__union__ = _coconut_union_Comp  #23 (line in Coconut source)
    Comp = _coconut_union_Comp  #23 (line in Coconut source)

Par: Comp = ParOn(())  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def numWorkers(comp: Comp) -> int:  #55 (line in Coconut source)
        """How many threads to use."""  #55 (line in Coconut source)

        if _coconut.isinstance(comp, Seq):  #58 (line in Coconut source)
            return 1  #58 (line in Coconut source)
        if _coconut.isinstance(comp, ParN):  #59 (line in Coconut source)
            n = comp.workers  #59 (line in Coconut source)
            if n > 0:  #59 (line in Coconut source)
                return n  #59 (line in Coconut source)
        if _coconut.isinstance(comp, ParOn):  #60 (line in Coconut source)
            cores = comp.cores  #60 (line in Coconut source)
            if cores:  #60 (line in Coconut source)
                return len(cores)  #60 (line in Coconut source)
        return (1 if (__coconut_none_coalesce_0__ := _os.cpu_count()) is None else __coconut_none_coalesce_0__)  #61 (line in Coconut source)


else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('1 comp', {"comp": 'Comp', "return": 'int'})  #55 (line in Coconut source)
    def numWorkers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """How many threads to use."""  #55 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        if not _coconut_match_check_1:  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Seq if TYPE_CHECKING or _coconut_type(Seq) is _coconut_type else _coconut_checkable(Seq)):  #58 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Seq and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, Seq, 'Seq', 0)  #58 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_1 = True  #58 (line in Coconut source)
            if _coconut_match_check_1:  #58 (line in Coconut source)

                return 1  #58 (line in Coconut source)

        if not _coconut_match_check_1:  #59 (line in Coconut source)
            if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ParN if TYPE_CHECKING or _coconut_type(ParN) is _coconut_type else _coconut_checkable(ParN)):  #59 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is ParN and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, ParN, 'ParN', 1)  #59 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #59 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_11[0]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_1 = True  #59 (line in Coconut source)
            if _coconut_match_check_1:  #59 (line in Coconut source)
                n = _coconut_match_set_name_n  #59 (line in Coconut source)
                if n > 0:  #59 (line in Coconut source)

                    return n  #59 (line in Coconut source)
                else:  #59 (line in Coconut source)
                    _coconut_match_check_1 = False  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, ParOn if TYPE_CHECKING or _coconut_type(ParOn) is _coconut_type else _coconut_checkable(ParOn)):  #60 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is ParOn and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, ParOn, 'ParOn', 1)  #60 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_cores = _coconut_match_temp_13[0]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                cores = _coconut_match_set_name_cores  #60 (line in Coconut source)
                if cores:  #60 (line in Coconut source)

                    return _coconut_tail_call_of(len)(cores)  #60 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut_match_check_1 = False  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)

                return (1 if (__coconut_none_coalesce_0__ := _os.cpu_count()) is None else __coconut_none_coalesce_0__)  #61 (line in Coconut source)



        if _coconut_match_check_1 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def numWorkers', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




class Representation(_coconut.NamedTuple("Representation", [("name", 'str')])):  #64 (line in Coconut source)
    """Haskell's types of arrays: P, U, S, B, BN, D, DW, DL, DS, and DI."""  #65 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('name',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        name: str  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

    def __repr__(self) -> str:  #66 (line in Coconut source)
        return self.name  #66 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def __showsPrec__(self, _d: int) -> _coconut.typing.Callable[[str], str]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(showString)(self.name)  #67 (line in Coconut source)


    @property  #69 (line in Coconut source)
    def isManifest(self) -> bool:  #70 (line in Coconut source)
        return not self.name.startswith("D")  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #70 (line in Coconut source)

P = Representation("P")  #73 (line in Coconut source)
U = Representation("U")  #74 (line in Coconut source)
S = Representation("S")  #75 (line in Coconut source)
B = Representation("B")  #76 (line in Coconut source)
BN = Representation("BN")  #77 (line in Coconut source)
D = Representation("D")  #78 (line in Coconut source)
DW = Representation("DW")  #79 (line in Coconut source)
DL = Representation("DL")  #80 (line in Coconut source)
DS = Representation("DS")  #81 (line in Coconut source)
DI = Representation("DI")  #82 (line in Coconut source)


# Arrays:


_coconut_typevar_Ix_0 = _coconut.typing.TypeVar("_coconut_typevar_Ix_0", infer_variance=True)  #88 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #88 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #179 (line in Coconut source)
class Array(_coconut.typing.Generic[_coconut_typevar_Ix_0, _coconut_typevar_E_0]):  #88 (line in Coconut source)
    """
    data family Array r ix e
    -- an array of elements of the type E, with indices of the type Ix. arr[i, j] is an
    --  element (Haskell's arr ! i :. j), and arithmetic goes element by element
    """  #93 (line in Coconut source)

    # An array has one or two ways to get its elements, and one that's manifest has both: a
    # function from an index, and one (without arguments) that gives all of them in order. Going
    # from one array to the next by the second is much faster, as long as the order stays the same.
    def __init__(  #98 (line in Coconut source)
        self,  #99 (line in Coconut source)
        representation: Representation,  #100 (line in Coconut source)
        comp: Comp,  #101 (line in Coconut source)
        sz: _coconut.typing.Optional[Sz],  #102 (line in Coconut source)
        at: _coconut.typing.Optional[(_coconut.typing.Callable[[T.Any], T.Any])],  #103 (line in Coconut source)
        elements: _coconut.typing.Optional[(_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]])],  #104 (line in Coconut source)
        values: _coconut.typing.Optional[T.Tuple[T.Any, ...]]=None):  #105 (line in Coconut source)
        self.representation = representation  #107 (line in Coconut source)
        self.comp = comp  #108 (line in Coconut source)
        self._sz = sz  #109 (line in Coconut source)
        self._at = at  #110 (line in Coconut source)
        self._elements = elements  #111 (line in Coconut source)
        self._values = values  #112 (line in Coconut source)


    @property  #114 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def size(self) -> Sz:  #115 (line in Coconut source)
        if (__coconut_none_coalesce_1__ := self._sz) is None:  #115 (line in Coconut source)
            return _coconut_tail_call_of(Sz)(len(self.values))  #115 (line in Coconut source)
        return __coconut_none_coalesce_1__  #115 (line in Coconut source)


    @property  #117 (line in Coconut source)
    def values(self) -> T.Tuple[_coconut_typevar_E_0, ...]:  #118 (line in Coconut source)
        """All elements, which are kept."""  #119 (line in Coconut source)
        if self._values is None:  #120 (line in Coconut source)
            self._values = tuple(self.elements())  # NOQA (a cache)  #121 (line in Coconut source)
        return (() if (__coconut_none_coalesce_2__ := self._values) is None else __coconut_none_coalesce_2__)  #122 (line in Coconut source)


    @property  #124 (line in Coconut source)
    def isManifest(self) -> bool:  #125 (line in Coconut source)
        return self.representation.isManifest  #125 (line in Coconut source)


    @property  #127 (line in Coconut source)
    def isPull(self) -> bool:  #128 (line in Coconut source)
        """Whether single elements can be found without all others."""  #129 (line in Coconut source)
        return self._at is not None  #130 (line in Coconut source)


    @_coconut_tco  #132 (line in Coconut source)
    def elements(self) -> _coconut.typing.Iterable[_coconut_typevar_E_0]:  #132 (line in Coconut source)
        """All elements in order, calculated as they're needed."""  #133 (line in Coconut source)
        if self._values is not None:  #135 (line in Coconut source)
            return self._values  #135 (line in Coconut source)
        if self._elements is not None:  #136 (line in Coconut source)
            return _coconut_tail_call_of(self._elements)()  #136 (line in Coconut source)
        return _coconut_tail_call_of(map)(self.at, indices(self.size))  #137 (line in Coconut source)


    @_coconut_tco  #140 (line in Coconut source)
    def at(self, ix: T.Any) -> _coconut_typevar_E_0:  #140 (line in Coconut source)
        """An element, without checking the index."""  #141 (line in Coconut source)
        if self._values is None and self._at is not None:  #143 (line in Coconut source)
            return _coconut_tail_call_of(self._at)(ix)  #143 (line in Coconut source)
        return self.values[ix if (isinstance)(ix, int) else toLinearIndex(self.size, ix)]  #144 (line in Coconut source)


    @_coconut_tco  #147 (line in Coconut source)
    def __getitem__(self, ix: _coconut_typevar_Ix_0) -> _coconut_typevar_E_0:  #147 (line in Coconut source)
        if not isSafeIndex(self.size, ix):  #148 (line in Coconut source)
            raise IndexOutOfBoundsException(self.size, ix)  #149 (line in Coconut source)
        return _coconut_tail_call_of(self.at)(ix)  #150 (line in Coconut source)


    @_coconut_tco  #152 (line in Coconut source)
    def __iter__(self) -> T.Iterator[_coconut_typevar_E_0]:  #152 (line in Coconut source)
        return _coconut_tail_call_of(iter)(self.elements())  #152 (line in Coconut source)

    def __len__(self) -> int:  #153 (line in Coconut source)
        return self.size.totalElem  #153 (line in Coconut source)

    def __contains__(self, x: object) -> bool:  #154 (line in Coconut source)
        return T.cast(T.Any, x) in self.elements()  #154 (line in Coconut source)

    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_E_0]:  #155 (line in Coconut source)
        return self.values  #155 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #157 (line in Coconut source)
        return ((isinstance)(other, Array)  #158 (line in Coconut source)
            and self.size == other.size  #159 (line in Coconut source)
            and self.values == other.values)  #160 (line in Coconut source)


    @_coconut_tco  #163 (line in Coconut source)
    def __hash__(self) -> int:  #163 (line in Coconut source)
        return _coconut_tail_call_of(hash)((tuple(self.size), self.values))  #163 (line in Coconut source)


    def __lt__(self, other: Array[T.Any, T.Any]) -> bool:  #165 (line in Coconut source)
        return (tuple(self.size), self.values) < (tuple(other.size), other.values)  #166 (line in Coconut source)


    @_coconut_tco  #168 (line in Coconut source)
    def __repr__(self) -> str:  #168 (line in Coconut source)
        return _coconut_tail_call_of(show)(self)  #168 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #170 (line in Coconut source)
        return lambda rest: "".join([  #171 (line in Coconut source)
            "(" if d > 0 else "",  #172 (line in Coconut source)
            f"Array {self.representation} {showsPrec(11, self.comp)('')}",  #173 (line in Coconut source)
            f" ({self.size})\n  {_laid_out(tuple(self.size), self.values, '  ')}",  #174 (line in Coconut source)
            "\n)" if d > 0 else "",  #175 (line in Coconut source)
            rest])  #176 (line in Coconut source)


    @_coconut_tco  #179 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_F_0]) -> Array[_coconut_typevar_Ix_0, _coconut_typevar_F_0]:  #179 (line in Coconut source)
        return _coconut_tail_call_of(mapped)(func, self)  #179 (line in Coconut source)


    @_coconut_tco  #181 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]) -> T.Any:  #181 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda xs: manifest(B, self.comp, self.size, xs), reduce(  #182 (line in Coconut source)
            _coconut_lambda_partial(liftA2, lambda xs, x: (*xs, x)), map(func, self.elements()), pure(())))  #183 (line in Coconut source)

    # Arithmetic:


    @_coconut_tco  #188 (line in Coconut source)
    def _with(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], other: T.Any) -> Array[_coconut_typevar_Ix_0, T.Any]:  #188 (line in Coconut source)
        if (isinstance)(other, Array):  #190 (line in Coconut source)
            return _coconut_tail_call_of(zipped)(func, self, other)  #189 (line in Coconut source)
        return _coconut_tail_call_of(mapped)(_coconut_complex_partial(func, {1: other}, 2, ()), self)  #191 (line in Coconut source)


    @_coconut_tco  #194 (line in Coconut source)
    def __add__(self, other: T.Any) -> Array[_coconut_typevar_Ix_0, T.Any]:  #194 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.add), other)  #194 (line in Coconut source)

    @_coconut_tco  #195 (line in Coconut source)
    def __sub__(self, other: T.Any) -> Array[_coconut_typevar_Ix_0, T.Any]:  #195 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut_minus), other)  #195 (line in Coconut source)

    @_coconut_tco  #196 (line in Coconut source)
    def __mul__(self, other: T.Any) -> Array[_coconut_typevar_Ix_0, T.Any]:  #196 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mul), other)  #196 (line in Coconut source)

    @_coconut_tco  #197 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> Array[_coconut_typevar_Ix_0, T.Any]:  #197 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.truediv), other)  #197 (line in Coconut source)

    @_coconut_tco  #198 (line in Coconut source)
    def __pow__(self, n: T.Any) -> Array[_coconut_typevar_Ix_0, T.Any]:  #198 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.pow), n)  #198 (line in Coconut source)

    @_coconut_tco  #199 (line in Coconut source)
    def __radd__(self, x: T.Any) -> Array[_coconut_typevar_Ix_0, T.Any]:  #199 (line in Coconut source)
        return _coconut_tail_call_of(mapped)((_coconut_left_section(_coconut.operator.add, x)), self)  #199 (line in Coconut source)

    @_coconut_tco  #200 (line in Coconut source)
    def __rsub__(self, x: T.Any) -> Array[_coconut_typevar_Ix_0, T.Any]:  #200 (line in Coconut source)
        return _coconut_tail_call_of(mapped)(lambda y: x - y, self)  #200 (line in Coconut source)

    @_coconut_tco  #201 (line in Coconut source)
    def __rmul__(self, x: T.Any) -> Array[_coconut_typevar_Ix_0, T.Any]:  #201 (line in Coconut source)
        return _coconut_tail_call_of(mapped)((_coconut_left_section(_coconut.operator.mul, x)), self)  #201 (line in Coconut source)

    @_coconut_tco  #202 (line in Coconut source)
    def __rtruediv__(self, x: T.Any) -> Array[_coconut_typevar_Ix_0, T.Any]:  #202 (line in Coconut source)
        return _coconut_tail_call_of(mapped)((_coconut_left_section(_coconut.operator.truediv, x)), self)  #202 (line in Coconut source)

    @_coconut_tco  #203 (line in Coconut source)
    def __neg__(self) -> Array[_coconut_typevar_Ix_0, T.Any]:  #203 (line in Coconut source)
        return _coconut_tail_call_of(mapped)(lambda y: -T.cast(T.Any, y), self)  #203 (line in Coconut source)

    @_coconut_tco  #204 (line in Coconut source)
    def __abs__(self) -> Array[_coconut_typevar_Ix_0, T.Any]:  #204 (line in Coconut source)
        return _coconut_tail_call_of(mapped)(lambda y: abs(T.cast(T.Any, y)), self)  #204 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #204 (line in Coconut source)

_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #207 (line in Coconut source)
if TYPE_CHECKING:  #207 (line in Coconut source)
    Vector = _coconut.TypeAliasType("Vector", 'Array[int, _coconut_typevar_E_1]', type_params=(_coconut_typevar_E_1,))  # type: _coconut.typing.TypeAlias  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    Vector = _coconut_type_alias('Vector', 'Array[int, _coconut_typevar_E_1]', _coconut.globals(), None, None, (_coconut_typevar_E_1,))  #207 (line in Coconut source)

_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #208 (line in Coconut source)
if TYPE_CHECKING:  #208 (line in Coconut source)
    Matrix = _coconut.TypeAliasType("Matrix", 'Array[(_coconut.typing.Tuple[int, int]), _coconut_typevar_E_2]', type_params=(_coconut_typevar_E_2,))  # type: _coconut.typing.TypeAlias  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    Matrix = _coconut_type_alias('Matrix', 'Array[(_coconut.typing.Tuple[int, int]), _coconut_typevar_E_2]', _coconut.globals(), None, None, (_coconut_typevar_E_2,))  #208 (line in Coconut source)



if TYPE_CHECKING:  #211 (line in Coconut source)
    def _laid_out(dims: Dims, values: T.Tuple[T.Any, ...], indent: str) -> str:  #211 (line in Coconut source)
        """The elements as show has them, in nested brackets."""  #211 (line in Coconut source)

        if not values:  #214 (line in Coconut source)
            return "[  ]"  #214 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((dims,)))  #215 (line in Coconut source)
        if _coconut.isinstance(dims, _coconut.abc.Sequence) and not _coconut.isinstance(dims, (_coconut.str, _coconut.bytes)) and _coconut.len(dims) == 1:  #215 (line in Coconut source)
            return f"[ {', '.join([showsPrec(0, x)('') for x in values])} ]"  #215 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((dims,)))  #216 (line in Coconut source)
        _coconut_case_item_0 = dims  #216 (line in Coconut source)
        if _coconut.bool():  #216 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #216 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #216 (line in Coconut source)
            n = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #216 (line in Coconut source)
            _coconut_case_dims_0 = _coconut.list(_coconut_case_item_0)[1:]  #216 (line in Coconut source)
            _coconut_where_between_0, _coconut_where_step_0 = f"\n{indent}, ", len(values) // n  #217 (line in Coconut source)
            _coconut_where_rows_0 = [  #218 (line in Coconut source)
                _laid_out(tuple(_coconut_case_dims_0), values[i:i + _coconut_where_step_0], indent + "  ")  #219 (line in Coconut source)
                for i in range(0, len(values), _coconut_where_step_0)]  #220 (line in Coconut source)


            # Making them:


            return f"[ {_coconut_where_between_0.join(_coconut_where_rows_0)}\n{indent}]"  #216 (line in Coconut source)

        raise _coconut.NotImplementedError  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    @_coconut_match_params('1 dims, values, indent', {"dims": 'Dims', "values": 'T.Tuple[T.Any, ...]', "indent": 'str', "return": 'str'})  #211 (line in Coconut source)
    def _laid_out(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        """The elements as show has them, in nested brackets."""  #211 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        if not _coconut_match_check_2:  #214 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("values" not in _coconut_match_kwargs):  #214 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_args[1]  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_2 = True  #214 (line in Coconut source)
            if _coconut_match_check_2:  #214 (line in Coconut source)
                values = _coconut_match_set_name_values  #214 (line in Coconut source)
                if not values:  #214 (line in Coconut source)

                    return "[  ]"  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_2 = False  #214 (line in Coconut source)

        if not _coconut_match_check_2:  #215 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("values" not in _coconut_match_kwargs):  #215 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #215 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_args[1]  #215 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 1):  #215 (line in Coconut source)
                    if not _coconut_match_kwargs:  #215 (line in Coconut source)
                        _coconut_match_check_2 = True  #215 (line in Coconut source)
            if _coconut_match_check_2:  #215 (line in Coconut source)
                values = _coconut_match_set_name_values  #215 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #215 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_,), values, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)

                return f"[ {', '.join([showsPrec(0, x)('') for x in values])} ]"  #215 (line in Coconut source)

        if not _coconut_match_check_2:  #216 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("values" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("indent" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #216 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #216 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("values")  #216 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("indent")  #216 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_15) >= 1:  #216 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_15[0]  #216 (line in Coconut source)
                        _coconut_match_set_name_values = _coconut_match_temp_16  #216 (line in Coconut source)
                        _coconut_match_set_name_indent = _coconut_match_temp_17  #216 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_15[1:]  #216 (line in Coconut source)
                        _coconut_match_set_name_dims = _coconut_match_temp_18  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_2 = True  #216 (line in Coconut source)
            if _coconut_match_check_2:  #216 (line in Coconut source)
                n = _coconut_match_set_name_n  #216 (line in Coconut source)
                dims = _coconut_match_set_name_dims  #216 (line in Coconut source)
                values = _coconut_match_set_name_values  #216 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #216 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #216 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((n, *dims), values, indent)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #216 (line in Coconut source)

                _coconut_where_between_0, _coconut_where_step_0 = f"\n{indent}, ", len(values) // n  #217 (line in Coconut source)
                _coconut_where_rows_0 = [_laid_out(tuple(dims), values[i:i + _coconut_where_step_0], indent + "  ")  #219 (line in Coconut source)
                    for i in range(0, len(values), _coconut_where_step_0)]  #220 (line in Coconut source)





                return f"[ {_coconut_where_between_0.join(_coconut_where_rows_0)}\n{indent}]"  #216 (line in Coconut source)


        if _coconut_match_check_2 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _laid_out', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




def manifest(  #227 (line in Coconut source)
    rep: Representation,  #228 (line in Coconut source)
    comp: Comp,  #229 (line in Coconut source)
    sz: SomeSize,  #230 (line in Coconut source)
    values: _coconut.typing.Iterable[T.Any]  #231 (line in Coconut source)
    ) -> Array[T.Any, T.Any]:  #232 (line in Coconut source)
    """An array that's in memory."""  #233 (line in Coconut source)
    return Array(rep if rep.isManifest else B, comp, toSz(sz), None, None, tuple(values))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manifest)  #227 (line in Coconut source)


def pulled(  #237 (line in Coconut source)
    comp: Comp,  #238 (line in Coconut source)
    sz: SomeSize,  #239 (line in Coconut source)
    at: _coconut.typing.Callable[[T.Any], T.Any],  #240 (line in Coconut source)
    elements: _coconut.typing.Optional[(_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]])]=None  #241 (line in Coconut source)
    ) -> Array[T.Any, T.Any]:  #242 (line in Coconut source)
    """An array from a function of an index, and perhaps a faster way to get all elements."""  #243 (line in Coconut source)
    return Array(D, comp, toSz(sz), at, elements)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pulled)  #237 (line in Coconut source)


def pushed(comp: Comp, sz: SomeSize, elements: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]) -> Array[T.Any, T.Any]:  #247 (line in Coconut source)
    """An array whose elements are only known one after another."""  #248 (line in Coconut source)
    return Array(DL, comp, toSz(sz), None, elements)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushed)  #247 (line in Coconut source)


def streamed(  #252 (line in Coconut source)
    elements: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]],  #253 (line in Coconut source)
    comp: Comp=Seq(),  #254 (line in Coconut source)
    sz: _coconut.typing.Optional[Sz]=None  #255 (line in Coconut source)
    ) -> Array[int, T.Any]:  #256 (line in Coconut source)
    """A vector of any length, which could also be infinite as long as only some of it is taken."""  #257 (line in Coconut source)
    return Array(DS, comp, sz, None, elements)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamed)  #252 (line in Coconut source)


_coconut_typevar_Ix_1 = _coconut.typing.TypeVar("_coconut_typevar_Ix_1", infer_variance=True)  #261 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #261 (line in Coconut source)

def relabeled(rep: Representation, arr: Array[_coconut_typevar_Ix_1, _coconut_typevar_E_3]) -> Array[_coconut_typevar_Ix_1, _coconut_typevar_E_3]:  #261 (line in Coconut source)
    """The same array, as another kind of delayed array."""  #262 (line in Coconut source)
    return Array(rep, arr.comp, arr._sz, arr._at, arr._elements, arr._values)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relabeled)  #261 (line in Coconut source)


_coconut_typevar_Ix_2 = _coconut.typing.TypeVar("_coconut_typevar_Ix_2", infer_variance=True)  #266 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #266 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #266 (line in Coconut source)

def mapped(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0], arr: Array[_coconut_typevar_Ix_2, _coconut_typevar_A_0]) -> Array[_coconut_typevar_Ix_2, _coconut_typevar_B_0]:  #266 (line in Coconut source)
    return Array(  #267 (line in Coconut source)
        DS if arr.representation == DS else D,  #268 (line in Coconut source)
        arr.comp,  #269 (line in Coconut source)
        arr._sz,  #270 (line in Coconut source)
        (lambda ix: func(arr.at(ix))) if arr.isPull or arr.isManifest else None,  #271 (line in Coconut source)
        lambda: map(func, arr.elements()))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapped)  #266 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def zipped(  #276 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #277 (line in Coconut source)
    *arrs: Array[T.Any, T.Any]  #278 (line in Coconut source)
    ) -> Array[T.Any, T.Any]:  #279 (line in Coconut source)
    """Elements at the same index of arrays that have to have the same size."""  #280 (line in Coconut source)
    sizes = [arr.size for arr in arrs]  #281 (line in Coconut source)
    wrong = [sz for sz in sizes if sz != sizes[0]]  #282 (line in Coconut source)
    if wrong:  #283 (line in Coconut source)
        raise SizeMismatchException(sizes[0], wrong[0])  #284 (line in Coconut source)
    return _coconut_tail_call_of(zippedWith)(func, *arrs)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipped)  #276 (line in Coconut source)


def zippedWith(func: _coconut.typing.Callable[..., T.Any], *arrs: Array[T.Any, T.Any]) -> Array[T.Any, T.Any]:  #288 (line in Coconut source)
    """Elements at the same index, as far as all of the arrays go."""  #289 (line in Coconut source)
    _coconut_where_comp_0 = reduce(mappend, [arr.comp for arr in arrs])  #297 (line in Coconut source)
    _coconut_where_sz_0 = reduce(_coconut_partial(liftSz2, min), [arr.size for arr in arrs])  #298 (line in Coconut source)
    _coconut_where_same_0 = all((arr.size == _coconut_where_sz_0 for arr in arrs))  #299 (line in Coconut source)
    _coconut_where_at_0 = lambda ix: func(*(arr.at(ix) for arr in arrs))  #300 (line in Coconut source)


    # Computing them:


    return Array(  #290 (line in Coconut source)
        D,  #291 (line in Coconut source)
        _coconut_where_comp_0, _coconut_where_sz_0, _coconut_where_at_0, (lambda: map(func, *(arr.elements() for arr in arrs))) if _coconut_where_same_0 else None)  #295 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(zippedWith)  #288 (line in Coconut source)


_coconut_typevar_Ix_3 = _coconut.typing.TypeVar("_coconut_typevar_Ix_3", infer_variance=True)  #306 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #310 (line in Coconut source)
def computeAs(rep: Representation, arr: Array[_coconut_typevar_Ix_3, _coconut_typevar_E_4]) -> Array[_coconut_typevar_Ix_3, _coconut_typevar_E_4]:  #306 (line in Coconut source)
    """
    computeAs :: (Load r ix e, Manifest r' e) => r' -> Array r ix e -> Array r' ix e
    -- an array in memory with the elements of another one
    """  #310 (line in Coconut source)
    _coconut_where_sz_1 = arr._sz  #312 (line in Coconut source)
    _coconut_where_values_0 = (  #313 (line in Coconut source)
        _in_parallel(arr) if numWorkers(arr.comp) > 1 and arr.isPull else arr.values)  #314 (line in Coconut source)


    return _coconut_tail_call_of(manifest)(rep, arr.comp, (len(_coconut_where_values_0) if _coconut_where_sz_1 is None else _coconut_where_sz_1), _coconut_where_values_0)  #311 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeAs)  #306 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def _in_parallel(arr: Array[T.Any, T.Any]) -> T.Tuple[T.Any, ...]:  #318 (line in Coconut source)
    _coconut_where_total_0, _coconut_where_sz_2 = arr.size.totalElem, arr.size  #320 (line in Coconut source)
    _coconut_where_size_0 = max(1, -(-_coconut_where_total_0 // numWorkers(arr.comp)))  #321 (line in Coconut source)
    _coconut_where_parts_0 = [range(i, min(_coconut_where_total_0, i + _coconut_where_size_0)) for i in range(0, _coconut_where_total_0, _coconut_where_size_0)]  #322 (line in Coconut source)

    def _coconut_where_computed_0(part: range) -> T.List[T.Any]:  #324 (line in Coconut source)
        return [arr.at(fromLinearIndex(_coconut_where_sz_2, i)) for i in part]  #325 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_computed_0, None, lambda: {"range": lambda: range, "T": lambda: T})  #324 (line in Coconut source)


    return _coconut_tail_call_of(tuple)((x for part in thread_map(_coconut_where_computed_0, _coconut_where_parts_0) for x in part))  #319 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_parallel)  #318 (line in Coconut source)


_coconut_typevar_Ix_4 = _coconut.typing.TypeVar("_coconut_typevar_Ix_4", infer_variance=True)  #328 (line in Coconut source)
_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #328 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def compute(arr: Array[_coconut_typevar_Ix_4, _coconut_typevar_E_5]) -> Array[_coconut_typevar_Ix_4, _coconut_typevar_E_5]:  #328 (line in Coconut source)
    """
    compute :: (Manifest r e, Load r' ix e) => Array r' ix e -> Array r ix e
    -- computeAs, for boxed elements, which can be anything
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(computeAs)(B, arr)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compute)  #328 (line in Coconut source)


_coconut_typevar_Ix_5 = _coconut.typing.TypeVar("_coconut_typevar_Ix_5", infer_variance=True)  #336 (line in Coconut source)
_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #336 (line in Coconut source)

@_coconut_tco  #336 (line in Coconut source)
def computeS(arr: Array[_coconut_typevar_Ix_5, _coconut_typevar_E_6]) -> Array[_coconut_typevar_Ix_5, _coconut_typevar_E_6]:  #336 (line in Coconut source)
    return _coconut_tail_call_of(computeAs)(  #336 (line in Coconut source)
        B, setComp(Seq(), arr))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeS)  #336 (line in Coconut source)


_coconut_typevar_Ix_6 = _coconut.typing.TypeVar("_coconut_typevar_Ix_6", infer_variance=True)  #341 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #341 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def computeP(arr: Array[_coconut_typevar_Ix_6, _coconut_typevar_E_7]) -> Array[_coconut_typevar_Ix_6, _coconut_typevar_E_7]:  #341 (line in Coconut source)
    return _coconut_tail_call_of(computeAs)(B, setComp(Par, arr))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeP)  #341 (line in Coconut source)


_coconut_typevar_Ix_7 = _coconut.typing.TypeVar("_coconut_typevar_Ix_7", infer_variance=True)  #344 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #344 (line in Coconut source)

@_coconut_tco  #352 (line in Coconut source)
def computeWithStrideAs(  #344 (line in Coconut source)
    rep: Representation,  #345 (line in Coconut source)
    stride: Stride,  #346 (line in Coconut source)
    arr: Array[_coconut_typevar_Ix_7, _coconut_typevar_E_8]  #347 (line in Coconut source)
    ) -> Array[_coconut_typevar_Ix_7, _coconut_typevar_E_8]:  #348 (line in Coconut source)
    """
    computeWithStrideAs :: (Manifest r e, StrideLoad r' ix e) => r -> Stride ix -> Array r' ix e -> Array r ix e
    -- computes only one in so many elements along each dimension
    """  #352 (line in Coconut source)
    _coconut_where_steps_0 = strides(stride, arr.size.dimensions)  #356 (line in Coconut source)


    return _coconut_tail_call_of(computeAs)(rep, pulled(arr.comp, strideSize(stride, arr.size), lambda ix: arr.at(  #353 (line in Coconut source)
        liftIndex2((_coconut.operator.mul), ix, fromDims(_coconut_where_steps_0)))))  #354 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeWithStrideAs)  #344 (line in Coconut source)


_coconut_typevar_Ix_8 = _coconut.typing.TypeVar("_coconut_typevar_Ix_8", infer_variance=True)  #359 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #359 (line in Coconut source)

@_coconut_tco  #360 (line in Coconut source)
def computeWithStride(stride: Stride, arr: Array[_coconut_typevar_Ix_8, _coconut_typevar_E_9]) -> Array[_coconut_typevar_Ix_8, _coconut_typevar_E_9]:  #359 (line in Coconut source)
    return _coconut_tail_call_of(computeWithStrideAs)(B, stride, arr)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeWithStride)  #359 (line in Coconut source)


_coconut_typevar_Ix_9 = _coconut.typing.TypeVar("_coconut_typevar_Ix_9", infer_variance=True)  #363 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #363 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def clone(arr: Array[_coconut_typevar_Ix_9, _coconut_typevar_E_10]) -> Array[_coconut_typevar_Ix_9, _coconut_typevar_E_10]:  #363 (line in Coconut source)
    return _coconut_tail_call_of(computeAs)(arr.representation, arr)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clone)  #363 (line in Coconut source)


_coconut_typevar_Ix_10 = _coconut.typing.TypeVar("_coconut_typevar_Ix_10", infer_variance=True)  #366 (line in Coconut source)
_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #366 (line in Coconut source)

@_coconut_tco  #366 (line in Coconut source)
def convertAs(  #366 (line in Coconut source)
    rep: Representation,  #367 (line in Coconut source)
    arr: Array[_coconut_typevar_Ix_10, _coconut_typevar_E_11]  #368 (line in Coconut source)
    ) -> Array[_coconut_typevar_Ix_10, _coconut_typevar_E_11]:  #369 (line in Coconut source)
    return _coconut_tail_call_of(computeAs)(rep, arr)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertAs)  #366 (line in Coconut source)


_coconut_typevar_Ix_11 = _coconut.typing.TypeVar("_coconut_typevar_Ix_11", infer_variance=True)  #372 (line in Coconut source)
_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #372 (line in Coconut source)

@_coconut_tco  #373 (line in Coconut source)
def likeIt(arr: Array[T.Any, T.Any], other: Array[_coconut_typevar_Ix_11, _coconut_typevar_E_12]) -> Array[_coconut_typevar_Ix_11, _coconut_typevar_E_12]:  #372 (line in Coconut source)
    """Another array in the representation of the first one, which is B if that's delayed."""  #373 (line in Coconut source)
    return _coconut_tail_call_of(computeAs)(arr.representation if arr.isManifest else B, other)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(likeIt)  #372 (line in Coconut source)


_coconut_typevar_Ix_12 = _coconut.typing.TypeVar("_coconut_typevar_Ix_12", infer_variance=True)  #377 (line in Coconut source)
_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #377 (line in Coconut source)

@_coconut_tco  #380 (line in Coconut source)
def delay(arr: Array[_coconut_typevar_Ix_12, _coconut_typevar_E_13]) -> Array[_coconut_typevar_Ix_12, _coconut_typevar_E_13]:  #377 (line in Coconut source)
    """
    delay :: (Index ix, Source r e) => Array r ix e -> Array D ix e
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(pulled)(arr.comp, arr.size, arr.at, arr.elements)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #377 (line in Coconut source)


def getComp(arr: Array[T.Any, T.Any]) -> Comp:  #384 (line in Coconut source)
    """
    getComp :: Strategy r => Array r ix e -> Comp
    """  #387 (line in Coconut source)
    return arr.comp  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getComp)  #384 (line in Coconut source)


_coconut_typevar_Ix_13 = _coconut.typing.TypeVar("_coconut_typevar_Ix_13", infer_variance=True)  #391 (line in Coconut source)
_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #391 (line in Coconut source)

def setComp(comp: Comp, arr: Array[_coconut_typevar_Ix_13, _coconut_typevar_E_14]) -> Array[_coconut_typevar_Ix_13, _coconut_typevar_E_14]:  #391 (line in Coconut source)
    """
    setComp :: Strategy r => Comp -> Array r ix e -> Array r ix e
    """  #394 (line in Coconut source)
    return Array(arr.representation, comp, arr._sz, arr._at, arr._elements, arr._values)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setComp)  #391 (line in Coconut source)


_coconut_typevar_Ix_14 = _coconut.typing.TypeVar("_coconut_typevar_Ix_14", infer_variance=True)  #398 (line in Coconut source)
_coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #398 (line in Coconut source)

@_coconut_tco  #399 (line in Coconut source)
def appComp(comp: Comp, arr: Array[_coconut_typevar_Ix_14, _coconut_typevar_E_15]) -> Array[_coconut_typevar_Ix_14, _coconut_typevar_E_15]:  #398 (line in Coconut source)
    return _coconut_tail_call_of(setComp)(arr.comp.__mappend__(comp), arr)  #399 (line in Coconut source)


# Looking at them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appComp)  #398 (line in Coconut source)


def size(arr: Array[T.Any, T.Any]) -> Sz:  #405 (line in Coconut source)
    return arr.size  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #405 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def elemsCount(arr: Array[T.Any, T.Any]) -> int:  #408 (line in Coconut source)
    """
    elemsCount :: (Index ix, Size r) => Array r ix e -> Int
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(len)(arr)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemsCount)  #408 (line in Coconut source)


def isEmpty(arr: Array[T.Any, T.Any]) -> bool:  #415 (line in Coconut source)
    return len(arr) == 0  #415 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #415 (line in Coconut source)


def isNotEmpty(arr: Array[T.Any, T.Any]) -> bool:  #416 (line in Coconut source)
    return not isEmpty(arr)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNotEmpty)  #416 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def isNull(arr: Array[T.Any, T.Any]) -> bool:  #419 (line in Coconut source)
    """
    isNull :: Shape r ix => Array r ix e -> Bool
    -- isEmpty, which only looks at the first element of a stream
    """  #423 (line in Coconut source)
    if arr._sz is None:  #424 (line in Coconut source)
        return _coconut_tail_call_of(all)((False for _ in arr.elements()))  #424 (line in Coconut source)
    return _coconut_tail_call_of(isEmpty)(arr)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNull)  #419 (line in Coconut source)


def isNotNull(arr: Array[T.Any, T.Any]) -> bool:  #427 (line in Coconut source)
    return not isNull(arr)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNotNull)  #427 (line in Coconut source)


_coconut_typevar_Ix_15 = _coconut.typing.TypeVar("_coconut_typevar_Ix_15", infer_variance=True)  #430 (line in Coconut source)
_coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #430 (line in Coconut source)

@_coconut_tco  #434 (line in Coconut source)
def index(arr: Array[_coconut_typevar_Ix_15, _coconut_typevar_E_16], ix: _coconut_typevar_Ix_15) -> T.Any:  #430 (line in Coconut source)
    """
    index :: (Index ix, Manifest r e) => Array r ix e -> ix -> Maybe e
    -- or any other MonadThrow. Haskell's (!?) and indexM
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(indexM)(arr, ix)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #430 (line in Coconut source)


_coconut_typevar_Ix_16 = _coconut.typing.TypeVar("_coconut_typevar_Ix_16", infer_variance=True)  #438 (line in Coconut source)
_coconut_typevar_E_17 = _coconut.typing.TypeVar("_coconut_typevar_E_17", infer_variance=True)  #438 (line in Coconut source)

def index_(arr: Array[_coconut_typevar_Ix_16, _coconut_typevar_E_17], ix: _coconut_typevar_Ix_16) -> _coconut_typevar_E_17:  #438 (line in Coconut source)
    return arr[ix]  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index_)  #438 (line in Coconut source)


indexM = throwing(index_)  #441 (line in Coconut source)
evaluate_ = index_  #442 (line in Coconut source)
evaluateM = throwing(index_)  #443 (line in Coconut source)


_coconut_typevar_Ix_17 = _coconut.typing.TypeVar("_coconut_typevar_Ix_17", infer_variance=True)  #446 (line in Coconut source)
_coconut_typevar_E_18 = _coconut.typing.TypeVar("_coconut_typevar_E_18", infer_variance=True)  #446 (line in Coconut source)

@_coconut_tco  #449 (line in Coconut source)
def defaultIndex(x: _coconut_typevar_E_18, arr: Array[_coconut_typevar_Ix_17, _coconut_typevar_E_18], ix: _coconut_typevar_Ix_17) -> _coconut_typevar_E_18:  #446 (line in Coconut source)
    """
    defaultIndex :: (Index ix, Manifest r e) => e -> Array r ix e -> ix -> e
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(borderIndex)(Fill(x), arr, ix)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultIndex)  #446 (line in Coconut source)


_coconut_typevar_Ix_18 = _coconut.typing.TypeVar("_coconut_typevar_Ix_18", infer_variance=True)  #453 (line in Coconut source)
_coconut_typevar_E_19 = _coconut.typing.TypeVar("_coconut_typevar_E_19", infer_variance=True)  #453 (line in Coconut source)

@_coconut_tco  #456 (line in Coconut source)
def borderIndex(border: Border[_coconut_typevar_E_19], arr: Array[_coconut_typevar_Ix_18, _coconut_typevar_E_19], ix: _coconut_typevar_Ix_18) -> _coconut_typevar_E_19:  #453 (line in Coconut source)
    """
    borderIndex :: (Index ix, Manifest r e) => Border e -> Array r ix e -> ix -> e
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(handleBorderIndex)(border, arr.size, arr.at, ix)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(borderIndex)  #453 (line in Coconut source)


__all__ = [  #460 (line in Coconut source)
    "appComp",  #461 (line in Coconut source)
    "Array",  #462 (line in Coconut source)
    "B",  #463 (line in Coconut source)
    "BN",  #464 (line in Coconut source)
    "borderIndex",  #465 (line in Coconut source)
    "clone",  #466 (line in Coconut source)
    "Comp",  #467 (line in Coconut source)
    "compute",  #468 (line in Coconut source)
    "computeAs",  #469 (line in Coconut source)
    "computeP",  #470 (line in Coconut source)
    "computeS",  #471 (line in Coconut source)
    "computeWithStride",  #472 (line in Coconut source)
    "computeWithStrideAs",  #473 (line in Coconut source)
    "convertAs",  #474 (line in Coconut source)
    "D",  #475 (line in Coconut source)
    "defaultIndex",  #476 (line in Coconut source)
    "delay",  #477 (line in Coconut source)
    "DI",  #478 (line in Coconut source)
    "DL",  #479 (line in Coconut source)
    "DS",  #480 (line in Coconut source)
    "DW",  #481 (line in Coconut source)
    "elemsCount",  #482 (line in Coconut source)
    "evaluate_",  #483 (line in Coconut source)
    "evaluateM",  #484 (line in Coconut source)
    "getComp",  #485 (line in Coconut source)
    "index",  #486 (line in Coconut source)
    "index_",  #487 (line in Coconut source)
    "indexM",  #488 (line in Coconut source)
    "isEmpty",  #489 (line in Coconut source)
    "isNotEmpty",  #490 (line in Coconut source)
    "isNotNull",  #491 (line in Coconut source)
    "isNull",  #492 (line in Coconut source)
    "likeIt",  #493 (line in Coconut source)
    "manifest",  #494 (line in Coconut source)
    "mapped",  #495 (line in Coconut source)
    "Matrix",  #496 (line in Coconut source)
    "numWorkers",  #497 (line in Coconut source)
    "P",  #498 (line in Coconut source)
    "Par",  #499 (line in Coconut source)
    "ParN",  #500 (line in Coconut source)
    "ParOn",  #501 (line in Coconut source)
    "pulled",  #502 (line in Coconut source)
    "pushed",  #503 (line in Coconut source)
    "relabeled",  #504 (line in Coconut source)
    "Representation",  #505 (line in Coconut source)
    "S",  #506 (line in Coconut source)
    "Seq",  #507 (line in Coconut source)
    "setComp",  #508 (line in Coconut source)
    "size",  #509 (line in Coconut source)
    "streamed",  #510 (line in Coconut source)
    "U",  #511 (line in Coconut source)
    "Vector",  #512 (line in Coconut source)
    "zipped",  #513 (line in Coconut source)
    "zippedWith"]  #514 (line in Coconut source)
__all__.extend(_Index.__all__)  # NOQA (re-exported; pyright reads this form)  #516 (line in Coconut source)
