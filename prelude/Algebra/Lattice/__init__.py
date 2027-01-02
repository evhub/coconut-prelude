#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd2e12518

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Algebra/Lattice/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Lattice (the lattices package): types whose values have a least
value above any two of them (their join) and a greatest one below them
(their meet).

    join({1, 2}, {2, 3}) == {1, 2, 3}
    meet({"x": {1, 2}, "y": {3}}, {"x": {2}}) == {"x": {2}}
    joins([Ordered(3), Ordered(5)]) == Ordered(5)

Haskell's (\\/) and (/\\) are Python's | and &, which sets and bools have
already, and so do the types in Algebra.Lattice's other modules: (|) is join
and (&) is meet for them (and for a type of your own, which is a lattice if
it has __or__ and __and__, and maybe __bottom__ and __top__). join and meet
also work on the types whose | means something else, or nothing: mappings,
tuples, functions, and Either, piece by piece, and All, Any, Endo, Identity,
Tagged, and Const. In a Heyting algebra (see Algebra.Heyting) there's also
implication.

bottom and top are placeholders (like mempty) that take the type of what
they're combined with. Numbers aren't a lattice in only one way, so wrap them
in Ordered (max and min) or Divisibility (lcm and gcd).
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



if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #25 (line in Coconut source)
from collections.abc import Set as _Set  #25 (line in Coconut source)
from functools import reduce as _reduce  #26 (line in Coconut source)
from numbers import Number as _Number  #27 (line in Coconut source)

from prelude.base.classes import asTypeOf  #29 (line in Coconut source)
from prelude.base.classes import ByType  #29 (line in Coconut source)
from prelude.base.classes import Polymorphic  #29 (line in Coconut source)
from prelude.base.classes import _is_function  #29 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #29 (line in Coconut source)
from prelude.base.deriving import deriving  #32 (line in Coconut source)
from prelude.base.deriving import Read  #32 (line in Coconut source)
from prelude.base.enum import enumFrom  #33 (line in Coconut source)
from prelude.base.enum import minBound  #33 (line in Coconut source)
from prelude.base.foldable import toList  #34 (line in Coconut source)
from prelude.base.instances import defines  #35 (line in Coconut source)
from prelude.base.instances import method  #35 (line in Coconut source)
from prelude.base.instances import noInstance  #35 (line in Coconut source)
from prelude.base.newtype import Newtype  #36 (line in Coconut source)
from prelude.base.types import Either  #37 (line in Coconut source)
from prelude.base.types import Left  #37 (line in Coconut source)
from prelude.base.types import Right  #37 (line in Coconut source)
from prelude.Algebra.PartialOrd import unsafeGfpFrom  #38 (line in Coconut source)
from prelude.Algebra.PartialOrd import unsafeLfpFrom  #38 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #39 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #40 (line in Coconut source)
from prelude.Data.Map import intersectionWith  #41 (line in Coconut source)
from prelude.Data.Map import unionWith  #41 (line in Coconut source)
from prelude.Data.Monoid import All  #42 (line in Coconut source)
from prelude.Data.Monoid import Any  #42 (line in Coconut source)
from prelude.Data.Monoid import Endo  #42 (line in Coconut source)
from prelude.Data.Tagged import Tagged  #43 (line in Coconut source)


#: the wrappers that are lattices in the same way as what's in them
_transparent: (_coconut.typing.Tuple[type, ...]) = (All, Any, Endo, Identity, Tagged, Const)  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)


def _is_transparent(x: T.Any) -> bool:  #50 (line in Coconut source)
    return (isinstance)(x, _transparent)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_transparent)  #50 (line in Coconut source)


def _has_operator(x: T.Any, name: str) -> bool:  #53 (line in Coconut source)
    """Whether that's join or meet for x (which it isn't for a number or a type)."""  #54 (line in Coconut source)
    return (  #55 (line in Coconut source)
        (defines)(x, name)  #56 (line in Coconut source)
        and not (_coconut.isinstance)(x, type) and ((_coconut.isinstance)(  #57 (line in Coconut source)
        x, bool) or not (isinstance)(x, _Number)))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_operator)  #53 (line in Coconut source)


def _is_kind(example: T.Any, kind: T.Any) -> bool:  #62 (line in Coconut source)
    """Whether example is a value of a type, or the type itself."""  #63 (line in Coconut source)
    return issubclass(example, kind) if (_coconut.isinstance)(example, type) else (isinstance)(example, kind)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_kind)  #62 (line in Coconut source)


if TYPE_CHECKING:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def _universe(example: T.Any) -> frozenset[T.Any]:  #67 (line in Coconut source)
        """Every value of an example's type."""  #67 (line in Coconut source)

        _coconut_case_x_0 = example  #71 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_0, int) and not (_coconut.isinstance)(_coconut_case_x_0, bool):  #71 (line in Coconut source)
            return noInstance("Finite", _coconut_case_x_0)  #71 (line in Coconut source)
        _coconut_case_x_1 = example  #72 (line in Coconut source)
        return frozenset(enumFrom(minBound(_coconut_case_x_1)))  #72 (line in Coconut source)


else:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    @_coconut_match_params('1 example', {"example": 'T.Any', "return": 'frozenset[T.Any]'})  #67 (line in Coconut source)
    def _universe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """Every value of an example's type."""  #67 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #67 (line in Coconut source)
        # (there are too many ints for a set of them all)
        if not _coconut_match_check_0:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                x = _coconut_match_set_name_x  #71 (line in Coconut source)
                if (_coconut.isinstance)(x, int) and not (_coconut.isinstance)(x, bool):  #71 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Finite", x)  #71 (line in Coconut source)
                else:  #71 (line in Coconut source)
                    _coconut_match_check_0 = False  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)

                return frozenset(enumFrom(minBound(x)))  #72 (line in Coconut source)



        if _coconut_match_check_0 is False:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _universe', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)




