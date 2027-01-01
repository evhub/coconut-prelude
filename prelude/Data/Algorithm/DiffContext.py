#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9d9f87e3

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Algorithm/DiffContext.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Algorithm.DiffContext (the Diff package): diffs that only show a few of
the elements around each difference, as diff -u does.

    prettyContextDiff("old.txt", "new.txt", getContextDiff(Just(3), old, new))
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.Data.Algorithm.Diff import Diff  #11 (line in Coconut source)
from prelude.Data.Algorithm.Diff import First  #11 (line in Coconut source)
from prelude.Data.Algorithm.Diff import Second  #11 (line in Coconut source)
from prelude.Data.Algorithm.Diff import Both  #11 (line in Coconut source)
from prelude.Data.Algorithm.Diff import getGroupedDiffBy  #11 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #14 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    class _coconut_data_fields_Numbered(_coconut.typing.Tuple['int', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
        __match_args__ = ('number', 'value')  #14 (line in Coconut source)
        def __new__(cls, number: 'int', value: '_coconut_typevar_A_0'):  #14 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def number(self) -> 'int':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    class _coconut_data_fields_Numbered(_coconut.NamedTuple("Numbered", [("number", 'int'), ("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
        __slots__ = ()  #14 (line in Coconut source)
class Numbered(_coconut_data_fields_Numbered[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
    """
    data Numbered a = Numbered Int a
    -- an element and where it was, counting from 1; it's compared by value
    """  #18 (line in Coconut source)

    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('number', 'value')  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        number: int  #14 (line in Coconut source)
        value: _coconut_typevar_A_0  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, value,) = _coconut.data_field_getters(2)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #20 (line in Coconut source)
        return ((_coconut.isinstance)(other, Numbered) and self.value == other.value)  #21 (line in Coconut source)


    def __hash__(self) -> int:  #24 (line in Coconut source)
        return hash(self.value)  #24 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'value'))  #24 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    Hunk = _coconut.TypeAliasType("Hunk", 'T.List[Diff[T.List[_coconut_typevar_A_1]]]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    Hunk = _coconut_type_alias('Hunk', 'T.List[Diff[T.List[_coconut_typevar_A_1]]]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #27 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    ContextDiff = _coconut.TypeAliasType("ContextDiff", 'T.List[Hunk[_coconut_typevar_A_2]]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    ContextDiff = _coconut_type_alias('ContextDiff', 'T.List[Hunk[_coconut_typevar_A_2]]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #28 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #31 (line in Coconut source)

def numbered(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> T.List[Numbered[_coconut_typevar_A_3]]:  #31 (line in Coconut source)
    """
    numbered :: [a] -> [Numbered a]
    """  #34 (line in Coconut source)
    return [Numbered(i, x) for i, x in enumerate(xs, 1)]  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numbered)  #31 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #38 (line in Coconut source)

def unnumber(x: Numbered[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #38 (line in Coconut source)
    """
    unnumber :: Numbered a -> a
    """  #41 (line in Coconut source)
    return x.value  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unnumber)  #38 (line in Coconut source)


def _is_both(d: T.Any) -> bool:  #45 (line in Coconut source)
    return (isinstance)(d, Both)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_both)  #45 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    def _pieces(context: Maybe[int], first: bool, last: bool, run: T.Any) -> T.List[T.Any]:  #48 (line in Coconut source)
        """
    What to show of one of the runs of differences: a list of runs, with a
    None where a hunk ends. first and last are whether nothing comes before
    or after it.
    """  #48 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Both, 'Both', 2)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_item_0 = run  #55 (line in Coconut source)
        if _coconut.isinstance(context, Just) and _coconut.bool():  #56 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Both)  #59 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Just)(context))[0]  #56 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(Both)(_coconut_case_item_0))[0]  #59 (line in Coconut source)
            ys = _coconut.data_fields_tuple(_coconut.fields_of(Both)(_coconut_case_item_0))[1]  #59 (line in Coconut source)
            if len(xs) > (n if first or last else 2 * n):  #60 (line in Coconut source)
                return ([] if first else [Both(xs[:n], ys[:n]),]) + ([] if first or last else [None,]) + (  #62 (line in Coconut source)
                    [] if last else [Both(xs[len(xs) - n:], ys[len(ys) - n:]),])  #63 (line in Coconut source)
        return [run,]  #65 (line in Coconut source)


else:  #48 (line in Coconut source)
    @_coconut_match_params('1 context, first, last, run', {"context": 'Maybe[int]', "first": 'bool', "last": 'bool', "run": 'T.Any', "return": 'T.List[T.Any]'})  #48 (line in Coconut source)
    def _pieces(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
        """
    What to show of one of the runs of differences: a list of runs, with a
    None where a hunk ends. first and last are whether nothing comes before
    or after it.
    """  #48 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("first" not in _coconut_match_kwargs) and ("last" not in _coconut_match_kwargs):  #55 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_args[1]  #55 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_match_args[2]  #55 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[3]  #55 (line in Coconut source)
                if (  #55 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or  #56 (line in Coconut source)
                    _coconut_type(  #55 (line in Coconut source)
                    Just) is _coconut_type else _coconut_checkable(Just))) and (  #56 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_1,  #58 (line in Coconut source)
                    Both if TYPE_CHECKING or _coconut_type(Both) is _coconut_type else _coconut_checkable(Both))):  #59 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Both, 'Both', 2)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #55 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_2[0]  #55 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_3[0]  #55 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_3[1]  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #55 (line in Coconut source)
                        _coconut_match_check_0 = None  #55 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                n = _coconut_match_set_name_n  #55 (line in Coconut source)
                first = _coconut_match_set_name_first  #55 (line in Coconut source)
                last = _coconut_match_set_name_last  #55 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #55 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #55 (line in Coconut source)
                if len(xs) > (n if first or last else 2 * n):  #60 (line in Coconut source)

                    return ([] if first else [Both(xs[:n], ys[:n]),]) + ([] if first or last else [None,]) + (  #62 (line in Coconut source)
                        [] if last else [Both(xs[len(xs) - n:], ys[len(ys) - n:]),])  #63 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut_match_check_0 = False  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("run" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("run")  #65 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_4  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                run = _coconut_match_set_name_run  #65 (line in Coconut source)

                return [run,]  #65 (line in Coconut source)



        if not _coconut_match_check_0:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pieces', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #48 (line in Coconut source)




