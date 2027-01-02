#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x415ebf52

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_higgledy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Data.Generic.HKD: a record's type with each field in a functor."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude.base.classes import alt  #5 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #6 (line in Coconut source)
from prelude.base.show import show  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Nothing  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.Control.Lens import set  #9 (line in Coconut source)
from prelude.Control.Lens import view  #9 (line in Coconut source)
from prelude.Data.Aeson import decode  #10 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #10 (line in Coconut source)
from prelude.Data.Aeson import encode  #10 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #11 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #12 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Generic.HKD")  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Data.Generic.HKD import *  # NOQA (all of it is tested)  #13 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Data.Maybe import isNothing  #14 (line in Coconut source)
from prelude.Data.Monoid import Last  #15 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #16 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #16 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #16 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #16 (line in Coconut source)
from prelude.base.io import unIO  #17 (line in Coconut source)
from prelude.tests.helpers import raised  #18 (line in Coconut source)
from prelude.Data.Either.Validation import Failure  #19 (line in Coconut source)
from prelude.Data.Either.Validation import Success  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)


class User(_coconut.NamedTuple("User", [("name", 'str'), ("age", 'int'), ("likesDogs", 'bool')])):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('name', 'age', 'likesDogs')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        name: str  #23 (line in Coconut source)
        age: int  #23 (line in Coconut source)
        likesDogs: bool  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age, likesDogs,) = _coconut.data_field_getters(3)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    __record_syntax__ = True  #24 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age', 'likesDogs'))  #24 (line in Coconut source)