if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def join(x: T.Any, y: T.Any) -> T.Any:  #75 (line in Coconut source)
        """
    (\\/) :: Lattice a => a -> a -> a
    -- the least value that's greater than (or the same as) both
    """  #75 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_item_0 = x  #81 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #81 (line in Coconut source)
        _coconut_case_item_1 = y  #81 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #81 (line in Coconut source)
        if _coconut.bool():  #81 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #81 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #81 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_0  #81 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_1  #81 (line in Coconut source)
            return ByType(  #81 (line in Coconut source)
                "join", lambda example: join((asTypeOf)(_coconut_case_x_2, example), (asTypeOf)(_coconut_case_y_0, example)))  #82 (line in Coconut source)
        _coconut_case_x_3 = x  #84 (line in Coconut source)
        _coconut_case_y_1 = y  #84 (line in Coconut source)
        if _coconut_case_x_3 is bottom:  #84 (line in Coconut source)
            return _coconut_case_y_1  #84 (line in Coconut source)
        _coconut_case_y_2 = _coconut_sentinel  #85 (line in Coconut source)
        _coconut_case_x_4 = x  #85 (line in Coconut source)
        if _coconut_case_y_2 is bottom:  #85 (line in Coconut source)
            return _coconut_case_x_4  #85 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #86 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #86 (line in Coconut source)
            _coconut_case_y_3 = _coconut_sentinel  #86 (line in Coconut source)
            _coconut_case_x_5 = x  #86 (line in Coconut source)
            return join((asTypeOf)(_coconut_case_x_5, _coconut_case_y_3), _coconut_case_y_3)  #86 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #87 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_3):  #87 (line in Coconut source)
            _coconut_case_y_4 = y  #87 (line in Coconut source)
            return join(x, (asTypeOf)(_coconut_case_y_4, x))  #87 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #88 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #88 (line in Coconut source)
            _coconut_case_x_6 = x  #88 (line in Coconut source)
            return unionWith(join, _coconut_case_x_6, y)  #88 (line in Coconut source)
        _coconut_case_item_2 = x  #89 (line in Coconut source)
        if _coconut.bool():  #89 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #89 (line in Coconut source)
            return tuple(map(join, _coconut_case_x_7, y))  #89 (line in Coconut source)
        _coconut_case_item_3 = x  #90 (line in Coconut source)
        _coconut_case_item_4 = y  #90 (line in Coconut source)
        if _coconut.bool():  #90 (line in Coconut source)
            _coconut_case_x_8 = _coconut_case_y_5 = _coconut_sentinel  #90 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Right)  #90 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Right)  #90 (line in Coconut source)
            return Right(join(_coconut_case_x_8, _coconut_case_y_5))  #90 (line in Coconut source)
        _coconut_case_item_5 = x  #91 (line in Coconut source)
        _coconut_case_item_6 = y  #91 (line in Coconut source)
        if _coconut.bool():  #91 (line in Coconut source)
            _coconut_case_x_9 = _coconut_case_y_6 = _coconut_sentinel  #91 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Left)  #91 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Left)  #91 (line in Coconut source)
            return Left(join(_coconut_case_x_9, _coconut_case_y_6))  #91 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Either, _coconut.typing.cast(Either, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #92 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #92 (line in Coconut source)
            _coconut_case_x_10 = _coconut_case_y_7 = _coconut_sentinel  #92 (line in Coconut source)
            return _coconut_case_x_10 if (isinstance)(_coconut_case_x_10, Right) else _coconut_case_y_7  #92 (line in Coconut source)
        _coconut_case_item_7 = x  #93 (line in Coconut source)
        if _coconut.bool():  #93 (line in Coconut source)
            _coconut_case_x_11 = _coconut_case_y_8 = _coconut_sentinel  #93 (line in Coconut source)
            return type(_coconut_case_x_11)(join(_coconut_case_x_11.unwrap(), _coconut_case_y_8.unwrap()))  #93 (line in Coconut source)
        _coconut_case_x_12 = _coconut_case_y_9 = _coconut_sentinel  #94 (line in Coconut source)
        if _has_operator(_coconut_case_x_12, "__or__"):  #94 (line in Coconut source)
            return _coconut_case_x_12 | _coconut_case_y_9  #94 (line in Coconut source)
        _coconut_case_item_8 = x  #95 (line in Coconut source)
        if _coconut.bool():  #95 (line in Coconut source)
            _coconut_case_x_13 = _coconut_case_y_10 = _coconut_sentinel  #95 (line in Coconut source)
            return lambda z: join(_coconut_case_x_13(z), _coconut_case_y_10(z))  #95 (line in Coconut source)
        _coconut_case_x_14 = _coconut_sentinel  #96 (line in Coconut source)
        return noInstance("Lattice", _coconut_case_x_14)  #96 (line in Coconut source)