def _hunks(pieces: T.List[T.Any]) -> T.List[T.Any]:  #68 (line in Coconut source)
    """The runs between the Nones, without the empty runs."""  #69 (line in Coconut source)
    _coconut_where_breaks_0 = [i for i, piece in enumerate(pieces) if piece is None]  #74 (line in Coconut source)


    return [  #70 (line in Coconut source)
        [run for run in pieces[start:end] if not (_is_both(run) and not run.first)]  #71 (line in Coconut source)
        for start, end in zip([0,] + [i + 1 for i in _coconut_where_breaks_0], _coconut_where_breaks_0 + [len(pieces),])]  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hunks)  #68 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def getContextDiffNumbered(  #77 (line in Coconut source)
    context: Maybe[int],  #78 (line in Coconut source)
    xs: _coconut.typing.Sequence[Numbered[_coconut_typevar_A_5]],  #79 (line in Coconut source)
    ys: _coconut.typing.Sequence[Numbered[_coconut_typevar_A_5]]  #80 (line in Coconut source)
    ) -> ContextDiff[Numbered[_coconut_typevar_A_5]]:  #81 (line in Coconut source)
    """
    getContextDiffNumbered :: Eq a => Maybe Int -> [Numbered a] -> [Numbered a] -> ContextDiff (Numbered a)
    """  #84 (line in Coconut source)
    runs = getGroupedDiffBy((_coconut.operator.eq), xs, ys)  #85 (line in Coconut source)
    if all(map(_is_both, runs)):  #86 (line in Coconut source)
        return []  #87 (line in Coconut source)
    return _coconut_tail_call_of(_hunks)([  #88 (line in Coconut source)
        piece  #89 (line in Coconut source)
        for i, run in enumerate(runs)  #90 (line in Coconut source)
        for piece in _pieces(context, i == 0, i == len(runs) - 1, run)])  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getContextDiffNumbered)  #77 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def getContextDiff(  #95 (line in Coconut source)
    context: Maybe[int],  #96 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_A_6],  #97 (line in Coconut source)
    ys: _coconut.typing.Iterable[_coconut_typevar_A_6]  #98 (line in Coconut source)
    ) -> ContextDiff[Numbered[_coconut_typevar_A_6]]:  #99 (line in Coconut source)
    """
    getContextDiff :: Eq a => Maybe Int -> [a] -> [a] -> ContextDiff (Numbered a)
    -- context is how many elements to show around each difference (or
    --  Nothing() for all of them)
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(getContextDiffNumbered)(context, numbered(xs), numbered(ys))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getContextDiff)  #95 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #108 (line in Coconut source)

def unNumberContextDiff(diff: ContextDiff[Numbered[_coconut_typevar_A_7]]) -> ContextDiff[_coconut_typevar_A_7]:  #108 (line in Coconut source)
    """
    unNumberContextDiff :: ContextDiff (Numbered a) -> ContextDiff a
    """  #111 (line in Coconut source)
    return [[run.__bimap__(_unnumber_all, _unnumber_all) for run in hunk] for hunk in diff]  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unNumberContextDiff)  #108 (line in Coconut source)


def _unnumber_all(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #115 (line in Coconut source)
    return [x.value for x in xs]  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unnumber_all)  #115 (line in Coconut source)


if TYPE_CHECKING:  #118 (line in Coconut source)
    def _shown_run(pretty: _coconut.typing.Callable[[T.Any], str], run: T.Any) -> T.List[str]:  #118 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #118 (line in Coconut source)
            if _coconut.isinstance(run, _coconut.unhandled_data_type(First, 1)[0] or First) or _coconut.isinstance(run, _coconut.unhandled_data_type(Second, 1)[0] or Second) or _coconut.isinstance(run, _coconut.unhandled_data_type(Both, 2)[0] or Both):  #118 (line in Coconut source)
                pass  #118 (line in Coconut source)
            else:  #118 (line in Coconut source)
                _coconut.match_must_be_total(run)  #118 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, First, 'First', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Second, 'Second', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Both, 'Both', 2)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        if _coconut.isinstance(run, First):  #120 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.data_fields_tuple(_coconut.fields_of(First)(run))[0]  #120 (line in Coconut source)
            return ["-" + pretty(x.value) for x in _coconut_case_xs_0]  #120 (line in Coconut source)
        if _coconut.isinstance(run, Second):  #121 (line in Coconut source)
            ys = _coconut.data_fields_tuple(_coconut.fields_of(Second)(run))[0]  #121 (line in Coconut source)
            return ["+" + pretty(y.value) for y in ys]  #121 (line in Coconut source)
        if _coconut.isinstance(run, Both):  #122 (line in Coconut source)
            _coconut_case_xs_1 = _coconut.data_fields_tuple(_coconut.fields_of(Both)(run))[0]  #122 (line in Coconut source)
            return [" " + pretty(x.value) for x in _coconut_case_xs_1]  #122 (line in Coconut source)


        raise _coconut.NotImplementedError  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    @_coconut_match_params('2 pretty, run', {"pretty": '_coconut.typing.Callable[[T.Any], str]', "run": 'T.Any', "return": 'T.List[str]'})  #118 (line in Coconut source)
    def _shown_run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pretty" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_pretty = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, First if TYPE_CHECKING or _coconut_type(First) is _coconut_type else _coconut_checkable(First)):  #120 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, First, 'First', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_6[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_1 = True  #120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #120 (line in Coconut source)
                        _coconut_match_check_1 = None  #120 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, First, 'First', 1, ())  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                pretty = _coconut_match_set_name_pretty  #120 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #120 (line in Coconut source)

                return ["-" + pretty(x.value) for x in xs]  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pretty" not in _coconut_match_kwargs):  #121 (line in Coconut source)
                _coconut_match_set_name_pretty = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Second if TYPE_CHECKING or _coconut_type(Second) is _coconut_type else _coconut_checkable(Second)):  #121 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Second, 'Second', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_8[0]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_1 = True  #121 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #121 (line in Coconut source)
                        _coconut_match_check_1 = None  #121 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Second, 'Second', 1, ())  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                pretty = _coconut_match_set_name_pretty  #121 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #121 (line in Coconut source)

                return ["+" + pretty(y.value) for y in ys]  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pretty" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                _coconut_match_set_name_pretty = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Both if TYPE_CHECKING or _coconut_type(Both) is _coconut_type else _coconut_checkable(Both)):  #122 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Both, 'Both', 2)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_10[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #122 (line in Coconut source)
                        _coconut_match_check_1 = None  #122 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_9, Both, 'Both', 2, ())  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                pretty = _coconut_match_set_name_pretty  #122 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #122 (line in Coconut source)

                return [" " + pretty(x.value) for x in xs]  #122 (line in Coconut source)



        if not _coconut_match_check_1:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_run', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #118 (line in Coconut source)




if TYPE_CHECKING:  #125 (line in Coconut source)
    def _shown_span(numbers: T.List[int]) -> str:  #125 (line in Coconut source)
        """The line that some elements start at, and how many they are."""  #125 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((numbers,)))  #128 (line in Coconut source)
        if _coconut.isinstance(numbers, _coconut.abc.Sequence) and _coconut.len(numbers) == 0:  #128 (line in Coconut source)
            return "0,0"  #128 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((numbers,)))  #129 (line in Coconut source)
        if _coconut.isinstance(numbers, _coconut.abc.Sequence) and _coconut.len(numbers) == 1:  #129 (line in Coconut source)
            _coconut_case_n_0 = numbers[0]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            return str(_coconut_case_n_0)  #129 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((numbers,)))  #130 (line in Coconut source)
        if _coconut.isinstance(numbers, _coconut.abc.Sequence) and _coconut.len(numbers) >= 1:  #130 (line in Coconut source)
            _coconut_case_n_1 = numbers[0]  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)
            ns = numbers  #130 (line in Coconut source)
            return f"{_coconut_case_n_1},{len(ns)}"  #130 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_match_params('1 numbers', {"numbers": 'T.List[int]', "return": 'str'})  #125 (line in Coconut source)
    def _shown_span(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """The line that some elements start at, and how many they are."""  #125 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_2:  #128 (line in Coconut source)
            if not TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #128 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #128 (line in Coconut source)
                if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #128 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 0):  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_2 = True  #128 (line in Coconut source)
                if _coconut_match_check_2:  #128 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #128 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)

                    return "0,0"  #128 (line in Coconut source)

        if not _coconut_match_check_2:  #129 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #129 (line in Coconut source)
                if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #129 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 1):  #129 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_12[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_2 = True  #129 (line in Coconut source)
                if _coconut_match_check_2:  #129 (line in Coconut source)
                    n = _coconut_match_set_name_n  #129 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #129 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([n])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                    return str(n)  #129 (line in Coconut source)

        if not _coconut_match_check_2:  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ns" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ns")  #130 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #130 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_13[0]  #130 (line in Coconut source)
                    _coconut_match_set_name_ns = _coconut_match_temp_13  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_2 = True  #130 (line in Coconut source)
            if _coconut_match_check_2:  #130 (line in Coconut source)
                n = _coconut_match_set_name_n  #130 (line in Coconut source)
                ns = _coconut_match_set_name_ns  #130 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #130 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([n] + _ and ns)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #130 (line in Coconut source)

                return f"{n},{len(ns)}"  #130 (line in Coconut source)



        if _coconut_match_check_2 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_span', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




def _hunk_lines(pretty: _coconut.typing.Callable[[T.Any], str], hunk: T.Any) -> T.List[str]:  #133 (line in Coconut source)
    _coconut_where_olds_0 = [  #137 (line in Coconut source)
        x.number for run in hunk if not (isinstance)(run, Second) for x in run.first]  #138 (line in Coconut source)
    _coconut_where_news_0 = [  #140 (line in Coconut source)
        y.number for run in hunk if not (isinstance)(run, First) for y in run.second]  #141 (line in Coconut source)


    return [f"@@ -{_shown_span(_coconut_where_olds_0)} +{_shown_span(_coconut_where_news_0)} @@",] + [  #134 (line in Coconut source)
        line for run in hunk for line in _shown_run(pretty, run)]  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hunk_lines)  #133 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #145 (line in Coconut source)

def prettyContextDiff(  #145 (line in Coconut source)
    old: str,  #146 (line in Coconut source)
    new: str,  #147 (line in Coconut source)
    diff: ContextDiff[Numbered[_coconut_typevar_A_8]],  #148 (line in Coconut source)
    pretty: _coconut.typing.Callable[[_coconut_typevar_A_8], str]=str  #149 (line in Coconut source)
    ) -> str:  #150 (line in Coconut source)
    """
    prettyContextDiff :: Doc -> Doc -> (Numbered c -> Doc) -> ContextDiff (Numbered c) -> Doc
    -- as strs, in the format of diff -u; old and new are the names of the
    --  files, and pretty shows an element
    """  #155 (line in Coconut source)
    return "".join(  #156 (line in Coconut source)
        [line + "\n"  #157 (line in Coconut source)
        for line in [f"--- {old}", f"+++ {new}"] + [  #158 (line in Coconut source)
            line for hunk in diff for line in _hunk_lines(pretty, hunk)]]  #159 (line in Coconut source)
        ) if diff else ""  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyContextDiff)  #145 (line in Coconut source)


__all__ = [  #164 (line in Coconut source)
    "ContextDiff",  #165 (line in Coconut source)
    "Hunk",  #166 (line in Coconut source)
    "getContextDiff",  #167 (line in Coconut source)
    "prettyContextDiff",  #168 (line in Coconut source)
    "getContextDiffNumbered",  #169 (line in Coconut source)
    "Numbered",  #170 (line in Coconut source)
    "numbered",  #171 (line in Coconut source)
    "unnumber",  #172 (line in Coconut source)
    "unNumberContextDiff"]  #173 (line in Coconut source)
