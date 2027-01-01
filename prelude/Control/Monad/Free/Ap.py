#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd2cfeb44

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Control/Monad/Free/Ap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Free.Ap (the free package): free monads whose ap puts the
instructions of its two programs together, with the instructions' own ap,
instead of doing one program after the other.

So an interpreter gets to see everything that doesn't depend on anything else at
once, and can do it all together: fetch from a database in one query, say.

    data Fetch(keys, cont):
        def __fmap__(self, func) = Fetch(self.keys, self.cont ..> func)
        def __ap__(self, other) = Fetch(
            self.keys + other.keys, found => self.cont(found)(other.cont(found))
        )

    fetch = key => liftF(Fetch([key], found => found[key]))

    # one Fetch, of both keys:
    liftA2((a, b) => a + b, fetch("a"), fetch("b"))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)

from prelude.base.classes import Monadic  #23 (line in Coconut source)
from prelude.base.classes import fmap  #23 (line in Coconut source)
from prelude.base.classes import ap  #23 (line in Coconut source)
from prelude.base.classes import asTypeOf  #23 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.Control.Monad.Free import Free  #25 (line in Coconut source)
from prelude.Control.Monad.Free import FreeMonad  #25 (line in Coconut source)
from prelude.Control.Monad.Free import Pure  #25 (line in Coconut source)
import prelude.Control.Monad.Free as _Free  #26 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_FreeAp(_coconut.typing.Tuple['FreeMonad[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __match_args__ = ('program',)  #29 (line in Coconut source)
        def __new__(cls, program: 'FreeMonad[_coconut_typevar_A_0]'):  #29 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def program(self) -> 'FreeMonad[_coconut_typevar_A_0]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_FreeAp(_coconut.NamedTuple("FreeAp", [("program", 'FreeMonad[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class FreeAp(_coconut_data_fields_FreeAp[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
    """
    data Free f a = Pure a | Free (f (Free f a))
    -- a Control.Monad.Free program, with the other ap
    """  #33 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('program',)  #29 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        program: FreeMonad[_coconut_typevar_A_0]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (program,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #29 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #29 (line in Coconut source)
        __iter_getitem__ = None  #29 (line in Coconut source)

    @staticmethod  #34 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> FreeAp[_coconut_typevar_B_0]:  #35 (line in Coconut source)
        return FreeAp(Pure(x))  #35 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> FreeAp[_coconut_typevar_B_1]:  #37 (line in Coconut source)
        return FreeAp(fmap(func, self.program))  #37 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], FreeAp[_coconut_typevar_B_2]]) -> FreeAp[_coconut_typevar_B_2]:  #39 (line in Coconut source)
        return FreeAp(self.program.__bind__(lambda x: ((asTypeOf)(func(x), self)).program))  #40 (line in Coconut source)


    def __ap__(self, other: T.Any) -> FreeAp[T.Any]:  #42 (line in Coconut source)
        return FreeAp(  #43 (line in Coconut source)
            _together(  #44 (line in Coconut source)
                _Free.resume(self.program), _Free.resume(((asTypeOf)(other, self)).program)))  #45 (line in Coconut source)


    def __repr__(self) -> str:  #49 (line in Coconut source)
        return "<FreeAp>"  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('program',))  #49 (line in Coconut source)