class Triple(_coconut.NamedTuple("Triple", [("x", 'int'), ("y", '(_coconut.typing.Tuple[()])'), ("z", 'str')])):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('x', 'y', 'z')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        x: int  #27 (line in Coconut source)
        y: (_coconut.typing.Tuple[()])  #27 (line in Coconut source)
        z: str  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y, z,) = _coconut.data_field_getters(3)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y', 'z'))  #27 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut.typing.Sequence[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __match_args__ = ('value', 'others')  #30 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0', others: '_coconut.typing.Sequence[_coconut_typevar_A_0]'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def others(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.NamedTuple("Box", [("value", '_coconut_typevar_A_0'), ("others", '_coconut.typing.Sequence[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Box(_coconut_data_fields_Box[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('value', 'others')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        value: _coconut_typevar_A_0  #30 (line in Coconut source)
        others: _coconut.typing.Sequence[_coconut_typevar_A_0]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, others,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'others'))  #30 (line in Coconut source)


_user = User("Tom", 26, True)  #33 (line in Coconut source)
_triple = Triple(123, (), "ABC")  #34 (line in Coconut source)
_Partial: T.Any = HKD(User)[Last]  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)


def test_mempty():  #38 (line in Coconut source)
    empty = bmempty(_Partial)  #39 (line in Coconut source)
    assert show((_coconut_op_U3c_U3e)(empty, empty)) == (  #40 (line in Coconut source)
        "User {name = Last {getLast = Nothing}, age = Last {getLast = Nothing}, likesDogs = Last {getLast = Nothing}}")  #41 (line in Coconut source)
    assert construct((_coconut_op_U3c_U3e)(deconstruct(Last, _user), deconstruct(Last, _user._replace(age=3)))) == (  #43 (line in Coconut source)
        Last(Just(_user._replace(age=3))))  #44 (line in Coconut source)



def test_construct():  #48 (line in Coconut source)
    eg4 = deconstruct(Last, _triple)  #49 (line in Coconut source)
    assert show(eg4) == (  #50 (line in Coconut source)
        "Triple (Last {getLast = Just 123}) (Last {getLast = Just ()}) (Last {getLast = Just \"ABC\"})")  #51 (line in Coconut source)
    assert construct(eg4) == Last(Just(_triple))  #53 (line in Coconut source)
    assert construct(deconstruct(Just, _user)._replace(age=nothing)) == nothing  #54 (line in Coconut source)
    assert construct(deconstruct(list, _user)._replace(age=[1, 2])) == [  #55 (line in Coconut source)
        User("Tom", 1, True), User("Tom", 2, True)]  #56 (line in Coconut source)
    assert construct(deconstruct(Identity, _user)) == Identity(_user)  #58 (line in Coconut source)
    assert deconstruct(Just, _user) != deconstruct(Just, Triple(1, (), ""))  #59 (line in Coconut source)



def test_tuples():  #62 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, bool])  #63 (line in Coconut source)
    pair = HKD(_coconut.Annotated['(_coconut.tuple[int, bool])', _coconut_type_expr_0])  #63 (line in Coconut source)
    assert pair([1,], [True,]) == deconstruct(list, (1, True))  #64 (line in Coconut source)
    assert construct(pair(Just(1), Just(True))) == Just((1, True))  #65 (line in Coconut source)
    assert view(position(2), pair([1,], [False,])) == [False,]  #66 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: HKD(int))), TypeError)  #67 (line in Coconut source)



def test_labels():  #70 (line in Coconut source)
    assert label(User) == HKD(User)(Const("name"), Const("age"), Const("likesDogs"))  #71 (line in Coconut source)
    draft = HKD(User)(name=Just("Tom"), age=nothing, likesDogs=nothing)  #72 (line in Coconut source)
    assert labelsWhere(isNothing, draft) == ["age", "likesDogs"]  #73 (line in Coconut source)
    assert draft.name == Just("Tom") == view(field("name"), draft)  #74 (line in Coconut source)
    assert set(field("age"), Just(3), draft).age == Just(3)  #75 (line in Coconut source)



def test_errors():  #78 (line in Coconut source)
    """Every field that's wrong, at once."""  #79 (line in Coconut source)
    checked = HKD(User)(  #80 (line in Coconut source)
        name=Failure(["no name",]), age=Failure(["too young",]), likesDogs=Success(True))  #81 (line in Coconut source)
    assert construct(checked) == Failure(["no name", "too young"])  #83 (line in Coconut source)



def test_other_classes():  #86 (line in Coconut source)
    partial = HKD(User)[Maybe]  #87 (line in Coconut source)
    assert decode(partial, b'{"age": 26}') == Just(  #88 (line in Coconut source)
        HKD(User)(nothing, Just(26), nothing))  #89 (line in Coconut source)
    assert (isinstance)(eitherDecode(partial, b'{"age": "x"}'), Left)  #91 (line in Coconut source)
    assert eitherDecode(partial, encode(deconstruct(Just, _user))) == Right(  #92 (line in Coconut source)
        deconstruct(Just, _user))  #93 (line in Coconut source)
    assert isSuccess(unIO(quickCheckResult(forAll(  #95 (line in Coconut source)
        arbitrary(partial), lambda x: all(((isinstance)(y, (Just, Nothing)) for y in x))))))  #96 (line in Coconut source)
    assert bmap(_coconut_complex_partial(alt, {1: Just(1)}, 2, ()), bpure(HKD(Box)[Maybe], nothing)) == HKD(Box)(  #98 (line in Coconut source)
        Just(1), Just(1))  #99 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and Box[int]  #101 (line in Coconut source)
    box = HKD(_coconut.Annotated['Box[int]', _coconut_type_expr_1])  #101 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and Box[int]  #102 (line in Coconut source)
    assert box is HKD(_coconut.Annotated['Box[int]', _coconut_type_expr_2]) and box(1, 2) == HKD(Box)(1, 2)  #102 (line in Coconut source)
    assert decode(box[Maybe], b'{"value": 1, "others": [2]}') == Just(  #103 (line in Coconut source)
        box(Just(1), Just([2,])))  #104 (line in Coconut source)
    assert decode(box[Maybe], b'{"value": "a"}') == nothing  #106 (line in Coconut source)
    assert (  #107 (line in Coconut source)
        construct(bzipWith(alt, box(nothing, Just([2,])), box(Just(1), nothing)))  #108 (line in Coconut source)
        == Just(Box(1, [2,])))  #109 (line in Coconut source)
    assert {box(1, 2): 3}[box(1, 2)] == 3  #111 (line in Coconut source)
