#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5d88a2cf

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Numeric/Backprop/Op.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Backprop.Op: functions that know their gradients.

An Op is a function of any number of arguments that gives a result, and a
function from the gradient by that result to the gradients by the arguments:

    from prelude.Numeric.Backprop.Op import op2, runOp
    timesOp = op2((x, y) => (x * y, d => (d * y, d * x)))
    runOp(timesOp, [3, 5])         # (15, [5, 3])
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.num import log  #14 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #16 (line in Coconut source)
from prelude.Control.Lens.Setter import set  #17 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #18 (line in Coconut source)
from prelude.Data.Coerce import coerce  #19 (line in Coconut source)
from prelude.Numeric.AD.Internal import ADNumber  #20 (line in Coconut source)
from prelude.Numeric.AD.Internal import Partials  #20 (line in Coconut source)
from prelude.Numeric.AD.Internal import _by_product  # NOQA (private)  #21 (line in Coconut source)
from prelude.Numeric.AD.Internal import _by_quotient  # NOQA (private)  #21 (line in Coconut source)
from prelude.Numeric.AD.Internal import _derivatives  # NOQA (private)  #21 (line in Coconut source)
from prelude.Numeric.Backprop.Class import add  #22 (line in Coconut source)
from prelude.Numeric.Backprop.Class import elements  #22 (line in Coconut source)
from prelude.Numeric.Backprop.Class import one  #22 (line in Coconut source)
from prelude.Numeric.Backprop.Class import zero  #22 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_Op(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], (_coconut.typing.Tuple[_coconut_typevar_A_0, (_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Iterable[T.Any]])])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __match_args__ = ('runOpWith',)  #25 (line in Coconut source)
        def __new__(cls, runOpWith: '_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], (_coconut.typing.Tuple[_coconut_typevar_A_0, (_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Iterable[T.Any]])])]'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def runOpWith(self) -> '_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], (_coconut.typing.Tuple[_coconut_typevar_A_0, (_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Iterable[T.Any]])])]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_Op(_coconut.NamedTuple("Op", [("runOpWith", '_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], (_coconut.typing.Tuple[_coconut_typevar_A_0, (_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Iterable[T.Any]])])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class Op(_coconut_data_fields_Op[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    newtype Op as a = Op {runOpWith :: Rec Identity as -> (a, a -> Rec Identity as)}
    """  #28 (line in Coconut source)


    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('runOpWith',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        runOpWith: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], (_coconut.typing.Tuple[_coconut_typevar_A_0, (_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Iterable[T.Any]])])]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runOpWith,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runOpWith',))  #25 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #31 (line in Coconut source)

def runOp(o: Op[_coconut_typevar_A_1], xs: _coconut.typing.Sequence[T.Any]) -> (_coconut.typing.Tuple[_coconut_typevar_A_1, T.List[T.Any]]):  #31 (line in Coconut source)
    """
    runOp :: Num a => Op as a -> Rec Identity as -> (a, Rec Identity as)
    -- the result, and the gradients by the arguments
    """  #35 (line in Coconut source)
    _coconut_where_y_0, _coconut_where_gradient_0 = o.runOpWith(xs)  #37 (line in Coconut source)


    return (_coconut_where_y_0, list(_coconut_where_gradient_0(one(_coconut_where_y_0))))  #36 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runOp)  #31 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #40 (line in Coconut source)

def evalOp(o: Op[_coconut_typevar_A_2], xs: _coconut.typing.Sequence[T.Any]) -> _coconut_typevar_A_2:  #40 (line in Coconut source)
    """
    evalOp :: Op as a -> Rec Identity as -> a
    """  #43 (line in Coconut source)
    return o.runOpWith(xs)[0]  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalOp)  #40 (line in Coconut source)


def gradOp(o: Op[T.Any], xs: _coconut.typing.Sequence[T.Any]) -> T.List[T.Any]:  #47 (line in Coconut source)
    """
    gradOp :: Num a => Op as a -> Rec Identity as -> Rec Identity as
    """  #50 (line in Coconut source)
    return runOp(o, xs)[1]  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gradOp)  #47 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #54 (line in Coconut source)

def gradOpWith(o: Op[_coconut_typevar_A_3], xs: _coconut.typing.Sequence[T.Any], d: _coconut_typevar_A_3) -> T.List[T.Any]:  #54 (line in Coconut source)
    """
    gradOpWith :: Op as a -> Rec Identity as -> a -> Rec Identity as
    -- given the gradient by the result
    """  #58 (line in Coconut source)
    return list(o.runOpWith(xs)[1](d))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gradOpWith)  #54 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #62 (line in Coconut source)

def op0(x: _coconut_typevar_A_4) -> Op[_coconut_typevar_A_4]:  #62 (line in Coconut source)
    """
    op0 :: a -> Op '[] a
    """  #65 (line in Coconut source)
    return Op(lambda _: (x, lambda _: []))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(op0)  #62 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #69 (line in Coconut source)

def opConst(x: _coconut_typevar_A_5) -> Op[_coconut_typevar_A_5]:  #69 (line in Coconut source)
    """
    opConst :: a -> Op as a
    -- the same result whatever the arguments are
    """  #73 (line in Coconut source)
    return Op(lambda xs: (x, lambda _: map(zero, xs)))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opConst)  #69 (line in Coconut source)


def _one_gradient(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])])], xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #77 (line in Coconut source)
    _coconut_where_y_1, _coconut_where_gradient_1 = func(*xs)  #79 (line in Coconut source)


    return (_coconut_where_y_1, lambda d: [_coconut_where_gradient_1(d),])  #78 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_gradient)  #77 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #82 (line in Coconut source)

def op1(func: _coconut.typing.Callable[[_coconut_typevar_A_6], (_coconut.typing.Tuple[_coconut_typevar_B_0, (_coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_A_6])])]) -> Op[_coconut_typevar_B_0]:  #82 (line in Coconut source)
    """
    op1 :: (a -> (b, b -> a)) -> Op '[a] b
    """  #85 (line in Coconut source)
    return Op(_coconut_partial(_one_gradient, func))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(op1)  #82 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #89 (line in Coconut source)

def op2(func: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_B_1], (_coconut.typing.Tuple[_coconut_typevar_C_0, (_coconut.typing.Callable[[_coconut_typevar_C_0], (_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_1])])])]) -> Op[_coconut_typevar_C_0]:  #89 (line in Coconut source)
    """
    op2 :: (a -> b -> (c, c -> (a, b))) -> Op '[a, b] c
    """  #92 (line in Coconut source)
    return Op(lambda xs: func(*xs))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(op2)  #89 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #96 (line in Coconut source)

def op3(func: _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_B_2, _coconut_typevar_C_1], (_coconut.typing.Tuple[_coconut_typevar_D_0, (_coconut.typing.Callable[[_coconut_typevar_D_0], (_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_2, _coconut_typevar_C_1])])])]) -> Op[_coconut_typevar_D_0]:  #96 (line in Coconut source)
    """
    op3 :: (a -> b -> c -> (d, d -> (a, b, c))) -> Op '[a, b, c] d
    """  #99 (line in Coconut source)
    return Op(lambda xs: func(*xs))  #100 (line in Coconut source)


#: idOp :: Op '[a] a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(op3)  #96 (line in Coconut source)


idOp: Op[T.Any] = op1(lambda x: (x, ident))  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)


#: opTup :: Op as (Rec Identity as)
#: -- all of the arguments
opTup: Op[T.Any] = Op(lambda xs: (tuple(xs), ident))  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def opIso(there: _coconut.typing.Callable[[_coconut_typevar_A_9], _coconut_typevar_B_3], back: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_A_9]) -> Op[_coconut_typevar_B_3]:  #112 (line in Coconut source)
    """
    opIso :: (a -> b) -> (b -> a) -> Op '[a] b
    -- for a type that's another one in a different form
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(op1)(lambda x: (there(x), back))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opIso)  #112 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def opIso2(there: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_B_4], _coconut_typevar_C_2], back: _coconut.typing.Callable[[_coconut_typevar_C_2], (_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_4])]) -> Op[_coconut_typevar_C_2]:  #120 (line in Coconut source)
    """
    opIso2 :: (a -> b -> c) -> (c -> (a, b)) -> Op '[a, b] c
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(op2)(lambda x, y: (there(x, y), back))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opIso2)  #120 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def opIso3(there: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_B_5, _coconut_typevar_C_3], _coconut_typevar_D_1], back: _coconut.typing.Callable[[_coconut_typevar_D_1], (_coconut.typing.Tuple[_coconut_typevar_A_11, _coconut_typevar_B_5, _coconut_typevar_C_3])]) -> Op[_coconut_typevar_D_1]:  #127 (line in Coconut source)
    """
    opIso3 :: (a -> b -> c -> d) -> (d -> (a, b, c)) -> Op '[a, b, c] d
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(op3)(lambda x, y, z: (there(x, y, z), back))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opIso3)  #127 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #134 (line in Coconut source)