else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #75 (line in Coconut source)
    def join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
        """
    (\\/) :: Lattice a => a -> a -> a
    -- the least value that's greater than (or the same as) both
    """  #75 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
        if not _coconut_match_check_1:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #81 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #81 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, Polymorphic):  #81 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #81 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, Polymorphic):  #81 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)
                y = _coconut_match_set_name_y  #81 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #81 (line in Coconut source)
                    "join", lambda example: join((asTypeOf)(x, example), (asTypeOf)(y, example)))  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #84 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #84 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #84 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_5  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                x = _coconut_match_set_name_x  #84 (line in Coconut source)
                y = _coconut_match_set_name_y  #84 (line in Coconut source)
                if x is bottom:  #84 (line in Coconut source)

                    return y  #84 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut_match_check_1 = False  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #85 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #85 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #85 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_7  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)
                y = _coconut_match_set_name_y  #85 (line in Coconut source)
                if y is bottom:  #85 (line in Coconut source)

                    return x  #85 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    _coconut_match_check_1 = False  #85 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #86 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, Polymorphic):  #86 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #86 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_9  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)
                y = _coconut_match_set_name_y  #86 (line in Coconut source)

                return _coconut_tail_call_of(join)((asTypeOf)(x, y), y)  #86 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #87 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #87 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, Polymorphic):  #87 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_11  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_1 = True  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)
                y = _coconut_match_set_name_y  #87 (line in Coconut source)

                return _coconut_tail_call_of(join)(x, (asTypeOf)(y, x))  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #88 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #88 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, _Mapping):  #88 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #88 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_13  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_match_check_1:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)
                y = _coconut_match_set_name_y  #88 (line in Coconut source)

                return _coconut_tail_call_of(unionWith)(join, x, y)  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #89 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #89 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_14):  #89 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #89 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_15  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                x = _coconut_match_set_name_x  #89 (line in Coconut source)
                y = _coconut_match_set_name_y  #89 (line in Coconut source)

                return tuple(map(join, x, y))  #89 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #90 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_16, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) and (_coconut.isinstance(_coconut_match_temp_17, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #90 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Right, 'Right', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Right, 'Right', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_19 is not None):  #90 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_19[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_1 = True  #90 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #90 (line in Coconut source)
                        _coconut_match_check_1 = None  #90 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, Right, 'Right', 1, ())  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)
                y = _coconut_match_set_name_y  #90 (line in Coconut source)

                return _coconut_tail_call_of(Right)(join(x, y))  #90 (line in Coconut source)

        if not _coconut_match_check_1:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #91 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #91 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_20, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) and (_coconut.isinstance(_coconut_match_temp_21, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #91 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, Left, 'Left', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Left, 'Left', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_23 is not None):  #91 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22[0]  #91 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_23[0]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_1 = True  #91 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #91 (line in Coconut source)
                        _coconut_match_check_1 = None  #91 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, Left, 'Left', 1, ())  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)
                x = _coconut_match_set_name_x  #91 (line in Coconut source)
                y = _coconut_match_set_name_y  #91 (line in Coconut source)

                return _coconut_tail_call_of(Left)(join(x, y))  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #92 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #92 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, Either):  #92 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #92 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_25  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)
                y = _coconut_match_set_name_y  #92 (line in Coconut source)

                return x if (isinstance)(x, Right) else y  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #93 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #93 (line in Coconut source)
                if (_is_transparent)(_coconut_match_temp_26):  #93 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #93 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_27  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)
                y = _coconut_match_set_name_y  #93 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(join(x.unwrap(), y.unwrap()))  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #94 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #94 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_29  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)
                y = _coconut_match_set_name_y  #94 (line in Coconut source)
                if _has_operator(x, "__or__"):  #94 (line in Coconut source)

                    return x | y  #94 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    _coconut_match_check_1 = False  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #95 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #95 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_30):  #95 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #95 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_31  #95 (line in Coconut source)
                    if not _coconut_match_kwargs:  #95 (line in Coconut source)
                        _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                x = _coconut_match_set_name_x  #95 (line in Coconut source)
                y = _coconut_match_set_name_y  #95 (line in Coconut source)

                return lambda z: join(x(z), y(z))  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Lattice", x)  #96 (line in Coconut source)



        if not _coconut_match_check_1:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def join', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #75 (line in Coconut source)




if TYPE_CHECKING:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def meet(x: T.Any, y: T.Any) -> T.Any:  #99 (line in Coconut source)
        """
    (/\\) :: Lattice a => a -> a -> a
    -- the greatest value that's less than (or the same as) both
    """  #99 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_item_9 = x  #105 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #105 (line in Coconut source)
        _coconut_case_item_10 = y  #105 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #105 (line in Coconut source)
        if _coconut.bool():  #105 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_6)  #105 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_7)  #105 (line in Coconut source)
            _coconut_case_x_15 = _coconut_case_item_9  #105 (line in Coconut source)
            _coconut_case_y_11 = _coconut_case_item_10  #105 (line in Coconut source)
            return ByType(  #105 (line in Coconut source)
                "meet", lambda example: meet((asTypeOf)(_coconut_case_x_15, example), (asTypeOf)(_coconut_case_y_11, example)))  #106 (line in Coconut source)
        _coconut_case_x_16 = x  #108 (line in Coconut source)
        _coconut_case_y_12 = y  #108 (line in Coconut source)
        if _coconut_case_x_16 is top:  #108 (line in Coconut source)
            return _coconut_case_y_12  #108 (line in Coconut source)
        _coconut_case_y_13 = _coconut_sentinel  #109 (line in Coconut source)
        _coconut_case_x_17 = x  #109 (line in Coconut source)
        if _coconut_case_y_13 is top:  #109 (line in Coconut source)
            return _coconut_case_x_17  #109 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_8):  #110 (line in Coconut source)
            _coconut_case_y_14 = _coconut_sentinel  #110 (line in Coconut source)
            _coconut_case_x_18 = x  #110 (line in Coconut source)
            return meet((asTypeOf)(_coconut_case_x_18, _coconut_case_y_14), _coconut_case_y_14)  #110 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #111 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_9):  #111 (line in Coconut source)
            _coconut_case_y_15 = y  #111 (line in Coconut source)
            return meet(x, (asTypeOf)(_coconut_case_y_15, x))  #111 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #112 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_10):  #112 (line in Coconut source)
            _coconut_case_x_19 = x  #112 (line in Coconut source)
            return intersectionWith(meet, _coconut_case_x_19, y)  #112 (line in Coconut source)
        _coconut_case_item_11 = x  #113 (line in Coconut source)
        if _coconut.bool():  #113 (line in Coconut source)
            _coconut_case_x_20 = _coconut_sentinel  #113 (line in Coconut source)
            return tuple(map(meet, _coconut_case_x_20, y))  #113 (line in Coconut source)
        _coconut_case_item_12 = x  #114 (line in Coconut source)
        _coconut_case_item_13 = y  #114 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            _coconut_case_x_21 = _coconut_case_y_16 = _coconut_sentinel  #114 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, Right)  #114 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, Right)  #114 (line in Coconut source)
            return Right(meet(_coconut_case_x_21, _coconut_case_y_16))  #114 (line in Coconut source)
        _coconut_case_item_14 = x  #115 (line in Coconut source)
        _coconut_case_item_15 = y  #115 (line in Coconut source)
        if _coconut.bool():  #115 (line in Coconut source)
            _coconut_case_x_22 = _coconut_case_y_17 = _coconut_sentinel  #115 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, Left)  #115 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, Left)  #115 (line in Coconut source)
            return Left(meet(_coconut_case_x_22, _coconut_case_y_17))  #115 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Either, _coconut.typing.cast(Either, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #116 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_11):  #116 (line in Coconut source)
            _coconut_case_x_23 = _coconut_case_y_18 = _coconut_sentinel  #116 (line in Coconut source)
            return _coconut_case_x_23 if (isinstance)(_coconut_case_x_23, Left) else _coconut_case_y_18  #116 (line in Coconut source)
        _coconut_case_item_16 = x  #117 (line in Coconut source)
        if _coconut.bool():  #117 (line in Coconut source)
            _coconut_case_x_24 = _coconut_case_y_19 = _coconut_sentinel  #117 (line in Coconut source)
            return type(_coconut_case_x_24)(meet(_coconut_case_x_24.unwrap(), _coconut_case_y_19.unwrap()))  #117 (line in Coconut source)
        _coconut_case_x_25 = _coconut_case_y_20 = _coconut_sentinel  #118 (line in Coconut source)
        if _has_operator(_coconut_case_x_25, "__and__"):  #118 (line in Coconut source)
            return _coconut_case_x_25 & _coconut_case_y_20  #118 (line in Coconut source)
        _coconut_case_item_17 = x  #119 (line in Coconut source)
        if _coconut.bool():  #119 (line in Coconut source)
            _coconut_case_x_26 = _coconut_case_y_21 = _coconut_sentinel  #119 (line in Coconut source)
            return lambda z: meet(_coconut_case_x_26(z), _coconut_case_y_21(z))  #119 (line in Coconut source)
        _coconut_case_x_27 = _coconut_sentinel  #120 (line in Coconut source)
        return noInstance("Lattice", _coconut_case_x_27)  #120 (line in Coconut source)


