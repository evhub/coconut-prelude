#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2bde82de

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Ersatz/Solution.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Solution: what a solver finds.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.deriving import deriving  #7 (line in Coconut source)
from prelude.base.deriving import Bounded  #7 (line in Coconut source)
from prelude.base.deriving import Ord  #7 (line in Coconut source)
from prelude.base.deriving import Read  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Ersatz.Bit import Bit  #10 (line in Coconut source)
from prelude.Ersatz.Internal.Literal import Literal  #11 (line in Coconut source)
from prelude.Ersatz.Problem import namedLiteral  #12 (line in Coconut source)
from prelude.Ersatz.Problem import sat  #12 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #13 (line in Coconut source)


class Solution(_coconut.NamedTuple("Solution", [("solutionLiteral", '_coconut.typing.Callable[[Literal], Maybe[bool]]'), ("solutionStableName", '_coconut.typing.Callable[[Bit], Maybe[bool]]')])):  #16 (line in Coconut source)
    """
    data Solution = Solution
      { solutionLiteral    :: Literal -> Maybe Bool
      , solutionStableName :: StableName () -> Maybe Bool }
    -- the value of each literal, if the solver gave it one, and of each Bit that has a literal
    """  #25 (line in Coconut source)


    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('solutionLiteral', 'solutionStableName')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        solutionLiteral: _coconut.typing.Callable[[Literal], Maybe[bool]]  #16 (line in Coconut source)
        solutionStableName: _coconut.typing.Callable[[Bit], Maybe[bool]]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (solutionLiteral, solutionStableName,) = _coconut.data_field_getters(2)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('solutionLiteral', 'solutionStableName'))  #16 (line in Coconut source)

def solutionFrom(values: T.Mapping[int, bool], problem: T.Any) -> Solution:  #28 (line in Coconut source)
    """
    solutionFrom :: HasSAT s => IntMap Bool -> s -> Solution
    """  #31 (line in Coconut source)
    return Solution(_coconut_partial(_literal, values), _coconut_partial(_bit, values, view(sat, problem)))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solutionFrom)  #28 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def _literal(values: T.Mapping[int, bool], literal: Literal) -> Maybe[bool]:  #35 (line in Coconut source)
    found = values.get(abs(literal.literalId))  #36 (line in Coconut source)
    if found is None:  #37 (line in Coconut source)
        return nothing  #37 (line in Coconut source)
    return _coconut_tail_call_of(Just)(found == (literal.literalId > 0))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal)  #35 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def _bit(values: T.Mapping[int, bool], s: T.Any, x: Bit) -> Maybe[bool]:  #40 (line in Coconut source)
    known = namedLiteral(x, s)  #41 (line in Coconut source)
    if known is None:  #42 (line in Coconut source)
        return nothing  #42 (line in Coconut source)
    return _coconut_tail_call_of(_literal)(values, known)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bit)  #40 (line in Coconut source)


