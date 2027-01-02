#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbee5f30f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/StateMachine/Labelling.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.StateMachine.Labelling: what kinds of things sequences of commands do.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import either  #7 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Nothing  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.Data.Either import partitionEithers  #8 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #9 (line in Coconut source)
from prelude.Test.StateMachine.Types import Commands  #10 (line in Coconut source)
from prelude.Test.StateMachine.Types import Done  #10 (line in Coconut source)
from prelude.Test.StateMachine.Types import History  #10 (line in Coconut source)
from prelude.Test.StateMachine.Types import makeOperations  #10 (line in Coconut source)
from prelude.Test.StateMachine.Types import StateMachine  #10 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    class _coconut_data_fields_Predicate(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], Either[_coconut_typevar_B_0, Predicate[_coconut_typevar_A_0, _coconut_typevar_B_0]]]', 'Maybe[_coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #15 (line in Coconut source)
        __match_args__ = ('predApply', 'predFinish')  #15 (line in Coconut source)
        def __new__(cls,  #15 (line in Coconut source)
            predApply: '_coconut.typing.Callable[[_coconut_typevar_A_0], Either[_coconut_typevar_B_0, Predicate[_coconut_typevar_A_0, _coconut_typevar_B_0]]]',  #16 (line in Coconut source)
            predFinish: 'Maybe[_coconut_typevar_B_0]'):  #17 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def predApply(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], Either[_coconut_typevar_B_0, Predicate[_coconut_typevar_A_0, _coconut_typevar_B_0]]]':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def predFinish(self) -> 'Maybe[_coconut_typevar_B_0]':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    class _coconut_data_fields_Predicate(_coconut.NamedTuple("Predicate", [("predApply", '_coconut.typing.Callable[[_coconut_typevar_A_0], Either[_coconut_typevar_B_0, Predicate[_coconut_typevar_A_0, _coconut_typevar_B_0]]]'), ("predFinish", 'Maybe[_coconut_typevar_B_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #15 (line in Coconut source)
        __slots__ = ()  #15 (line in Coconut source)