else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #99 (line in Coconut source)
    def meet(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """
    (/\\) :: Lattice a => a -> a -> a
    -- the greatest value that's less than (or the same as) both
    """  #99 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #99 (line in Coconut source)
        if not _coconut_match_check_2:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #105 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #105 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, Polymorphic):  #105 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #105 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_33, Polymorphic):  #105 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_33  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_2 = True  #105 (line in Coconut source)
            if _coconut_match_check_2:  #105 (line in Coconut source)
                x = _coconut_match_set_name_x  #105 (line in Coconut source)
                y = _coconut_match_set_name_y  #105 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #105 (line in Coconut source)
                    "meet", lambda example: meet((asTypeOf)(x, example), (asTypeOf)(y, example)))  #106 (line in Coconut source)

        if not _coconut_match_check_2:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_34  #108 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_35  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_2 = True  #108 (line in Coconut source)
            if _coconut_match_check_2:  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)
                y = _coconut_match_set_name_y  #108 (line in Coconut source)
                if x is top:  #108 (line in Coconut source)

                    return y  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    _coconut_match_check_2 = False  #108 (line in Coconut source)

        if not _coconut_match_check_2:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #109 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_37  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_2 = True  #109 (line in Coconut source)
            if _coconut_match_check_2:  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)
                y = _coconut_match_set_name_y  #109 (line in Coconut source)
                if y is top:  #109 (line in Coconut source)

                    return x  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_2 = False  #109 (line in Coconut source)

        if not _coconut_match_check_2:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #110 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #110 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_38, Polymorphic):  #110 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38  #110 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_39  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_2 = True  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)
                y = _coconut_match_set_name_y  #110 (line in Coconut source)

                return _coconut_tail_call_of(meet)((asTypeOf)(x, y), y)  #110 (line in Coconut source)

        if not _coconut_match_check_2:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #111 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #111 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_40  #111 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_41, Polymorphic):  #111 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_41  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_2 = True  #111 (line in Coconut source)
            if _coconut_match_check_2:  #111 (line in Coconut source)
                x = _coconut_match_set_name_x  #111 (line in Coconut source)
                y = _coconut_match_set_name_y  #111 (line in Coconut source)

                return _coconut_tail_call_of(meet)(x, (asTypeOf)(y, x))  #111 (line in Coconut source)

        if not _coconut_match_check_2:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #112 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #112 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_42, _Mapping):  #112 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_42  #112 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_43  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_2 = True  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)
                y = _coconut_match_set_name_y  #112 (line in Coconut source)

                return _coconut_tail_call_of(intersectionWith)(meet, x, y)  #112 (line in Coconut source)

        if not _coconut_match_check_2:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #113 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #113 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_44):  #113 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_44  #113 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_45  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_2 = True  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)
                x = _coconut_match_set_name_x  #113 (line in Coconut source)
                y = _coconut_match_set_name_y  #113 (line in Coconut source)

                return tuple(map(meet, x, y))  #113 (line in Coconut source)

        if not _coconut_match_check_2:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2:  #114 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1]  #114 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_46, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) and (_coconut.isinstance(_coconut_match_temp_47, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #114 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, Right, 'Right', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_47, Right, 'Right', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                    if (_coconut_match_temp_48 is not None) and (_coconut_match_temp_49 is not None):  #114 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_48[0]  #114 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_49[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_2 = True  #114 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #114 (line in Coconut source)
                        _coconut_match_check_2 = None  #114 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_46, Right, 'Right', 1, ())  #114 (line in Coconut source)
            if _coconut_match_check_2:  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)
                y = _coconut_match_set_name_y  #114 (line in Coconut source)

                return _coconut_tail_call_of(Right)(meet(x, y))  #114 (line in Coconut source)

        if not _coconut_match_check_2:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 2:  #115 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1]  #115 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_50, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) and (_coconut.isinstance(_coconut_match_temp_51, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #115 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, Left, 'Left', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_51, Left, 'Left', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if (_coconut_match_temp_52 is not None) and (_coconut_match_temp_53 is not None):  #115 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_52[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_53[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_2 = True  #115 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #115 (line in Coconut source)
                        _coconut_match_check_2 = None  #115 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_50, Left, 'Left', 1, ())  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)
                y = _coconut_match_set_name_y  #115 (line in Coconut source)

                return _coconut_tail_call_of(Left)(meet(x, y))  #115 (line in Coconut source)

        if not _coconut_match_check_2:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #116 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #116 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_54, Either):  #116 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_54  #116 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_55  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_2 = True  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)
                y = _coconut_match_set_name_y  #116 (line in Coconut source)

                return x if (isinstance)(x, Left) else y  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #117 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #117 (line in Coconut source)
                if (_is_transparent)(_coconut_match_temp_56):  #117 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_56  #117 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_57  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_2 = True  #117 (line in Coconut source)
            if _coconut_match_check_2:  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)
                y = _coconut_match_set_name_y  #117 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(meet(x.unwrap(), y.unwrap()))  #117 (line in Coconut source)

        if not _coconut_match_check_2:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #118 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #118 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_58  #118 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_59  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)
                y = _coconut_match_set_name_y  #118 (line in Coconut source)
                if _has_operator(x, "__and__"):  #118 (line in Coconut source)

                    return x & y  #118 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut_match_check_2 = False  #118 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #119 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #119 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_60):  #119 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_60  #119 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_61  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                x = _coconut_match_set_name_x  #119 (line in Coconut source)
                y = _coconut_match_set_name_y  #119 (line in Coconut source)

                return lambda z: meet(x(z), y(z))  #119 (line in Coconut source)

        if not _coconut_match_check_2:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_2 = True  #120 (line in Coconut source)
            if _coconut_match_check_2:  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Lattice", x)  #120 (line in Coconut source)



        if not _coconut_match_check_2:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def meet', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #99 (line in Coconut source)




