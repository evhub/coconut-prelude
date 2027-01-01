#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1631e539

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Data/Generic/HKD.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Generic.HKD (the higgledy package): a record's type with each field in a
functor, made from the type as it is, for records that are only partly there,
have several errors, or are read from several places.

    data User(name: str, age: int)

    Partial = HKD(User)[Maybe]
    draft = Partial(name=Just("Tom"), age=nothing)

    draft.name                            # Just("Tom")
    labelsWhere(isNothing, draft)         # ["age"]
    construct(draft._replace(age=Just(26)))    # Just(User("Tom", 26))
    decode(Partial, b'{"age": 26}')       # a form that isn't complete yet

What HKD gives is a type like any that Data.Functor.Barbie is for, as if it
was written data User[F](name: Wear[F, str], age: Wear[F, int]), so all of
its functions work too, and so do Aeson, QuickCheck, and the rest that go by
types. Its constructor is Haskell's build, and with the fields' names,
its record.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import collections as _collections  #23 (line in Coconut source)
import types as _types  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.base.classes import mappend  #27 (line in Coconut source)
from prelude.base.classes import mempty  #27 (line in Coconut source)
from prelude.base.classes import pure  #27 (line in Coconut source)
from prelude.base.foldable import sequenceA  #28 (line in Coconut source)
from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #30 (line in Coconut source)
from prelude.Data.Functor.Barbie import Wear  #31 (line in Coconut source)
from prelude.Data.Functor.Barbie import bfoldMap  #31 (line in Coconut source)
from prelude.Data.Functor.Barbie import bmap  #31 (line in Coconut source)
from prelude.Data.Functor.Barbie import bmempty  #31 (line in Coconut source)
from prelude.Data.Functor.Barbie import bprod  #31 (line in Coconut source)
from prelude.Data.Functor.Barbie import bpure  #31 (line in Coconut source)
from prelude.Data.Functor.Barbie import btraverse  #31 (line in Coconut source)
from prelude.Data.Functor.Barbie import bzipWith  #31 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #41 (line in Coconut source)
from prelude.Data.Generics.Product.Positions import position  #42 (line in Coconut source)
from prelude.util import field_types  #43 (line in Coconut source)
from prelude.util import type_parts  #43 (line in Coconut source)
from prelude.util import unalias  #43 (line in Coconut source)

F = T.TypeVar("F")  #45 (line in Coconut source)
_F: T.Any = F  # (for types that are made as the program runs)  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # (for types that are made as the program runs)  #46 (line in Coconut source)


class _Worn(tuple):  #49 (line in Coconut source)
    """What every type that HKD makes has."""  #50 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #53 (line in Coconut source)
        # (HKD(Box) and HKD(type Box[int]) aren't the same type, but their values are)
        return ((_coconut.isinstance)(  #55 (line in Coconut source)
            other, _Worn)  #56 (line in Coconut source)
            and _structure_of(self) is _structure_of(other)  #57 (line in Coconut source)
            and tuple(self) == tuple(other))  #58 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #61 (line in Coconut source)
        return not self == other  #61 (line in Coconut source)


    def __hash__(self) -> int:  #63 (line in Coconut source)
        return hash((_structure_of(self), tuple(self)))  #63 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> T.Any:  #65 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(*map(mappend, self, other))  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __mempty__(self) -> T.Any:  #68 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(*(mempty for _ in self))  #68 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #68 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #68 (line in Coconut source)

def _structure_of(x: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #71 (line in Coconut source)
    return type(x).__structure__  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_structure_of)  #71 (line in Coconut source)