if TYPE_CHECKING:  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def _together(func: Either[T.Any, T.Any], x: Either[T.Any, T.Any]) -> FreeMonad[T.Any]:  #52 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #52 (line in Coconut source)
            if _coconut.isinstance(func, _coconut.unhandled_data_type(Right, 1)[0] or Right) and _coconut.isinstance(func, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #52 (line in Coconut source)
                pass  #52 (line in Coconut source)
            elif _coconut.isinstance(func, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #52 (line in Coconut source)
                _coconut.match_unhandled(func)  #52 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #52 (line in Coconut source)
                    pass  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #52 (line in Coconut source)
            elif _coconut.isinstance(func, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #52 (line in Coconut source)
                _coconut.match_unhandled(func)  #52 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #52 (line in Coconut source)
                    pass  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #52 (line in Coconut source)
            else:  #52 (line in Coconut source)
                _coconut.match_must_be_total(func)  #52 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_item_0 = func  #54 (line in Coconut source)
        _coconut_case_item_1 = x  #54 (line in Coconut source)
        if _coconut.bool():  #54 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Right)  #54 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #54 (line in Coconut source)
            _coconut_case_func_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_0))[0]  #54 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_1))[0]  #54 (line in Coconut source)
            return Pure(_coconut_case_func_0(_coconut_case_x_0))  #54 (line in Coconut source)
        _coconut_case_item_2 = func  #55 (line in Coconut source)
        _coconut_case_item_3 = x  #55 (line in Coconut source)
        if _coconut.bool():  #55 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Right)  #55 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Left)  #55 (line in Coconut source)
            _coconut_case_func_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_2))[0]  #55 (line in Coconut source)
            _coconut_case_fx_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_3))[0]  #55 (line in Coconut source)
            return Free(fmap(_coconut_partial(fmap, _coconut_case_func_1), _coconut_case_fx_0))  #55 (line in Coconut source)
        _coconut_case_item_4 = func  #56 (line in Coconut source)
        _coconut_case_item_5 = x  #56 (line in Coconut source)
        if _coconut.bool():  #56 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Left)  #56 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Right)  #56 (line in Coconut source)
            _coconut_case_fx_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_4))[0]  #56 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_5))[0]  #56 (line in Coconut source)
            return Free(fmap(_coconut_lambda_partial(fmap, lambda func: func(_coconut_case_x_1)), _coconut_case_fx_1))  #56 (line in Coconut source)
        _coconut_case_item_6 = func  #57 (line in Coconut source)
        _coconut_case_item_7 = x  #57 (line in Coconut source)
        if _coconut.bool():  #57 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Left)  #57 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Left)  #57 (line in Coconut source)
            _coconut_case_fx_2 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_6))[0]  #57 (line in Coconut source)
            fy = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_7))[0]  #57 (line in Coconut source)
            return Free(  #57 (line in Coconut source)
                (ap)(fmap((lambda f: lambda x: (FreeAp(f).__ap__(FreeAp(x))).program), _coconut_case_fx_2), fy))  #58 (line in Coconut source)


        raise _coconut.NotImplementedError  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    @_coconut_match_params('2 func, x', {"func": 'Either[T.Any, T.Any]', "x": 'Either[T.Any, T.Any]', "return": 'FreeMonad[T.Any]'})  #52 (line in Coconut source)
    def _together(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #52 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
        if not TYPE_CHECKING:  #52 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_match_temp_2 = _coconut_match_temp_3 = _coconut_sentinel  #52 (line in Coconut source)
        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if not TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) if _coconut_match_args_len == 2 else False  #54 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #54 (line in Coconut source)
                if _coconut_match_args_len == 2:  #54 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #54 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #54 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)))) and (_coconut.isinstance(_coconut_match_temp_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #54 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_1 is not None):  #54 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_0[0]  #54 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_0 = True  #54 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #54 (line in Coconut source)
                            _coconut_match_check_0 = None  #54 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Right, 'Right', 1, ())  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    func = _coconut_match_set_name_func  #54 (line in Coconut source)
                    x = _coconut_match_set_name_x  #54 (line in Coconut source)

                    return _coconut_tail_call_of(Pure)(func(x))  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #55 (line in Coconut source)
                if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #55 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #55 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)))) and (_coconut.isinstance(_coconut_match_temp_7, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #55 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #55 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                        if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_3 is not None):  #55 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_8[0]  #55 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_match_temp_3[0]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_0 = True  #55 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #55 (line in Coconut source)
                            _coconut_match_check_0 = None  #55 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Right, 'Right', 1, ())  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    func = _coconut_match_set_name_func  #55 (line in Coconut source)
                    fx = _coconut_match_set_name_fx  #55 (line in Coconut source)

                    return _coconut_tail_call_of(Free)(fmap(_coconut_partial(fmap, func), fx))  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if not TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) if _coconut_match_args_len == 2 else False  #56 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #56 (line in Coconut source)
                if _coconut_match_args_len == 2:  #56 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #56 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))) and ((not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_10 or _coconut.isinstance(_coconut_match_temp_10, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)))):  #56 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_9, Left, 'Left', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #56 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_11 is not None):  #56 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_match_temp_2[0]  #56 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_0 = True  #56 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #56 (line in Coconut source)
                            _coconut_match_check_0 = None  #56 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, Left, 'Left', 1, ())  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    fx = _coconut_match_set_name_fx  #56 (line in Coconut source)
                    x = _coconut_match_set_name_x  #56 (line in Coconut source)

                    return _coconut_tail_call_of(Free)(fmap(_coconut_lambda_partial(fmap, lambda func: func(x)), fx))  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #57 (line in Coconut source)
                if _coconut_match_args_len == 2:  #57 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #57 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))) and ((not TYPE_CHECKING and _coconut_match_temp_3 is _coconut_match_temp_13 or _coconut.isinstance(_coconut_match_temp_13, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))):  #57 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #57 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_13 else _coconut_match_temp_13  # type: _coconut_matched_fields  #57 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #57 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_match_temp_14[0]  #57 (line in Coconut source)
                            _coconut_match_set_name_fy = _coconut_match_temp_15[0]  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_0 = True  #57 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #57 (line in Coconut source)
                            _coconut_match_check_0 = None  #57 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, Left, 'Left', 1, ())  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    fx = _coconut_match_set_name_fx  #57 (line in Coconut source)
                    fy = _coconut_match_set_name_fy  #57 (line in Coconut source)

                    return _coconut_tail_call_of(Free)(  #57 (line in Coconut source)
                        (ap)(fmap((lambda f: lambda x: (FreeAp(f).__ap__(FreeAp(x))).program), fx), fy))  #58 (line in Coconut source)



        if not _coconut_match_check_0:  #52 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _together', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #52 (line in Coconut source)




