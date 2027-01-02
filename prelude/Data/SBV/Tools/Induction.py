#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe3e5b288

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/SBV/Tools/Induction.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Tools.Induction: proving that programs are right, by something that's true at the
beginning, that each step keeps true, and that implies what's wanted at the end.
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

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import putStrLn  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.Data.SBV.Control import argumentType  #13 (line in Coconut source)
from prelude.Data.SBV.Control import checkSat  #13 (line in Coconut source)
from prelude.Data.SBV.Control import create  #13 (line in Coconut source)
from prelude.Data.SBV.Control import project  #13 (line in Coconut source)
from prelude.Data.SBV.Control import query  #13 (line in Coconut source)
from prelude.Data.SBV.Control import Sat  #13 (line in Coconut source)
from prelude.Data.SBV.Control import Unk  #13 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBool  #22 (line in Coconut source)
from prelude.Data.SBV.Core.Model import Condition  #23 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sAnd  #23 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sNot  #23 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sOr  #23 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import constrain  #24 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import defaultSMTCfg  #24 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import io  #24 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import runSMTWith  #24 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import SMTConfig  #24 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import Symbolic  #24 (line in Coconut source)


class _coconut_union_InductionStep(_coconut.union_base):  #29 (line in Coconut source)
    """
    data InductionStep = Initiation (Maybe String) | Consecution (Maybe String) | PartialCorrectness
    -- that the invariant (or a strengthening, which has a name) is true at the beginning, that
    --  steps keep it true, and that it implies the goal
    """  #34 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Initiation], _coconut.typing.Type[Consecution], _coconut.typing.Type[PartialCorrectness]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_InductionStep]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('Initiation', 'Consecution', 'PartialCorrectness')  #29 (line in Coconut source)

    if TYPE_CHECKING:  #40 (line in Coconut source)
        def __show__(self: InductionStep) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #40 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #40 (line in Coconut source)
                if _coconut.isinstance(self, Initiation) or _coconut.isinstance(self, Consecution) or _coconut.isinstance(self, PartialCorrectness):  #40 (line in Coconut source)
                    pass  #40 (line in Coconut source)
                else:  #40 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #40 (line in Coconut source)
            if _coconut.isinstance(self, Initiation):  #42 (line in Coconut source)
                _coconut_case_name_0 = self.name  #42 (line in Coconut source)
                return f"initiation{_for(_coconut_case_name_0)}"  #42 (line in Coconut source)
            if _coconut.isinstance(self, Consecution):  #43 (line in Coconut source)
                _coconut_case_name_1 = self.name  #43 (line in Coconut source)
                return f"consecution{_for(_coconut_case_name_1)}"  #43 (line in Coconut source)
            if _coconut.isinstance(self, PartialCorrectness):  #44 (line in Coconut source)
                return "partial correctness"  #44 (line in Coconut source)


            raise _coconut.NotImplementedError  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #40 (line in Coconut source)
        def __show__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #40 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #40 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
            if not _coconut_match_check_0:  #42 (line in Coconut source)
                if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #42 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Initiation):  #42 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Initiation and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Initiation, 'Initiation', 1)  #42 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #42 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_1[0]  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    name = _coconut_match_set_name_name  #42 (line in Coconut source)

                    return f"initiation{_for(name)}"  #42 (line in Coconut source)

            if not _coconut_match_check_0:  #43 (line in Coconut source)
                if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Consecution):  #43 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Consecution and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Consecution, 'Consecution', 1)  #43 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #43 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_3[0]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    name = _coconut_match_set_name_name  #43 (line in Coconut source)

                    return f"consecution{_for(name)}"  #43 (line in Coconut source)

            if not _coconut_match_check_0:  #44 (line in Coconut source)
                if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, PartialCorrectness):  #44 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PartialCorrectness and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, PartialCorrectness, 'PartialCorrectness', 0)  #44 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)

                    return "partial correctness"  #44 (line in Coconut source)



            if _coconut_match_check_0 is False:  #40 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __show__', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_InductionStep = _coconut.class_named(_coconut_py_str('InductionStep'))(_coconut_union_InductionStep)  #29 (line in Coconut source)