if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def _bottom_at(example: T.Any) -> T.Any:  #123 (line in Coconut source)
        """bottom in the lattice that example is in."""  #123 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_x_28 = example  #126 (line in Coconut source)
        if (defines)(_coconut_case_x_28, "__bottom__"):  #126 (line in Coconut source)
            return method(_coconut_case_x_28, "__bottom__")()  #126 (line in Coconut source)
        _coconut_case_x_29 = _coconut_sentinel  #127 (line in Coconut source)
        if _is_kind(_coconut_case_x_29, bool):  #127 (line in Coconut source)
            return False  #127 (line in Coconut source)
        _coconut_case_x_30 = _coconut_sentinel  #128 (line in Coconut source)
        if _is_kind(_coconut_case_x_30, _Set):  #128 (line in Coconut source)
            return frozenset()  #128 (line in Coconut source)
        _coconut_case_x_31 = _coconut_sentinel  #129 (line in Coconut source)
        if _is_kind(_coconut_case_x_31, _Mapping):  #129 (line in Coconut source)
            return _coconut_frozendict()  #129 (line in Coconut source)
        _coconut_case_item_18 = example  #130 (line in Coconut source)
        if _coconut.bool():  #130 (line in Coconut source)
            _coconut_case_x_32 = _coconut_sentinel  #130 (line in Coconut source)
            return tuple(map(_bottom_at, _coconut_case_x_32))  #130 (line in Coconut source)
        if _coconut.isinstance(example, Left):  #131 (line in Coconut source)
            _coconut_case_x_33 = _coconut_sentinel  #131 (line in Coconut source)
            return Left(_bottom_at(_coconut_case_x_33))  #131 (line in Coconut source)
        _coconut_case_x_34 = _coconut_sentinel  #132 (line in Coconut source)
        if _is_kind(_coconut_case_x_34, Either):  #132 (line in Coconut source)
            return Left(bottom)  #132 (line in Coconut source)
        _coconut_case_item_19 = example  #133 (line in Coconut source)
        if _coconut.bool():  #133 (line in Coconut source)
            _coconut_case_x_35 = _coconut_sentinel  #133 (line in Coconut source)
            return type(_coconut_case_x_35)(_bottom_at(_coconut_case_x_35.unwrap()))  #133 (line in Coconut source)
        _coconut_case_item_20 = example  #134 (line in Coconut source)
        if _coconut.bool():  #134 (line in Coconut source)
            _coconut_case_x_36 = _coconut_sentinel  #134 (line in Coconut source)
            return const(bottom)  #134 (line in Coconut source)
        _coconut_case_x_37 = _coconut_sentinel  #135 (line in Coconut source)
        return noInstance("BoundedJoinSemiLattice", _coconut_case_x_37)  #135 (line in Coconut source)


else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('1 example', {"example": 'T.Any', "return": 'T.Any'})  #123 (line in Coconut source)
    def _bottom_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """bottom in the lattice that example is in."""  #123 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #123 (line in Coconut source)
        if not _coconut_match_check_3:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_62  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_3 = True  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)
                if (defines)(x, "__bottom__"):  #126 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__bottom__"))()  #126 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_3 = False  #126 (line in Coconut source)

        if not _coconut_match_check_3:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #127 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_63  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_3 = True  #127 (line in Coconut source)
            if _coconut_match_check_3:  #127 (line in Coconut source)
                x = _coconut_match_set_name_x  #127 (line in Coconut source)
                if _is_kind(x, bool):  #127 (line in Coconut source)

                    return False  #127 (line in Coconut source)
                else:  #127 (line in Coconut source)
                    _coconut_match_check_3 = False  #127 (line in Coconut source)

        if not _coconut_match_check_3:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #128 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_64  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_3 = True  #128 (line in Coconut source)
            if _coconut_match_check_3:  #128 (line in Coconut source)
                x = _coconut_match_set_name_x  #128 (line in Coconut source)
                if _is_kind(x, _Set):  #128 (line in Coconut source)

                    return frozenset()  #128 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut_match_check_3 = False  #128 (line in Coconut source)

        if not _coconut_match_check_3:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #129 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_65  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_3 = True  #129 (line in Coconut source)
            if _coconut_match_check_3:  #129 (line in Coconut source)
                x = _coconut_match_set_name_x  #129 (line in Coconut source)
                if _is_kind(x, _Mapping):  #129 (line in Coconut source)

                    return _coconut_frozendict()  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut_match_check_3 = False  #129 (line in Coconut source)

        if not _coconut_match_check_3:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_66):  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_66  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_3 = True  #130 (line in Coconut source)
            if _coconut_match_check_3:  #130 (line in Coconut source)
                x = _coconut_match_set_name_x  #130 (line in Coconut source)

                return tuple(map(_bottom_at, x))  #130 (line in Coconut source)

        if not _coconut_match_check_3:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #131 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_67, Left, 'Left', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_68[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_3 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_68 is None:  #131 (line in Coconut source)
                        _coconut_match_check_3 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_67, Left, 'Left', 1, ())  #131 (line in Coconut source)
            if _coconut_match_check_3:  #131 (line in Coconut source)
                x = _coconut_match_set_name_x  #131 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_bottom_at(x))  #131 (line in Coconut source)

        if not _coconut_match_check_3:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #132 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_69  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_3 = True  #132 (line in Coconut source)
            if _coconut_match_check_3:  #132 (line in Coconut source)
                x = _coconut_match_set_name_x  #132 (line in Coconut source)
                if _is_kind(x, Either):  #132 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(bottom)  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_3 = False  #132 (line in Coconut source)

        if not _coconut_match_check_3:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #133 (line in Coconut source)
                if (_is_transparent)(_coconut_match_temp_70):  #133 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_70  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_3 = True  #133 (line in Coconut source)
            if _coconut_match_check_3:  #133 (line in Coconut source)
                x = _coconut_match_set_name_x  #133 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(_bottom_at(x.unwrap()))  #133 (line in Coconut source)

        if not _coconut_match_check_3:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #134 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_71):  #134 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_71  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_3 = True  #134 (line in Coconut source)
            if _coconut_match_check_3:  #134 (line in Coconut source)
                x = _coconut_match_set_name_x  #134 (line in Coconut source)

                return const(bottom)  #134 (line in Coconut source)

        if not _coconut_match_check_3:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #135 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_72  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_3 = True  #135 (line in Coconut source)
            if _coconut_match_check_3:  #135 (line in Coconut source)
                x = _coconut_match_set_name_x  #135 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("BoundedJoinSemiLattice", x)  #135 (line in Coconut source)



        if not _coconut_match_check_3:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bottom_at', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #123 (line in Coconut source)