def _tuple(*xs: T.Any) -> T.Tuple[T.Any, ...]:  #74 (line in Coconut source)
    return xs  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple)  #74 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def HKD(structure: T.Any) -> T.Any:  #77 (line in Coconut source)
    """
    newtype HKD structure f = HKD { runHKD :: HKD_ f structure Void }
    -- the type of a record (or a tuple) with its fields in a functor, which
    --  it takes as its parameter: HKD(User)[Maybe]. Its values are combined,
    --  and mempty, field by field. The defaults of fields aren't kept,
    --  as they aren't in any functor.
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(_worn)(unalias(structure))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(HKD)  #77 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    def _parts(con: T.Any, args: T.Tuple[T.Any, ...]) -> (_coconut.typing.Tuple[_coconut.typing.Callable[..., T.Any], str, T.Dict[str, T.Any]]):  #88 (line in Coconut source)
        """A type's constructor, its name, and its fields with their types."""  #88 (line in Coconut source)

        _coconut_case_item_0 = con  #94 (line in Coconut source)
        if _coconut.bool():  #94 (line in Coconut source)
            if ... not in args:  #94 (line in Coconut source)
                return (_tuple,  #95 (line in Coconut source)
                    "Tuple",  #96 (line in Coconut source)
                    {f"item{i}": tp for i, tp in enumerate(args, 1)})  #97 (line in Coconut source)
        _coconut_case_item_1 = con  #99 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #99 (line in Coconut source)
        if _coconut.bool():  #99 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #99 (line in Coconut source)
            _coconut_case_con_0 = _coconut_case_item_1  #99 (line in Coconut source)
            if (hasattr)(_coconut_case_con_0, "_fields"):  #99 (line in Coconut source)
                return (_coconut_case_con_0, _coconut_case_con_0.__name__, field_types(_coconut_case_con_0, args))  #100 (line in Coconut source)
        _coconut_case_con_1 = _coconut_sentinel  #101 (line in Coconut source)
        raise TypeError(f"HKD takes a type with one constructor, which {_coconut_case_con_1} isn't")  #102 (line in Coconut source)