def liftF(fx: T.Any) -> FreeAp[T.Any]:  #62 (line in Coconut source)
    """
    liftF :: Functor f => f a -> Free f a
    -- the program that runs the single instruction fx
    """  #66 (line in Coconut source)
    return FreeAp(_Free.liftF(fx))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftF)  #62 (line in Coconut source)


def wrap(fx: T.Any) -> FreeAp[T.Any]:  #70 (line in Coconut source)
    """
    wrap :: f (Free f a) -> Free f a
    """  #73 (line in Coconut source)
    return FreeAp(Free(fmap(((lambda _coconut_obj: _coconut_obj.program) if TYPE_CHECKING else _coconut.operator.attrgetter("program")), fx)))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrap)  #70 (line in Coconut source)


def _program(m: T.Any) -> FreeMonad[T.Any]:  #77 (line in Coconut source)
    return ((asTypeOf)(m, FreeAp(Pure(None)))).program  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_program)  #77 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def foldFree(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #80 (line in Coconut source)
    """
    foldFree :: Monad m => (forall x. f x -> m x) -> Free f a -> m a
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(_Free.foldFree)(nat, _program(m))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldFree)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def iterM(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #87 (line in Coconut source)
    """
    iterM :: (Applicative m, Monad m, Functor f) => (f (m a) -> m a) -> Free f a -> m a
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(_Free.iterM)(alg, _program(m))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterM)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def iter(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #94 (line in Coconut source)
    """
    iter :: Functor f => (f a -> a) -> Free f a -> a
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(_Free.iter)(alg, _program(m))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iter)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def retract(m: T.Any) -> T.Any:  #101 (line in Coconut source)
    """
    retract :: (Applicative f, Monad f) => Free f a -> f a
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(_Free.retract)(_program(m))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retract)  #101 (line in Coconut source)


def hoistFree(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeAp[T.Any]:  #108 (line in Coconut source)
    """
    hoistFree :: Functor g => (forall a. f a -> g a) -> Free f b -> Free g b
    """  #111 (line in Coconut source)
    return FreeAp(_Free.hoistFree(nat, _program(m)))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistFree)  #108 (line in Coconut source)


def cutoff(n: int, m: T.Any) -> FreeAp[T.Any]:  #115 (line in Coconut source)
    """
    cutoff :: (Functor f, Alternative f) => Integer -> Free f a -> Free f (Maybe a)
    """  #118 (line in Coconut source)
    return FreeAp(_Free.cutoff(n, _program(m)))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutoff)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def toFreeT(m: T.Any) -> T.Any:  #122 (line in Coconut source)
    """
    toFreeT :: (Functor f, Monad m) => Free f a -> FreeT f m a
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(_Free.toFreeT)(_program(m))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFreeT)  #122 (line in Coconut source)


__all__ = [  #129 (line in Coconut source)
    "FreeAp",  #130 (line in Coconut source)
    "liftF",  #131 (line in Coconut source)
    "wrap",  #132 (line in Coconut source)
    "foldFree",  #133 (line in Coconut source)
    "iterM",  #134 (line in Coconut source)
    "iter",  #135 (line in Coconut source)
    "retract",  #136 (line in Coconut source)
    "hoistFree",  #137 (line in Coconut source)
    "cutoff",  #138 (line in Coconut source)
    "toFreeT"]  #139 (line in Coconut source)