if TYPE_CHECKING:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def _top_at(example: T.Any) -> T.Any:  #138 (line in Coconut source)
        """top in the lattice that example is in."""  #138 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        _coconut_case_x_38 = example  #141 (line in Coconut source)
        if (defines)(_coconut_case_x_38, "__top__"):  #141 (line in Coconut source)
            return method(_coconut_case_x_38, "__top__")()  #141 (line in Coconut source)
        _coconut_case_x_39 = _coconut_sentinel  #142 (line in Coconut source)
        if _is_kind(_coconut_case_x_39, bool):  #142 (line in Coconut source)
            return True  #142 (line in Coconut source)
        _coconut_case_item_21 = example  #143 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #143 (line in Coconut source)
        if _coconut.bool():  #143 (line in Coconut source)
            xs = _coconut_sentinel  #143 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_21, _coconut_case_instance_12)  #143 (line in Coconut source)
            if xs:  #143 (line in Coconut source)
                return _universe(next(iter(xs)))  #143 (line in Coconut source)
        _coconut_case_item_22 = example  #144 (line in Coconut source)
        if _coconut.bool():  #144 (line in Coconut source)
            _coconut_case_x_40 = _coconut_sentinel  #144 (line in Coconut source)
            return tuple(map(_top_at, _coconut_case_x_40))  #144 (line in Coconut source)
        if _coconut.isinstance(example, Right):  #145 (line in Coconut source)
            _coconut_case_x_41 = _coconut_sentinel  #145 (line in Coconut source)
            return Right(_top_at(_coconut_case_x_41))  #145 (line in Coconut source)
        _coconut_case_x_42 = _coconut_sentinel  #146 (line in Coconut source)
        if _is_kind(_coconut_case_x_42, Either):  #146 (line in Coconut source)
            return Right(top)  #146 (line in Coconut source)
        _coconut_case_item_23 = example  #147 (line in Coconut source)
        if _coconut.bool():  #147 (line in Coconut source)
            _coconut_case_x_43 = _coconut_sentinel  #147 (line in Coconut source)
            return type(_coconut_case_x_43)(_top_at(_coconut_case_x_43.unwrap()))  #147 (line in Coconut source)
        _coconut_case_item_24 = example  #148 (line in Coconut source)
        if _coconut.bool():  #148 (line in Coconut source)
            _coconut_case_x_44 = _coconut_sentinel  #148 (line in Coconut source)
            return const(top)  #148 (line in Coconut source)
        _coconut_case_x_45 = _coconut_sentinel  #149 (line in Coconut source)
        return noInstance("BoundedMeetSemiLattice", _coconut_case_x_45)  #149 (line in Coconut source)