else:  #88 (line in Coconut source)
    @_coconut_match_params('0 con, args', {"con": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": '(_coconut.typing.Tuple[_coconut.typing.Callable[..., T.Any], str, T.Dict[str, T.Any]])'})  #88 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        """A type's constructor, its name, and its fields with their types."""  #88 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #88 (line in Coconut source)
        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #94 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #94 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_0  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                args = _coconut_match_set_name_args  #94 (line in Coconut source)
                if ... not in args:  #94 (line in Coconut source)

                    return (_tuple,  #95 (line in Coconut source)
                        "Tuple",  #96 (line in Coconut source)
                        {f"item{i}": tp for i, tp in enumerate(args, 1)})  #97 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    _coconut_match_check_0 = False  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #99 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #99 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, type):  #99 (line in Coconut source)
                    _coconut_match_set_name_con = _coconut_match_temp_1  #99 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_2  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                con = _coconut_match_set_name_con  #99 (line in Coconut source)
                args = _coconut_match_set_name_args  #99 (line in Coconut source)
                if (hasattr)(con, "_fields"):  #99 (line in Coconut source)

                    return (con, con.__name__, field_types(con, args))  #100 (line in Coconut source)
                else:  #99 (line in Coconut source)
                    _coconut_match_check_0 = False  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("con" not in _coconut_match_kwargs):  #101 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_args[0]  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                con = _coconut_match_set_name_con  #101 (line in Coconut source)

                raise TypeError(f"HKD takes a type with one constructor, which {con} isn't")  #102 (line in Coconut source)



        if _coconut_match_check_0 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




@memoize(None)  #105 (line in Coconut source)
@_coconut_tco  #106 (line in Coconut source)
@_coconut_lazy_annotated  #106 (line in Coconut source)
def _worn(structure: T.Any) -> T.Any:  #106 (line in Coconut source)
    con, name, fields = _parts(*type_parts(structure))  #107 (line in Coconut source)
    return _coconut_tail_call_of(_types.new_class)(  #108 (line in Coconut source)
        name, (  #109 (line in Coconut source)
            _Worn,  #111 (line in Coconut source)
            _collections.namedtuple(name, list(fields)),  #112 (line in Coconut source)
            T.cast(T.Any, T.Generic)[_F]),  #113 (line in Coconut source)
        exec_body=  #115 (line in Coconut source)
            _coconut.operator.methodcaller("update", __slots__=(),  #116 (line in Coconut source)
            __doc__=f"{name}, with each field in a functor",  #117 (line in Coconut source)
            __module__=getattr(con, "__module__", __name__),  #118 (line in Coconut source)
            __annotations__={key: Wear[_F, tp] for key, tp in fields.items()},  #119 (line in Coconut source)
            __record_syntax__=getattr(con, "__record_syntax__", False),  #120 (line in Coconut source)
            __structure__=con))  #121 (line in Coconut source)



@_coconut_tco  #126 (line in Coconut source)
def construct(x: T.Any) -> T.Any:  #126 (line in Coconut source)
    """
    construct :: HKD structure f -> f structure
    -- the record itself, if the functor lets it: Just, if every field is one
    """  #130 (line in Coconut source)
    _coconut_where_con_0 = _structure_of(x)  #134 (line in Coconut source)


    if len(x):  #132 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda xs: _coconut_where_con_0(*xs), sequenceA(list(x)))  #132 (line in Coconut source)
    return _coconut_tail_call_of(pure)(_coconut_where_con_0())  #132 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(construct)  #126 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def deconstruct(func: T.Any, x: T.Any) -> T.Any:  #137 (line in Coconut source)
    """
    deconstruct :: structure -> HKD structure f
    -- a record with each field in the functor that's given, by its pure, or
    --  as a function does: deconstruct(Last, user)
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(HKD(tuple[(*(T.Any for _ in x),)] if type(x) is tuple else type(x)))(  #143 (line in Coconut source)
        *map(_pure_of(unalias(func)), x))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deconstruct)  #137 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def _pure_of(func: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #148 (line in Coconut source)
        """A type's pure, or just what's given, if it's a function."""  #148 (line in Coconut source)

        _coconut_case_item_2 = func  #151 (line in Coconut source)
        if _coconut.bool():  #151 (line in Coconut source)
            return lambda x: [x,]  #151 (line in Coconut source)
        _coconut_case_func_0 = func  #152 (line in Coconut source)
        if (defines)(_coconut_case_func_0, "__pure__"):  #152 (line in Coconut source)
            return method(_coconut_case_func_0, "__pure__")  #152 (line in Coconut source)
        _coconut_case_func_1 = _coconut_sentinel  #153 (line in Coconut source)
        return _coconut_case_func_1  #153 (line in Coconut source)


else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('0 func', {"func": 'T.Any', "return": '_coconut.typing.Callable[[T.Any], T.Any]'})  #148 (line in Coconut source)
    def _pure_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """A type's pure, or just what's given, if it's a function."""  #148 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
        if not _coconut_match_check_1:  #151 (line in Coconut source)
            if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                if _coconut_match_args[0] == list:  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_1 = True  #151 (line in Coconut source)
            if _coconut_match_check_1:  #151 (line in Coconut source)

                return lambda x: [x,]  #151 (line in Coconut source)

        if not _coconut_match_check_1:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #152 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_match_check_1:  #152 (line in Coconut source)
                func = _coconut_match_set_name_func  #152 (line in Coconut source)
                if (defines)(func, "__pure__"):  #152 (line in Coconut source)

                    return _coconut_tail_call_of(method)(func, "__pure__")  #152 (line in Coconut source)
                else:  #152 (line in Coconut source)
                    _coconut_match_check_1 = False  #152 (line in Coconut source)

        if not _coconut_match_check_1:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #153 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_4  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_1 = True  #153 (line in Coconut source)
            if _coconut_match_check_1:  #153 (line in Coconut source)
                func = _coconut_match_set_name_func  #153 (line in Coconut source)

                return func  #153 (line in Coconut source)



        if _coconut_match_check_1 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pure_of', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




@_coconut_tco  #156 (line in Coconut source)
def label(structure: T.Any) -> T.Any:  #156 (line in Coconut source)
    """
    label :: Label structure => HKD structure (Const String)
    -- the name of each field: User(Const("name"), Const("age"))
    """  #160 (line in Coconut source)
    _coconut_where_tp_0 = HKD(structure)  #162 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_tp_0)(*map(Const, _coconut_where_tp_0._fields))  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #156 (line in Coconut source)


def labelsWhere(pred: _coconut.typing.Callable[[T.Any], bool], x: T.Any) -> T.List[str]:  #165 (line in Coconut source)
    """
    labelsWhere :: (forall a. f a -> Bool) -> HKD structure f -> [String]
    -- the names of the fields whose values satisfy the predicate
    """  #169 (line in Coconut source)
    return [name for name, value in zip(type(x)._fields, x) if pred(value)]  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelsWhere)  #165 (line in Coconut source)


__all__ = [  #173 (line in Coconut source)
    "HKD",  #174 (line in Coconut source)
    "construct",  #175 (line in Coconut source)
    "deconstruct",  #176 (line in Coconut source)
    "label",  #177 (line in Coconut source)
    "labelsWhere",  #178 (line in Coconut source)
    "field",  #179 (line in Coconut source)
    "position",  #180 (line in Coconut source)
    "bmap",  #181 (line in Coconut source)
    "btraverse",  #182 (line in Coconut source)
    "bfoldMap",  #183 (line in Coconut source)
    "bpure",  #184 (line in Coconut source)
    "bprod",  #185 (line in Coconut source)
    "bzipWith",  #186 (line in Coconut source)
    "bmempty"]  #187 (line in Coconut source)