@deriving(Ord, Bounded, Read)  #45 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Result'))  #46 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base):  #46 (line in Coconut source)
    """
    data Result = Unsolved | Unsatisfied | Satisfied
    """  #49 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Unsolved], _coconut.typing.Type[Unsatisfied], _coconut.typing.Type[Satisfied]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('Unsolved', 'Unsatisfied', 'Satisfied')  #46 (line in Coconut source)

    if TYPE_CHECKING:  #55 (line in Coconut source)
        def __fromEnum__(self: Result) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #55 (line in Coconut source)
                if _coconut.isinstance(self, Unsolved) or _coconut.isinstance(self, Unsatisfied) or _coconut.isinstance(self, Satisfied):  #55 (line in Coconut source)
                    pass  #55 (line in Coconut source)
                else:  #55 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #55 (line in Coconut source)
            if _coconut.isinstance(self, Unsolved):  #57 (line in Coconut source)
                return -1  #57 (line in Coconut source)
            if _coconut.isinstance(self, Unsatisfied):  #58 (line in Coconut source)
                return 0  #58 (line in Coconut source)
            if _coconut.isinstance(self, Satisfied):  #59 (line in Coconut source)
                return 1  #59 (line in Coconut source)

            raise _coconut.NotImplementedError  #55 (line in Coconut source)
    else:  #55 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'int'}, classdict=_coconut.locals())  #55 (line in Coconut source)
        def __fromEnum__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #55 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #55 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
            if not _coconut_match_check_0:  #57 (line in Coconut source)
                if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #57 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Unsolved):  #57 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Unsolved, 'Unsolved', 0)  #57 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)

                    return -1  #57 (line in Coconut source)

            if not _coconut_match_check_0:  #58 (line in Coconut source)
                if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #58 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Unsatisfied):  #58 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Unsatisfied, 'Unsatisfied', 0)  #58 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #58 (line in Coconut source)
                            if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                _coconut_match_check_0 = True  #58 (line in Coconut source)
                if _coconut_match_check_0:  #58 (line in Coconut source)

                    return 0  #58 (line in Coconut source)

            if not _coconut_match_check_0:  #59 (line in Coconut source)
                if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #59 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Satisfied):  #59 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Satisfied, 'Satisfied', 0)  #59 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #59 (line in Coconut source)
                            if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                _coconut_match_check_0 = True  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)

                    return 1  #59 (line in Coconut source)


            if _coconut_match_check_0 is False:  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fromEnum__', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




    if TYPE_CHECKING:  #61 (line in Coconut source)
        @staticmethod  #61 (line in Coconut source)
        @_coconut_tco  #61 (line in Coconut source)
        def __toEnum__(n: int) -> Result:  #61 (line in Coconut source)

            if n == -1:  #64 (line in Coconut source)
                return Unsolved()  #64 (line in Coconut source)
            if n == 0:  #65 (line in Coconut source)
                return Unsatisfied()  #65 (line in Coconut source)
            if n == 1:  #66 (line in Coconut source)
                return Satisfied()  #66 (line in Coconut source)
            return error(f"toEnum: there's no Result {n}")  #67 (line in Coconut source)


    else:  #61 (line in Coconut source)
        @staticmethod  #61 (line in Coconut source)
        @_coconut_tco  #62 (line in Coconut source)
        @_coconut_match_params('0 n', {"n": 'int', "return": 'Result'}, classdict=_coconut.locals())  #62 (line in Coconut source)
        def __toEnum__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #62 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #62 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #62 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
            if not _coconut_match_check_1:  #64 (line in Coconut source)
                if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                    if _coconut_match_args[0] == -1:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_1 = True  #64 (line in Coconut source)
                if _coconut_match_check_1:  #64 (line in Coconut source)

                    return Unsolved()  #64 (line in Coconut source)

            if not _coconut_match_check_1:  #65 (line in Coconut source)
                if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                    if _coconut_match_args[0] == 0:  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_1 = True  #65 (line in Coconut source)
                if _coconut_match_check_1:  #65 (line in Coconut source)

                    return Unsatisfied()  #65 (line in Coconut source)

            if not _coconut_match_check_1:  #66 (line in Coconut source)
                if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                    if _coconut_match_args[0] == 1:  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_1 = True  #66 (line in Coconut source)
                if _coconut_match_check_1:  #66 (line in Coconut source)

                    return Satisfied()  #66 (line in Coconut source)

            if not _coconut_match_check_1:  #67 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #67 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_6  #67 (line in Coconut source)
                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                        _coconut_match_check_1 = True  #67 (line in Coconut source)
                if _coconut_match_check_1:  #67 (line in Coconut source)
                    n = _coconut_match_set_name_n  #67 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"toEnum: there's no Result {n}")  #67 (line in Coconut source)



            if _coconut_match_check_1 is False:  #62 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toEnum__', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #46 (line in Coconut source)
class Unsolved(_coconut_union_Result, _coconut.collections.namedtuple("Unsolved", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class Unsatisfied(_coconut_union_Result, _coconut.collections.namedtuple("Unsatisfied", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class Satisfied(_coconut_union_Result, _coconut.collections.namedtuple("Satisfied", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = Unsolved | Unsatisfied | Satisfied  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Unsolved, Unsatisfied, Satisfied)  #46 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #46 (line in Coconut source)
    Result = _coconut_union_Result  #46 (line in Coconut source)

class Solver(_coconut.NamedTuple("Solver", [("start", 'T.Any'), ("solve", '_coconut.typing.Callable[[T.Any], IO[(_coconut.typing.Tuple[Result, T.Mapping[int, bool]])]]')])):  #70 (line in Coconut source)
    """
    type Solver s m = s -> m (Result, IntMap Bool)
    -- a function from a problem to its solution, as a map from its variables' numbers. It also
    -- has the state that problems for it start with, SAT() or QSAT() (or one of your own)
    """  #78 (line in Coconut source)

    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('start', 'solve')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        start: T.Any  #70 (line in Coconut source)
        solve: _coconut.typing.Callable[[T.Any], IO[(_coconut.typing.Tuple[Result, T.Mapping[int, bool]])]]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, solve,) = _coconut.data_field_getters(2)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

    @_coconut_tco  #80 (line in Coconut source)
    def __call__(self, problem: T.Any) -> IO[(_coconut.typing.Tuple[Result, T.Mapping[int, bool]])]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(self.solve)(problem)  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'solve'))  #81 (line in Coconut source)

__all__ = [  #84 (line in Coconut source)
    "Solution",  #85 (line in Coconut source)
    "solutionFrom",  #86 (line in Coconut source)
    "Result",  #87 (line in Coconut source)
    "Unsolved",  #88 (line in Coconut source)
    "Unsatisfied",  #89 (line in Coconut source)
    "Satisfied",  #90 (line in Coconut source)
    "Solver"]  #91 (line in Coconut source)