#: bottom :: BoundedJoinSemiLattice a => a
#: -- less than everything
else:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    @_coconut_match_params('1 example', {"example": 'T.Any', "return": 'T.Any'})  #138 (line in Coconut source)
    def _top_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)
        """top in the lattice that example is in."""  #138 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #138 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #138 (line in Coconut source)
        if not _coconut_match_check_4:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #141 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_73  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_4 = True  #141 (line in Coconut source)
            if _coconut_match_check_4:  #141 (line in Coconut source)
                x = _coconut_match_set_name_x  #141 (line in Coconut source)
                if (defines)(x, "__top__"):  #141 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__top__"))()  #141 (line in Coconut source)
                else:  #141 (line in Coconut source)
                    _coconut_match_check_4 = False  #141 (line in Coconut source)

        if not _coconut_match_check_4:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #142 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_74  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_4 = True  #142 (line in Coconut source)
            if _coconut_match_check_4:  #142 (line in Coconut source)
                x = _coconut_match_set_name_x  #142 (line in Coconut source)
                if _is_kind(x, bool):  #142 (line in Coconut source)

                    return True  #142 (line in Coconut source)
                else:  #142 (line in Coconut source)
                    _coconut_match_check_4 = False  #142 (line in Coconut source)

        if not _coconut_match_check_4:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #143 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_75, _Set):  #143 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_75  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_4 = True  #143 (line in Coconut source)
            if _coconut_match_check_4:  #143 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #143 (line in Coconut source)
                if xs:  #143 (line in Coconut source)

                    return _coconut_tail_call_of(_universe)(next(iter(xs)))  #143 (line in Coconut source)
                else:  #143 (line in Coconut source)
                    _coconut_match_check_4 = False  #143 (line in Coconut source)

        if not _coconut_match_check_4:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #144 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_76):  #144 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_76  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_4 = True  #144 (line in Coconut source)
            if _coconut_match_check_4:  #144 (line in Coconut source)
                x = _coconut_match_set_name_x  #144 (line in Coconut source)

                return tuple(map(_top_at, x))  #144 (line in Coconut source)

        if not _coconut_match_check_4:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #145 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_77, Right, 'Right', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_78[0]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_4 = True  #145 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_78 is None:  #145 (line in Coconut source)
                        _coconut_match_check_4 = None  #145 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_77, Right, 'Right', 1, ())  #145 (line in Coconut source)
            if _coconut_match_check_4:  #145 (line in Coconut source)
                x = _coconut_match_set_name_x  #145 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_top_at(x))  #145 (line in Coconut source)

        if not _coconut_match_check_4:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #146 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_79  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_4 = True  #146 (line in Coconut source)
            if _coconut_match_check_4:  #146 (line in Coconut source)
                x = _coconut_match_set_name_x  #146 (line in Coconut source)
                if _is_kind(x, Either):  #146 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(top)  #146 (line in Coconut source)
                else:  #146 (line in Coconut source)
                    _coconut_match_check_4 = False  #146 (line in Coconut source)

        if not _coconut_match_check_4:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #147 (line in Coconut source)
                if (_is_transparent)(_coconut_match_temp_80):  #147 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_80  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_4 = True  #147 (line in Coconut source)
            if _coconut_match_check_4:  #147 (line in Coconut source)
                x = _coconut_match_set_name_x  #147 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(_top_at(x.unwrap()))  #147 (line in Coconut source)

        if not _coconut_match_check_4:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #148 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_81):  #148 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_4 = True  #148 (line in Coconut source)
            if _coconut_match_check_4:  #148 (line in Coconut source)
                x = _coconut_match_set_name_x  #148 (line in Coconut source)

                return const(top)  #148 (line in Coconut source)

        if not _coconut_match_check_4:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #149 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_82  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_4 = True  #149 (line in Coconut source)
            if _coconut_match_check_4:  #149 (line in Coconut source)
                x = _coconut_match_set_name_x  #149 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("BoundedMeetSemiLattice", x)  #149 (line in Coconut source)





        if not _coconut_match_check_4:  #138 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _top_at', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #138 (line in Coconut source)




bottom: T.Any = ByType("bottom", _bottom_at)  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)

#: top :: BoundedMeetSemiLattice a => a
#: -- greater than everything (for a set, what has all of the values that its
#: --  elements' type has, if there's something in it to know the type from)
top: T.Any = ByType("top", _top_at)  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)


def fromBool(x: bool) -> T.Any:  #162 (line in Coconut source)
    """
    fromBool :: BoundedLattice a => Bool -> a
    """  #165 (line in Coconut source)
    return top if x else bottom  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBool)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def joins(xs: T.Any) -> T.Any:  #169 (line in Coconut source)
    """
    joins :: (BoundedJoinSemiLattice a, Foldable f) => f a -> a
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(_reduce)(join, toList(xs), bottom)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joins)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def meets(xs: T.Any) -> T.Any:  #176 (line in Coconut source)
    """
    meets :: (BoundedMeetSemiLattice a, Foldable f) => f a -> a
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(_reduce)(meet, toList(xs), top)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meets)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def joins1(xs: T.Any) -> T.Any:  #183 (line in Coconut source)
    """
    joins1 :: (Lattice a, Foldable1 f) => f a -> a
    -- of at least one value
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(_reduce)(join, toList(xs))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joins1)  #183 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def meets1(xs: T.Any) -> T.Any:  #191 (line in Coconut source)
    """
    meets1 :: (Lattice a, Foldable1 f) => f a -> a
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(_reduce)(meet, toList(xs))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meets1)  #191 (line in Coconut source)


def joinLeq(x: T.Any, y: T.Any) -> bool:  #198 (line in Coconut source)
    """
    joinLeq :: (Eq a, Lattice a) => a -> a -> Bool
    -- the partial order that goes with join
    """  #202 (line in Coconut source)
    return join(x, y) == y  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinLeq)  #198 (line in Coconut source)


def meetLeq(x: T.Any, y: T.Any) -> bool:  #206 (line in Coconut source)
    """
    meetLeq :: (Eq a, Lattice a) => a -> a -> Bool
    -- the partial order that goes with meet
    """  #210 (line in Coconut source)
    return meet(x, y) == x  #211 (line in Coconut source)