def opIsoN(there: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], _coconut_typevar_A_12], back: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut.typing.Iterable[T.Any]]) -> Op[_coconut_typevar_A_12]:  #134 (line in Coconut source)
    """
    opIsoN :: (Rec Identity as -> b) -> (b -> Rec Identity as) -> Op as b
    """  #137 (line in Coconut source)
    return Op(lambda xs: (there(xs), back))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opIsoN)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def opCoerce(there: T.Any, back: T.Any) -> Op[T.Any]:  #141 (line in Coconut source)
    """
    opCoerce :: Coercible a b => Op '[a] b
    -- opCoerce(Sum[int], int) is from an int to a Sum
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(opIso)(_coconut_partial(coerce, there), _coconut_partial(coerce, back))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opCoerce)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def opLens(l: Lens) -> Op[T.Any]:  #149 (line in Coconut source)
    """
    opLens :: Num a => Lens' a b -> Op '[a] b
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(op1)(lambda x: (view(l, x), lambda d: set(l, d, zero(x))))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opLens)  #149 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def noGrad1(func: _coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_B_6]) -> Op[_coconut_typevar_B_6]:  #156 (line in Coconut source)
    """
    noGrad1 :: (a -> b) -> Op '[a] b
    -- a function whose gradient is an error, if it's needed
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(op1)(lambda x: (func(x), lambda _: error("Numeric.Backprop.Op.noGrad1: no gradient defined")))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noGrad1)  #156 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #164 (line in Coconut source)

def noGrad(func: _coconut.typing.Callable[..., _coconut_typevar_A_14]) -> Op[_coconut_typevar_A_14]:  #164 (line in Coconut source)
    """
    noGrad :: (Rec Identity as -> b) -> Op as b
    """  #167 (line in Coconut source)
    return Op(lambda xs: (func(*xs), lambda _: error("Numeric.Backprop.Op.noGrad: no gradient defined")))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noGrad)  #164 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #171 (line in Coconut source)

def composeOp(inner: _coconut.typing.Sequence[Op[T.Any]], outer: Op[_coconut_typevar_A_15]) -> Op[_coconut_typevar_A_15]:  #171 (line in Coconut source)
    """
    composeOp :: Rec (Op as) bs -> Op bs c -> Op as c
    -- an Op of what each of several others gives, all from the same arguments
    """  #175 (line in Coconut source)
    return Op(_coconut_partial(_composed, inner, outer))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composeOp)  #171 (line in Coconut source)


def _composed(inner: _coconut.typing.Sequence[Op[T.Any]], outer: Op[T.Any], xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #179 (line in Coconut source)
    _coconut_where_ran_0 = [o.runOpWith(xs) for o in inner]  #183 (line in Coconut source)
    _coconut_where_gradients_0 = [gradient for _, gradient in _coconut_where_ran_0]  #184 (line in Coconut source)
    _coconut_where_z_0, _coconut_where_final_0 = outer.runOpWith([y for y, _ in _coconut_where_ran_0])  #185 (line in Coconut source)


    return (_coconut_where_z_0, lambda d: _summed(xs, [gradient(dy) for gradient, dy in zip(_coconut_where_gradients_0, _coconut_where_final_0(d))]))  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_composed)  #179 (line in Coconut source)


def _summed(xs: _coconut.typing.Sequence[T.Any], gradients: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #188 (line in Coconut source)
    return reduce(lambda so_far, ds: list(map(add, so_far, ds)), gradients, list(map(zero, xs)))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summed)  #188 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def composeOp1(inner: Op[T.Any], outer: Op[_coconut_typevar_A_16]) -> Op[_coconut_typevar_A_16]:  #192 (line in Coconut source)
    """
    composeOp1 :: Op as b -> Op '[b] c -> Op as c
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(composeOp)([inner,], outer)  #196 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(composeOp1)  #192 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def _coconut_op_U7e_U2e(outer: Op[T.Any], inner: Op[T.Any]) -> Op[T.Any]:  #202 (line in Coconut source)
    """
    (~.) :: Op '[b] c -> Op as b -> Op as c
    -- composeOp1, with the outer one first
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(composeOp1)(inner, outer)  #207 (line in Coconut source)


# Arithmetic:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U2e)  #202 (line in Coconut source)


def fitted(x: T.Any, d: T.Any) -> T.Any:  #213 (line in Coconut source)
    """The gradient by x, from one that has a part for each time that x was used, as in 2 * vector."""  #214 (line in Coconut source)
    return sum(elements(d)) if (hasattr)(d, "__iter__") and not (  #215 (line in Coconut source)
        (hasattr)(x, "__iter__") or (isinstance)(d, ADNumber)  #216 (line in Coconut source)
        ) else d  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fitted)  #213 (line in Coconut source)


def opPartials(func: _coconut.typing.Callable[..., T.Any], partials: Partials) -> Op[T.Any]:  #220 (line in Coconut source)
    """An Op from the derivatives by each argument, which are given the arguments and the result."""  #221 (line in Coconut source)
    return Op(_coconut_partial(_with_partials, func, partials))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opPartials)  #220 (line in Coconut source)


def _with_partials(func: _coconut.typing.Callable[..., T.Any], partials: Partials, xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #225 (line in Coconut source)
    _coconut_where_y_2 = func(*xs)  #227 (line in Coconut source)


    return (_coconut_where_y_2, lambda d: [fitted(x, d * partial(*xs, _coconut_where_y_2)) for x, partial in zip(xs, partials)])  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_partials)  #225 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _of_one(name: str) -> Op[T.Any]:  #230 (line in Coconut source)
    _coconut_where_func_0, _coconut_where_derivative_0 = _derivatives[name]  #231 (line in Coconut source)


    #: these are Haskell's (+.), (-.), (*.), (/.), and (**.) :: Op '[a, a] a
    return _coconut_tail_call_of(opPartials)(_coconut_where_func_0, (_coconut_where_derivative_0,))  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_one)  #230 (line in Coconut source)


addOp: Op[T.Any] = opPartials((_coconut.operator.add), (const(1), const(1)))  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)
subOp: Op[T.Any] = opPartials((_coconut_minus), (const(1), const(-1)))  #236 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #236 (line in Coconut source)
mulOp: Op[T.Any] = opPartials((_coconut.operator.mul), _by_product)  #237 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #237 (line in Coconut source)
divOp: Op[T.Any] = opPartials((_coconut.operator.truediv), _by_quotient)  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)
powOp: Op[T.Any] = opPartials(  #239 (line in Coconut source)
    (_coconut.operator.pow), (lambda x, y, _: y * x**(y - 1), lambda x, _, z: z * log(x)))  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #239 (line in Coconut source)

#: logBaseOp :: Floating a => Op '[a, a] a
#: -- the base comes first
logBaseOp: Op[T.Any] = opPartials(  #245 (line in Coconut source)
    lambda b, x: log(x) / log(b),  #246 (line in Coconut source)
    (lambda b, _, y: -y / (log(b) * b), lambda b, x, _: 1 / (x * log(b))))  #247 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)

#: recipOp :: Fractional a => Op '[a] a
recipOp: Op[T.Any] = opPartials((_coconut_left_section(_coconut.operator.truediv, 1)), (lambda _, y: -y * y,))  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #251 (line in Coconut source)

#: the rest are all of the type Op '[a] a
negateOp = _of_one("neg")  #254 (line in Coconut source)
absOp = _of_one("abs")  #255 (line in Coconut source)
signumOp = _of_one("signum")  #256 (line in Coconut source)
expOp = _of_one("exp")  #257 (line in Coconut source)
logOp = _of_one("log")  #258 (line in Coconut source)
sqrtOp = _of_one("sqrt")  #259 (line in Coconut source)
sinOp = _of_one("sin")  #260 (line in Coconut source)
cosOp = _of_one("cos")  #261 (line in Coconut source)
tanOp = _of_one("tan")  #262 (line in Coconut source)
asinOp = _of_one("asin")  #263 (line in Coconut source)
acosOp = _of_one("acos")  #264 (line in Coconut source)
atanOp = _of_one("atan")  #265 (line in Coconut source)
sinhOp = _of_one("sinh")  #266 (line in Coconut source)
coshOp = _of_one("cosh")  #267 (line in Coconut source)
tanhOp = _of_one("tanh")  #268 (line in Coconut source)
asinhOp = _of_one("asinh")  #269 (line in Coconut source)
acoshOp = _of_one("acosh")  #270 (line in Coconut source)
atanhOp = _of_one("atanh")  #271 (line in Coconut source)


__all__ = ["_coconut_op_U7e_U2e",  #274 (line in Coconut source)
    "Op",  #276 (line in Coconut source)
    "runOp",  #277 (line in Coconut source)
    "evalOp",  #278 (line in Coconut source)
    "gradOp",  #279 (line in Coconut source)
    "gradOpWith",  #280 (line in Coconut source)
    "op0",  #281 (line in Coconut source)
    "opConst",  #282 (line in Coconut source)
    "op1",  #283 (line in Coconut source)
    "op2",  #284 (line in Coconut source)
    "op3",  #285 (line in Coconut source)
    "idOp",  #286 (line in Coconut source)
    "opTup",  #287 (line in Coconut source)
    "opIso",  #288 (line in Coconut source)
    "opIso2",  #289 (line in Coconut source)
    "opIso3",  #290 (line in Coconut source)
    "opIsoN",  #291 (line in Coconut source)
    "opCoerce",  #292 (line in Coconut source)
    "opLens",  #293 (line in Coconut source)
    "noGrad1",  #294 (line in Coconut source)
    "noGrad",  #295 (line in Coconut source)
    "composeOp",  #296 (line in Coconut source)
    "composeOp1",  #297 (line in Coconut source)
    "fitted",  #298 (line in Coconut source)
    "opPartials",  #299 (line in Coconut source)
    "addOp",  #300 (line in Coconut source)
    "subOp",  #301 (line in Coconut source)
    "mulOp",  #302 (line in Coconut source)
    "divOp",  #303 (line in Coconut source)
    "powOp",  #304 (line in Coconut source)
    "logBaseOp",  #305 (line in Coconut source)
    "recipOp",  #306 (line in Coconut source)
    "negateOp",  #307 (line in Coconut source)
    "absOp",  #308 (line in Coconut source)
    "signumOp",  #309 (line in Coconut source)
    "expOp",  #310 (line in Coconut source)
    "logOp",  #311 (line in Coconut source)
    "sqrtOp",  #312 (line in Coconut source)
    "sinOp",  #313 (line in Coconut source)
    "cosOp",  #314 (line in Coconut source)
    "tanOp",  #315 (line in Coconut source)
    "asinOp",  #316 (line in Coconut source)
    "acosOp",  #317 (line in Coconut source)
    "atanOp",  #318 (line in Coconut source)
    "sinhOp",  #319 (line in Coconut source)
    "coshOp",  #320 (line in Coconut source)
    "tanhOp",  #321 (line in Coconut source)
    "asinhOp",  #322 (line in Coconut source)
    "acoshOp",  #323 (line in Coconut source)
    "atanhOp"]  #324 (line in Coconut source)