class Initiation(_coconut_union_InductionStep, _coconut.NamedTuple("Initiation", [("name", 'Maybe[str]')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('name',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        name: Maybe[str]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #35 (line in Coconut source)
class Consecution(_coconut_union_InductionStep, _coconut.NamedTuple("Consecution", [("name", 'Maybe[str]')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('name',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        name: Maybe[str]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #36 (line in Coconut source)
class PartialCorrectness(_coconut_union_InductionStep, _coconut.collections.namedtuple("PartialCorrectness", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    InductionStep: _coconut.typing.TypeAlias = Initiation | Consecution | PartialCorrectness  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_InductionStep.__union_variants__ = (Initiation, Consecution, PartialCorrectness)  #29 (line in Coconut source)
    _coconut_union_InductionStep.__union__ = _coconut_union_InductionStep  #29 (line in Coconut source)
    InductionStep = _coconut_union_InductionStep  #29 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    def _for(name: Maybe[str]) -> str:  #47 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #47 (line in Coconut source)
            if _coconut.isinstance(name, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(name, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #47 (line in Coconut source)
                pass  #47 (line in Coconut source)
            else:  #47 (line in Coconut source)
                _coconut.match_must_be_total(name)  #47 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        if _coconut.isinstance(name, Just):  #49 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(name))[0]  #49 (line in Coconut source)
            return f" for strengthening {show(_coconut_case_name_2)}"  #49 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #50 (line in Coconut source)
        if _coconut.is_instance(name, _coconut_case_instance_0):  #50 (line in Coconut source)
            return ""  #50 (line in Coconut source)


        raise _coconut.NotImplementedError  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'Maybe[str]', "return": 'str'})  #47 (line in Coconut source)
    def _for(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #47 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
        if not _coconut_match_check_1:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #49 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_1 = True  #49 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #49 (line in Coconut source)
                        _coconut_match_check_1 = None  #49 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #49 (line in Coconut source)
            if _coconut_match_check_1:  #49 (line in Coconut source)
                name = _coconut_match_set_name_name  #49 (line in Coconut source)

                return f" for strengthening {show(name)}"  #49 (line in Coconut source)

        if not _coconut_match_check_1:  #50 (line in Coconut source)
            if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #50 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_1 = True  #50 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #50 (line in Coconut source)
                        _coconut_match_check_1 = None  #50 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #50 (line in Coconut source)
            if _coconut_match_check_1:  #50 (line in Coconut source)

                return ""  #50 (line in Coconut source)



        if not _coconut_match_check_1:  #47 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _for', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #47 (line in Coconut source)




class _coconut_union_InductionResult(_coconut.union_base):  #53 (line in Coconut source)
    """
    data InductionResult a = Failed InductionStep (a, a) | Proven
    -- whether something was proved, or a state (that may not be reachable) and the next one for
    --  which a step of the proof fails
    """  #58 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    if TYPE_CHECKING:  #53 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Failed], _coconut.typing.Type[Proven]], ...]]'  #53 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_InductionResult]]'  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        _coconut_union_variants = ('Failed', 'Proven')  #53 (line in Coconut source)

    if TYPE_CHECKING:  #63 (line in Coconut source)
        def __show__(self: InductionResult) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #63 (line in Coconut source)
                if _coconut.isinstance(self, Proven) or _coconut.isinstance(self, Failed):  #63 (line in Coconut source)
                    pass  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #63 (line in Coconut source)
            if _coconut.isinstance(self, Proven):  #65 (line in Coconut source)
                return "Q.E.D."  #65 (line in Coconut source)
            if _coconut.isinstance(self, Failed):  #66 (line in Coconut source)
                step = self.step  #66 (line in Coconut source)
                states = self.states  #66 (line in Coconut source)
                return "\n".join([  #66 (line in Coconut source)
                    f"Failed while establishing {show(step)}.",  #67 (line in Coconut source)
                    "Counter-example to inductiveness:",  #68 (line in Coconut source)
                    *(f"  {line}" for line in show(states).splitlines())])  #69 (line in Coconut source)


            #: what to say, what to prove about two states, and what that's for
            raise _coconut.NotImplementedError  #63 (line in Coconut source)
    else:  #63 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #63 (line in Coconut source)
        def __show__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #63 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #63 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #63 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
            if not _coconut_match_check_2:  #65 (line in Coconut source)
                if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #65 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Proven):  #65 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Proven and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, Proven, 'Proven', 0)  #65 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #65 (line in Coconut source)
                            if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                _coconut_match_check_2 = True  #65 (line in Coconut source)
                if _coconut_match_check_2:  #65 (line in Coconut source)

                    return "Q.E.D."  #65 (line in Coconut source)

            if not _coconut_match_check_2:  #66 (line in Coconut source)
                if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #66 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Failed):  #66 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Failed and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, Failed, 'Failed', 2)  #66 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #66 (line in Coconut source)
                            _coconut_match_set_name_step = _coconut_match_temp_13[0]  #66 (line in Coconut source)
                            _coconut_match_set_name_states = _coconut_match_temp_13[1]  #66 (line in Coconut source)
                            if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                _coconut_match_check_2 = True  #66 (line in Coconut source)
                if _coconut_match_check_2:  #66 (line in Coconut source)
                    step = _coconut_match_set_name_step  #66 (line in Coconut source)
                    states = _coconut_match_set_name_states  #66 (line in Coconut source)

                    return "\n".join([  #66 (line in Coconut source)
                        f"Failed while establishing {show(step)}.",  #67 (line in Coconut source)
                        "Counter-example to inductiveness:",  #68 (line in Coconut source)
                        *(f"  {line}" for line in show(states).splitlines())])  #69 (line in Coconut source)




            if _coconut_match_check_2 is False:  #63 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __show__', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_InductionResult = _coconut.class_named(_coconut_py_str('InductionResult'))(_coconut_union_InductionResult)  #53 (line in Coconut source)
class Failed(_coconut_union_InductionResult, _coconut.NamedTuple("Failed", [("step", 'InductionStep'), ("states", '(_coconut.typing.Tuple[T.Any, T.Any])')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('step', 'states')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        step: InductionStep  #59 (line in Coconut source)
        states: (_coconut.typing.Tuple[T.Any, T.Any])  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, states,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'states'))  #59 (line in Coconut source)
class Proven(_coconut_union_InductionResult, _coconut.collections.namedtuple("Proven", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)


if TYPE_CHECKING:  #53 (line in Coconut source)
    InductionResult: _coconut.typing.TypeAlias = Failed | Proven  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _coconut_union_InductionResult.__union_variants__ = (Failed, Proven)  #53 (line in Coconut source)
    _coconut_union_InductionResult.__union__ = _coconut_union_InductionResult  #53 (line in Coconut source)
    InductionResult = _coconut_union_InductionResult  #53 (line in Coconut source)

if TYPE_CHECKING:  #74 (line in Coconut source)
    _Step = _coconut.TypeAliasType("_Step", '(_coconut.typing.Tuple[str, _coconut.typing.Callable[[T.Any, T.Any], SBool], InductionStep])')  # type: _coconut.typing.TypeAlias  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _Step = _coconut_type_alias('_Step', '(_coconut.typing.Tuple[str, _coconut.typing.Callable[[T.Any, T.Any], SBool], InductionStep])', _coconut.globals())  #74 (line in Coconut source)



@_coconut_tco  #77 (line in Coconut source)
def induct(  #77 (line in Coconut source)
    chatty: bool,  #78 (line in Coconut source)
    setup: Symbolic[T.Any],  #79 (line in Coconut source)
    initial: _coconut.typing.Callable[[T.Any], Condition],  #80 (line in Coconut source)
    trans: _coconut.typing.Callable[[T.Any, T.Any], Condition],  #81 (line in Coconut source)
    strengthenings: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Callable[[T.Any], Condition]])],  #82 (line in Coconut source)
    invariant: _coconut.typing.Callable[[T.Any], Condition],  #83 (line in Coconut source)
    goal: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[Condition, Condition])]  #84 (line in Coconut source)
    ) -> IO[InductionResult]:  #85 (line in Coconut source)
    """
    induct :: (Show res, Queriable IO st, res ~ QueryResult st) => Bool -> Symbolic () -> (st -> SBool) -> (st -> st -> SBool) -> [(String, st -> SBool)] -> (st -> SBool) -> (st -> (SBool, SBool)) -> IO (InductionResult res)
    -- prove that a program is right, from which states are initial, which steps there can be,
    --  maybe more things that stay true, the invariant, and when the program is done and what's
    --  wanted then
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(inductWith)(  #92 (line in Coconut source)
        defaultSMTCfg, chatty, setup, initial, trans, strengthenings, invariant, goal)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induct)  #77 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def inductWith(  #97 (line in Coconut source)
    config: SMTConfig,  #98 (line in Coconut source)
    chatty: bool,  #99 (line in Coconut source)
    setup: Symbolic[T.Any],  #100 (line in Coconut source)
    initial: _coconut.typing.Callable[[T.Any], Condition],  #101 (line in Coconut source)
    trans: _coconut.typing.Callable[[T.Any, T.Any], Condition],  #102 (line in Coconut source)
    strengthenings: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Callable[[T.Any], Condition]])],  #103 (line in Coconut source)
    invariant: _coconut.typing.Callable[[T.Any], Condition],  #104 (line in Coconut source)
    goal: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[Condition, Condition])]  #105 (line in Coconut source)
    ) -> IO[InductionResult]:  #106 (line in Coconut source)
    """
    inductWith :: SMTConfig -> Bool -> Symbolic () -> (st -> SBool) -> (st -> st -> SBool) -> [(String, st -> SBool)] -> (st -> SBool) -> (st -> (SBool, SBool)) -> IO (InductionResult res)
    """  #109 (line in Coconut source)
    tp = argumentType(initial)  #110 (line in Coconut source)
    say = lambda text: putStrLn(text) if chatty else pure(())  #111 (line in Coconut source)

    @do  #113 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "T": lambda: not TYPE_CHECKING and T, "SBool": lambda: not TYPE_CHECKING and SBool, "Symbolic": lambda: not TYPE_CHECKING and Symbolic, "Maybe": lambda: not TYPE_CHECKING and Maybe})  #114 (line in Coconut source)
    async def check(wanted: _coconut.typing.Callable[[T.Any, T.Any], SBool]) -> Symbolic[Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]]:  #114 (line in Coconut source)
        await setup  #115 (line in Coconut source)
        state = await create(tp)  #116 (line in Coconut source)
        following = await create(tp)  #117 (line in Coconut source)
        await constrain(sNot(wanted(state, following)))  #118 (line in Coconut source)
        answer = await query(checkSat)  #119 (line in Coconut source)
        if answer == Unk():  #120 (line in Coconut source)
            return error("Solver said unknown")  #121 (line in Coconut source)
        if answer != Sat():  #122 (line in Coconut source)
            return pure(nothing)  #123 (line in Coconut source)
        now, after = await project((state, following))  #124 (line in Coconut source)
        await io((seqM)(say("Failed in state:"), say(show(now))))  #125 (line in Coconut source)
        await io((seqM)(say("Transitioning to:"), say(show(after))))  #126 (line in Coconut source)
        return pure(Just((now, after)))  #127 (line in Coconut source)


    @_coconut_tco  #129 (line in Coconut source)
    def holds(state: T.Any) -> Condition:  #129 (line in Coconut source)
        over, wanted = goal(state)  #130 (line in Coconut source)
        return _coconut_tail_call_of(_implies)(sAnd([invariant(state), over]), wanted)  #131 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds, None, lambda: {"T": lambda: T, "Condition": lambda: Condition})  #129 (line in Coconut source)


    def strengthened(name: str, more: _coconut.typing.Callable[[T.Any], Condition]) -> T.List[_Step]:  #133 (line in Coconut source)
        return [(f"Proving strengthening initiation  : {name}",  #135 (line in Coconut source)
                lambda s, _: _implies(initial(s), more(s)),  #136 (line in Coconut source)
                Initiation(Just(name))), (  #137 (line in Coconut source)
                f"Proving strengthening consecution: {name}",  #140 (line in Coconut source)
                lambda s, t: _implies(sAnd([more(s), trans(s, t)]), more(t)),  #141 (line in Coconut source)
                Consecution(Just(name)))]  #142 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(strengthened, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "T": lambda: T, "Condition": lambda: Condition, "_Step": lambda: _Step})  #133 (line in Coconut source)


    steps: T.Any = [  #146 (line in Coconut source)
        *flatten(starmap(strengthened, strengthenings)), (  #147 (line in Coconut source)
            "Proving initiation",  #149 (line in Coconut source)
            lambda s, _: _implies(initial(s), invariant(s)),  #150 (line in Coconut source)
            Initiation(nothing)), (  #151 (line in Coconut source)
            "Proving consecution",  #154 (line in Coconut source)
            lambda s, t: _implies(  #155 (line in Coconut source)
                sAnd(  #156 (line in Coconut source)
                    [invariant(s), trans(s, t), *(more(s) for _, more in strengthenings)]),  #157 (line in Coconut source)
                invariant(t)),  #159 (line in Coconut source)
            Consecution(nothing)),  #161 (line in Coconut source)
        ("Proving partial correctness", lambda s, _: holds(s), PartialCorrectness())]  #163 (line in Coconut source)

    @do  #166 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "InductionResult": lambda: not TYPE_CHECKING and InductionResult})  #167 (line in Coconut source)
    async def go(left: _coconut.typing.Sequence[T.Any]) -> IO[InductionResult]:  #167 (line in Coconut source)
        if not left:  #168 (line in Coconut source)
            await say("Done")  #169 (line in Coconut source)
            return pure(Proven())  #170 (line in Coconut source)
        (text, wanted, step), *rest = left  #171 (line in Coconut source)
        await say(text)  #172 (line in Coconut source)
        found: T.Any = await runSMTWith(config, check(wanted))  #173 (line in Coconut source)
        return go(rest) if found == nothing else pure(Failed(step, found.x))  #174 (line in Coconut source)


    return _coconut_tail_call_of(go)(steps)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inductWith)  #97 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _implies(x: Condition, y: Condition) -> SBool:  #179 (line in Coconut source)
    return _coconut_tail_call_of(sOr)([sNot(x), y])  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_implies)  #179 (line in Coconut source)


__all__ = [  #182 (line in Coconut source)
    "Consecution",  #183 (line in Coconut source)
    "Failed",  #184 (line in Coconut source)
    "induct",  #185 (line in Coconut source)
    "InductionResult",  #186 (line in Coconut source)
    "InductionStep",  #187 (line in Coconut source)
    "inductWith",  #188 (line in Coconut source)
    "Initiation",  #189 (line in Coconut source)
    "PartialCorrectness",  #190 (line in Coconut source)
    "Proven"]  #191 (line in Coconut source)