# Monoids:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meetLeq)  #206 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #224 (line in Coconut source)
if TYPE_CHECKING:  #218 (line in Coconut source)
    class _coconut_data_fields_Join(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #218 (line in Coconut source)
        __match_args__ = ('getJoin',)  #218 (line in Coconut source)
        def __new__(cls, getJoin: '_coconut_typevar_A_0'):  #218 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def getJoin(self) -> '_coconut_typevar_A_0':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
else:  #218 (line in Coconut source)
    class _coconut_data_fields_Join(_coconut.NamedTuple("Join", [("getJoin", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #218 (line in Coconut source)
        __slots__ = ()  #218 (line in Coconut source)
@deriving(Read)  #217 (line in Coconut source)
class Join(_coconut_data_fields_Join[_coconut_typevar_A_0], Newtype, _coconut.typing.Generic[_coconut_typevar_A_0]):  #218 (line in Coconut source)
    """
    newtype Join a = Join {getJoin :: a}
    -- the Monoid of join
    """  #222 (line in Coconut source)

    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('getJoin',)  #218 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #218 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #218 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        getJoin: _coconut_typevar_A_0  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getJoin,) = _coconut.data_field_getters(1)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #218 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #218 (line in Coconut source)
        __iter_getitem__ = None  #218 (line in Coconut source)

    @_coconut_tco  #224 (line in Coconut source)
    def __mappend__(self, other: Join[_coconut_typevar_B_0]) -> Join[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #224 (line in Coconut source)
        return _coconut_tail_call_of(Join)(  #224 (line in Coconut source)
            join(self.getJoin, other.getJoin))  #225 (line in Coconut source)


    @staticmethod  #228 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    def __mempty__() -> Join[T.Any]:  #229 (line in Coconut source)
        return _coconut_tail_call_of(Join)(bottom)  #229 (line in Coconut source)


    @_coconut_tco  #231 (line in Coconut source)
    def __leq__(self, other: Join[T.Any]) -> bool:  #231 (line in Coconut source)
        return _coconut_tail_call_of(joinLeq)(self.getJoin, other.getJoin)  #231 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getJoin',))  #231 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #235 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #241 (line in Coconut source)
if TYPE_CHECKING:  #235 (line in Coconut source)
    class _coconut_data_fields_Meet(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #235 (line in Coconut source)
        __match_args__ = ('getMeet',)  #235 (line in Coconut source)
        def __new__(cls, getMeet: '_coconut_typevar_A_1'):  #235 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #235 (line in Coconut source)
        @_coconut.property  #235 (line in Coconut source)
        def getMeet(self) -> '_coconut_typevar_A_1':  #235 (line in Coconut source)
            raise _coconut.NotImplementedError()  #235 (line in Coconut source)
else:  #235 (line in Coconut source)
    class _coconut_data_fields_Meet(_coconut.NamedTuple("Meet", [("getMeet", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #235 (line in Coconut source)
        __slots__ = ()  #235 (line in Coconut source)
@deriving(Read)  #234 (line in Coconut source)
class Meet(_coconut_data_fields_Meet[_coconut_typevar_A_1], Newtype, _coconut.typing.Generic[_coconut_typevar_A_1]):  #235 (line in Coconut source)
    """
    newtype Meet a = Meet {getMeet :: a}
    -- the Monoid of meet
    """  #239 (line in Coconut source)

    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('getMeet',)  #235 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #235 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #235 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    def __eq__(self, other):  #235 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #235 (line in Coconut source)
    def __hash__(self):  #235 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        getMeet: _coconut_typevar_A_1  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMeet,) = _coconut.data_field_getters(1)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #235 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #235 (line in Coconut source)
        __iter_getitem__ = None  #235 (line in Coconut source)

    @_coconut_tco  #241 (line in Coconut source)
    def __mappend__(self, other: Meet[_coconut_typevar_B_1]) -> Meet[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_1]]:  #241 (line in Coconut source)
        return _coconut_tail_call_of(Meet)(  #241 (line in Coconut source)
            meet(self.getMeet, other.getMeet))  #242 (line in Coconut source)


    @staticmethod  #245 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    def __mempty__() -> Meet[T.Any]:  #246 (line in Coconut source)
        return _coconut_tail_call_of(Meet)(top)  #246 (line in Coconut source)


    @_coconut_tco  #248 (line in Coconut source)
    def __leq__(self, other: Meet[T.Any]) -> bool:  #248 (line in Coconut source)
        return _coconut_tail_call_of(meetLeq)(self.getMeet, other.getMeet)  #248 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMeet',))  #248 (line in Coconut source)

getJoin = ((lambda _coconut_obj: _coconut_obj.getJoin) if TYPE_CHECKING else _coconut.operator.attrgetter("getJoin"))  #251 (line in Coconut source)
getMeet = ((lambda _coconut_obj: _coconut_obj.getMeet) if TYPE_CHECKING else _coconut.operator.attrgetter("getMeet"))  #252 (line in Coconut source)


# Fixed points:


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def lfpFrom(start: _coconut_typevar_A_2, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #258 (line in Coconut source)
    """
    lfpFrom :: (Eq a, BoundedJoinSemiLattice a) => a -> (a -> a) -> a
    -- applies a function until it adds nothing to what there is
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(unsafeLfpFrom)(start, lambda x: join(func(x), x))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lfpFrom)  #258 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def lfp(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #266 (line in Coconut source)
    """
    lfp :: (Eq a, BoundedJoinSemiLattice a) => (a -> a) -> a
    -- from the bottom of a type (or of the type of a value)
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(lfpFrom)((asTypeOf)(bottom, like), func)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lfp)  #266 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def unsafeLfp(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #274 (line in Coconut source)
    """
    unsafeLfp :: (Eq a, BoundedJoinSemiLattice a) => (a -> a) -> a
    -- lfp, for a function that only makes values greater
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(unsafeLfpFrom)((asTypeOf)(bottom, like), func)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeLfp)  #274 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def gfpFrom(start: _coconut_typevar_A_3, func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #282 (line in Coconut source)
    """gfpFrom :: (Eq a, BoundedMeetSemiLattice a) => a -> (a -> a) -> a"""  #283 (line in Coconut source)
    return _coconut_tail_call_of(unsafeGfpFrom)(start, lambda x: meet(func(x), x))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfpFrom)  #282 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def gfp(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #287 (line in Coconut source)
    """gfp :: (Eq a, BoundedMeetSemiLattice a) => (a -> a) -> a"""  #288 (line in Coconut source)
    return _coconut_tail_call_of(gfpFrom)((asTypeOf)(top, like), func)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfp)  #287 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def unsafeGfp(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #292 (line in Coconut source)
    """unsafeGfp :: (Eq a, BoundedMeetSemiLattice a) => (a -> a) -> a"""  #293 (line in Coconut source)
    return _coconut_tail_call_of(unsafeGfpFrom)((asTypeOf)(top, like), func)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeGfp)  #292 (line in Coconut source)


__all__ = [  #297 (line in Coconut source)
    "bottom",  #298 (line in Coconut source)
    "join",  #299 (line in Coconut source)
    "meet",  #300 (line in Coconut source)
    "top",  #301 (line in Coconut source)
    "fromBool",  #302 (line in Coconut source)
    "joins",  #303 (line in Coconut source)
    "meets",  #304 (line in Coconut source)
    "joins1",  #305 (line in Coconut source)
    "meets1",  #306 (line in Coconut source)
    "joinLeq",  #307 (line in Coconut source)
    "meetLeq",  #308 (line in Coconut source)
    "Join",  #309 (line in Coconut source)
    "Meet",  #310 (line in Coconut source)
    "getJoin",  #311 (line in Coconut source)
    "getMeet",  #312 (line in Coconut source)
    "lfpFrom",  #313 (line in Coconut source)
    "lfp",  #314 (line in Coconut source)
    "unsafeLfp",  #315 (line in Coconut source)
    "gfpFrom",  #316 (line in Coconut source)
    "gfp",  #317 (line in Coconut source)
    "unsafeGfp"]  #318 (line in Coconut source)