class Predicate(_coconut_data_fields_Predicate[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #15 (line in Coconut source)
    """
    data Predicate a b = Predicate
        {predApply :: a -> Either b (Predicate a b), predFinish :: Maybe b}
    -- looks at one event after another until it knows what they are, or makes up its mind at the end
    """  #23 (line in Coconut source)

    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('predApply', 'predFinish')  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        predApply: _coconut.typing.Callable[[_coconut_typevar_A_0], Either[_coconut_typevar_B_0, Predicate[_coconut_typevar_A_0, _coconut_typevar_B_0]]]  #15 (line in Coconut source)
        predFinish: Maybe[_coconut_typevar_B_0]  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (predApply, predFinish,) = _coconut.data_field_getters(2)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)
    def __new__(cls,  #15 (line in Coconut source)
        predApply: _coconut.typing.Callable[[_coconut_typevar_A_0], Either[_coconut_typevar_B_0, Predicate[_coconut_typevar_A_0, _coconut_typevar_B_0]]],  #16 (line in Coconut source)
        predFinish: Maybe[_coconut_typevar_B_0]=nothing):  #17 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (predApply, predFinish))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #15 (line in Coconut source)
        _field_defaults = {"predFinish": __new__.__defaults__[0]}  #15 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> Predicate[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #25 (line in Coconut source)
        return Predicate(  #25 (line in Coconut source)
            _coconut_base_compose(self.predApply, (_coconut_partial(either, _coconut_base_compose(func, (Left, 0, False)), _coconut_base_compose(_coconut.operator.methodcaller("__fmap__", func), (Right, 0, False))), 0, False)),  #26 (line in Coconut source)
            self.predFinish.__fmap__(func))  #27 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('predApply', 'predFinish'))  #25 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #31 (line in Coconut source)

def predicate(func: _coconut.typing.Callable[[_coconut_typevar_A_1], Either[_coconut_typevar_B_1, Predicate[_coconut_typevar_A_1, _coconut_typevar_B_1]]]) -> Predicate[_coconut_typevar_A_1, _coconut_typevar_B_1]:  #31 (line in Coconut source)
    """
    predicate :: (a -> Either b (Predicate a b)) -> Predicate a b
    """  #34 (line in Coconut source)
    return Predicate(func)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(predicate)  #31 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def maximum(func: _coconut.typing.Callable[[_coconut_typevar_A_2], Maybe[_coconut_typevar_B_2]]) -> Predicate[_coconut_typevar_A_2, _coconut_typevar_B_2]:  #38 (line in Coconut source)
    """
    maximum :: Ord b => (a -> Maybe b) -> Predicate a b
    -- the greatest of what the function gives
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(_greatest)(func, nothing)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #38 (line in Coconut source)


def _greatest(  #46 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]],  #47 (line in Coconut source)
    so_far: Maybe[T.Any]  #48 (line in Coconut source)
    ) -> Predicate[T.Any, T.Any]:  #49 (line in Coconut source)
    return Predicate(lambda x: Right(_greatest(func, _greater(so_far, func(x)))), so_far)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_greatest)  #46 (line in Coconut source)


if TYPE_CHECKING:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def _greater(x: Maybe[T.Any], y: Maybe[T.Any]) -> Maybe[T.Any]:  #53 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_item_0 = x  #55 (line in Coconut source)
        _coconut_case_item_1 = y  #55 (line in Coconut source)
        if _coconut.bool():  #55 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #55 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Just)  #55 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #55 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #55 (line in Coconut source)
            return Just(max(_coconut_case_x_0, _coconut_case_y_0))  #55 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #56 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #56 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #56 (line in Coconut source)
            return _coconut_case_y_1  #56 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #57 (line in Coconut source)
        return _coconut_case_x_1  #57 (line in Coconut source)


else:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Maybe[T.Any]', "y": 'Maybe[T.Any]', "return": 'Maybe[T.Any]'})  #53 (line in Coconut source)
    def _greater(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #55 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #55 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #55 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #55 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[0]  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #55 (line in Coconut source)
                        _coconut_match_check_0 = None  #55 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                x = _coconut_match_set_name_x  #55 (line in Coconut source)
                y = _coconut_match_set_name_y  #55 (line in Coconut source)

                return _coconut_tail_call_of(Just)(max(x, y))  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #56 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #56 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5  #56 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #56 (line in Coconut source)
                        _coconut_match_check_0 = None  #56 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                y = _coconut_match_set_name_y  #56 (line in Coconut source)

                return y  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)

                return x  #57 (line in Coconut source)



        if not _coconut_match_check_0:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _greater', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #53 (line in Coconut source)




if TYPE_CHECKING:  #60 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #60 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #60 (line in Coconut source)
    def classify(predicates: _coconut.typing.Iterable[Predicate[_coconut_typevar_A_3, _coconut_typevar_B_3]], xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_B_3]:  #60 (line in Coconut source)
        """
    classify :: [Predicate a b] -> [a] -> [b]
    """  #60 (line in Coconut source)

        _coconut_where_found_0, _coconut_where_left_0 = reduce(_classified, xs, ([], list(predicates)))  #66 (line in Coconut source)


        return _coconut_where_found_0 + list(catMaybes(map(((lambda _coconut_obj: _coconut_obj.predFinish) if TYPE_CHECKING else _coconut.operator.attrgetter("predFinish")), _coconut_where_left_0)))  #65 (line in Coconut source)

else:  #60 (line in Coconut source)
    @_coconut_match_params('0 predicates, xs')  #60 (line in Coconut source)
    def classify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
        """
    classify :: [Predicate a b] -> [a] -> [b]
    """  #60 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not _coconut_match_check_1:  #65 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("predicates" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("predicates")  #65 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #65 (line in Coconut source)
                _coconut_match_set_name_predicates = _coconut_match_temp_7  #65 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                predicates = _coconut_match_set_name_predicates  #65 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #65 (line in Coconut source)

                _coconut_where_found_0, _coconut_where_left_0 = reduce(_classified, xs, ([], list(predicates)))  #66 (line in Coconut source)


                return _coconut_where_found_0 + list(catMaybes(map(((lambda _coconut_obj: _coconut_obj.predFinish) if TYPE_CHECKING else _coconut.operator.attrgetter("predFinish")), _coconut_where_left_0)))  #65 (line in Coconut source)


        if _coconut_match_check_1 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def classify[A, B]', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




def _classified(  #69 (line in Coconut source)
    so_far: (_coconut.typing.Tuple[T.List[T.Any], T.List[T.Any]]),  #70 (line in Coconut source)
    x: T.Any) -> (  #71 (line in Coconut source)
    _coconut.typing.Tuple[T.List[T.Any], T.List[T.Any]]):  #72 (line in Coconut source)
    _coconut_where_found_1, _coconut_where_predicates_0 = so_far  #74 (line in Coconut source)
    _coconut_where_more_0, _coconut_where_left_1 = partitionEithers([p.predApply(x) for p in _coconut_where_predicates_0])  #75 (line in Coconut source)


    return (_coconut_where_found_1 + list(_coconut_where_more_0), list(_coconut_where_left_1))  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classified)  #69 (line in Coconut source)


_coconut_typevar_Model_0 = _coconut.typing.TypeVar("_coconut_typevar_Model_0", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_Cmd_0 = _coconut.typing.TypeVar("_coconut_typevar_Cmd_0", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_Resp_0 = _coconut.typing.TypeVar("_coconut_typevar_Resp_0", infer_variance=True)  #78 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    class _coconut_data_fields_Event(_coconut.typing.Tuple['_coconut_typevar_Model_0', '_coconut_typevar_Cmd_0', '_coconut_typevar_Model_0', '_coconut_typevar_Resp_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0]):  #78 (line in Coconut source)
        __match_args__ = ('eventBefore', 'eventCmd', 'eventAfter', 'eventResp')  #78 (line in Coconut source)
        def __new__(cls,  #78 (line in Coconut source)
            eventBefore: '_coconut_typevar_Model_0',  #79 (line in Coconut source)
            eventCmd: '_coconut_typevar_Cmd_0',  #80 (line in Coconut source)
            eventAfter: '_coconut_typevar_Model_0',  #81 (line in Coconut source)
            eventResp: '_coconut_typevar_Resp_0'):  #82 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def eventBefore(self) -> '_coconut_typevar_Model_0':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def eventCmd(self) -> '_coconut_typevar_Cmd_0':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def eventAfter(self) -> '_coconut_typevar_Model_0':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def eventResp(self) -> '_coconut_typevar_Resp_0':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    class _coconut_data_fields_Event(_coconut.NamedTuple("Event", [("eventBefore", '_coconut_typevar_Model_0'), ("eventCmd", '_coconut_typevar_Cmd_0'), ("eventAfter", '_coconut_typevar_Model_0'), ("eventResp", '_coconut_typevar_Resp_0')]), _coconut.typing.Generic[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0]):  #78 (line in Coconut source)
        __slots__ = ()  #78 (line in Coconut source)
class Event(_coconut_data_fields_Event[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut.typing.Generic[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0]):  #78 (line in Coconut source)
    """
    data Event model cmd resp r = Event
        {eventBefore :: model r, eventCmd :: cmd r, eventAfter :: model r, eventResp :: resp r}
    """  #87 (line in Coconut source)


    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('eventBefore', 'eventCmd', 'eventAfter', 'eventResp')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        eventBefore: _coconut_typevar_Model_0  #78 (line in Coconut source)
        eventCmd: _coconut_typevar_Cmd_0  #78 (line in Coconut source)
        eventAfter: _coconut_typevar_Model_0  #78 (line in Coconut source)
        eventResp: _coconut_typevar_Resp_0  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eventBefore, eventCmd, eventAfter, eventResp,) = _coconut.data_field_getters(4)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eventBefore', 'eventCmd', 'eventAfter', 'eventResp'))  #78 (line in Coconut source)

def _events(  #90 (line in Coconut source)
    sm: StateMachine[T.Any, T.Any, T.Any],  #91 (line in Coconut source)
    done: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]  #92 (line in Coconut source)
    ) -> T.List[Event[T.Any, T.Any, T.Any]]:  #93 (line in Coconut source)
    """The changes to a model that commands and what they gave make."""  #94 (line in Coconut source)
    _coconut_where_steps_0 = list(done)  #99 (line in Coconut source)
    _coconut_where_models_0 = scan(lambda model, step: sm.transition(model, *step), _coconut_where_steps_0, sm.initModel)  #100 (line in Coconut source)


    return [  #95 (line in Coconut source)
        Event(before, cmd, after, resp)  #96 (line in Coconut source)
        for (before, after), (cmd, resp) in zip(windowsof(2, _coconut_where_models_0), _coconut_where_steps_0)]  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_events)  #90 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def execCmds(  #103 (line in Coconut source)
    sm: StateMachine[T.Any, T.Any, T.Any],  #104 (line in Coconut source)
    cmds: Commands[T.Any, T.Any]  #105 (line in Coconut source)
    ) -> T.List[Event[T.Any, T.Any, T.Any]]:  #106 (line in Coconut source)
    """
    execCmds :: StateMachine model cmd m resp -> Commands cmd resp -> [Event model cmd resp Symbolic]
    -- what commands should do, without running them
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(_events)(sm, [(c.command, c.response) for c in cmds.unCommands])  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execCmds)  #103 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def execHistory(  #114 (line in Coconut source)
    sm: StateMachine[T.Any, T.Any, T.Any],  #115 (line in Coconut source)
    hist: History[T.Any, T.Any]  #116 (line in Coconut source)
    ) -> T.List[Event[T.Any, T.Any, T.Any]]:  #117 (line in Coconut source)
    """
    execHistory ::
        StateMachine model cmd m resp -> History cmd resp -> [Event model cmd resp Concrete]
    -- what commands did, for a history in which only one runs at a time
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(_events)(sm, [  #123 (line in Coconut source)
        (op.command, op.response)  #124 (line in Coconut source)
        for op in makeOperations(hist.unHistory)  #125 (line in Coconut source)
        if (isinstance)(op, Done)])  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execHistory)  #114 (line in Coconut source)


__all__ = [  #130 (line in Coconut source)
    "Predicate",  #131 (line in Coconut source)
    "predicate",  #132 (line in Coconut source)
    "maximum",  #133 (line in Coconut source)
    "classify",  #134 (line in Coconut source)
    "Event",  #135 (line in Coconut source)
    "execCmds",  #136 (line in Coconut source)
    "execHistory"]  #137 (line in Coconut source)
