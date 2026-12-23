#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5b0f14e9

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Test/SmallCheck/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.SmallCheck.Internal: SmallCheck's properties, what they find, and how to
run them. Test.SmallCheck, and its Drivers, export the parts to use.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import asIO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Monad.Logic import ifte  #12 (line in Coconut source)
from prelude.Control.Monad.Logic import lnot  #12 (line in Coconut source)
from prelude.Control.Monad.Logic import msplit  #12 (line in Coconut source)
from prelude.Control.Monad.Logic import observeManyT  #12 (line in Coconut source)
from prelude.Control.Monad.Logic import once  #12 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #13 (line in Coconut source)
from prelude.Test.QuickCheck import _param_types  #14 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Depth  #15 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Series  #15 (line in Coconut source)
from prelude.Test.SmallCheck.Series import asSeries  #15 (line in Coconut source)
from prelude.Test.SmallCheck.Series import localDepth  #15 (line in Coconut source)
from prelude.Test.SmallCheck.Series import pure_  #15 (line in Coconut source)
from prelude.Test.SmallCheck.Series import runSeries  #15 (line in Coconut source)
from prelude.Test.SmallCheck.Series import series  #15 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #16 (line in Coconut source)
from prelude.Text.PrettyPrint import hsep  #16 (line in Coconut source)
from prelude.Text.PrettyPrint import nest  #16 (line in Coconut source)
from prelude.Text.PrettyPrint import render  #16 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #16 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U24_U2b_U24  #16 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U3c_U2b_U3e  #16 (line in Coconut source)
from prelude.Text.PrettyPrint import empty as _blank  #16 (line in Coconut source)


#: type Argument = String
if TYPE_CHECKING:  #20 (line in Coconut source)
    Argument = _coconut.TypeAliasType("Argument", 'str')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    Argument = _coconut_type_alias('Argument', 'str', _coconut.globals())  #20 (line in Coconut source)

#: type Reason = String
if TYPE_CHECKING:  #22 (line in Coconut source)
    Reason = _coconut.TypeAliasType("Reason", 'str')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Reason = _coconut_type_alias('Reason', 'str', _coconut.globals())  #22 (line in Coconut source)



class _coconut_union_TestQuality(_coconut.union_base):  #25 (line in Coconut source)
    """
    data TestQuality = GoodTest | BadTest
    -- whether a test met the condition of its (==>)
    """  #29 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GoodTest], _coconut.typing.Type[BadTest]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TestQuality]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('GoodTest', 'BadTest')  #25 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TestQuality'))(_coconut_union_TestQuality)  #25 (line in Coconut source)
class GoodTest(_coconut_union_TestQuality, _coconut.collections.namedtuple("GoodTest", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class BadTest(_coconut_union_TestQuality, _coconut.collections.namedtuple("BadTest", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)



if TYPE_CHECKING:  #25 (line in Coconut source)
    TestQuality = GoodTest | BadTest  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_TestQuality.__union_variants__ = (GoodTest, BadTest)  #25 (line in Coconut source)
    _coconut_union_TestQuality.__union__ = _coconut_union_TestQuality  #25 (line in Coconut source)
    TestQuality = _coconut_union_TestQuality  #25 (line in Coconut source)

class _coconut_union_PropertySuccess(_coconut.union_base):  #34 (line in Coconut source)
    """
    data PropertySuccess
      = Exist [Argument] PropertySuccess
      | ExistUnique [Argument] PropertySuccess
      | PropertyTrue (Maybe Reason)
      | Vacuously PropertyFailure
    """  #41 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Exist], _coconut.typing.Type[ExistUnique], _coconut.typing.Type[PropertyTrue], _coconut.typing.Type[Vacuously]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PropertySuccess]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('Exist', 'ExistUnique', 'PropertyTrue', 'Vacuously')  #34 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PropertySuccess'))(_coconut_union_PropertySuccess)  #34 (line in Coconut source)
class Exist(_coconut_union_PropertySuccess, _coconut.typing.NamedTuple("Exist", [("arguments", 'T.List[Argument]'), ("because", 'PropertySuccess')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('arguments', 'because')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        arguments: T.List[Argument]  #42 (line in Coconut source)
        because: PropertySuccess  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arguments, because,) = _coconut.data_field_getters(2)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arguments', 'because'))  #42 (line in Coconut source)
class ExistUnique(_coconut_union_PropertySuccess, _coconut.typing.NamedTuple("ExistUnique", [("arguments", 'T.List[Argument]'), ("because", 'PropertySuccess')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('arguments', 'because')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        arguments: T.List[Argument]  #43 (line in Coconut source)
        because: PropertySuccess  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arguments, because,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arguments', 'because'))  #43 (line in Coconut source)
class PropertyTrue(_coconut_union_PropertySuccess, _coconut.typing.NamedTuple("PropertyTrue", [("reason", 'Maybe[Reason]')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('reason',)  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        reason: Maybe[Reason]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #44 (line in Coconut source)
class Vacuously(_coconut_union_PropertySuccess, _coconut.typing.NamedTuple("Vacuously", [("failure", 'PropertyFailure')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('failure',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        failure: PropertyFailure  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failure,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failure',))  #45 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    PropertySuccess = Exist | ExistUnique | PropertyTrue | Vacuously  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_PropertySuccess.__union_variants__ = (Exist, ExistUnique, PropertyTrue, Vacuously)  #34 (line in Coconut source)
    _coconut_union_PropertySuccess.__union__ = _coconut_union_PropertySuccess  #34 (line in Coconut source)
    PropertySuccess = _coconut_union_PropertySuccess  #34 (line in Coconut source)

class _coconut_union_PropertyFailure(_coconut.union_base):  #48 (line in Coconut source)
    """
    data PropertyFailure
      = NotExist
      | AtLeastTwo [Argument] PropertySuccess [Argument] PropertySuccess
      | CounterExample [Argument] PropertyFailure
      | PropertyFalse (Maybe Reason)
    """  #55 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NotExist], _coconut.typing.Type[AtLeastTwo], _coconut.typing.Type[CounterExample], _coconut.typing.Type[PropertyFalse]], ...]]'  #48 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PropertyFailure]]'  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        _coconut_union_variants = ('NotExist', 'AtLeastTwo', 'CounterExample', 'PropertyFalse')  #48 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PropertyFailure'))(_coconut_union_PropertyFailure)  #48 (line in Coconut source)
class NotExist(_coconut_union_PropertyFailure, _coconut.collections.namedtuple("NotExist", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class AtLeastTwo(_coconut_union_PropertyFailure, _coconut.typing.NamedTuple("AtLeastTwo", [("first", 'T.List[Argument]'), ("because1", 'PropertySuccess'), ("second", 'T.List[Argument]'), ("because2", 'PropertySuccess')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('first', 'because1', 'second', 'because2')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        first: T.List[Argument]  #57 (line in Coconut source)
        because1: PropertySuccess  #57 (line in Coconut source)
        second: T.List[Argument]  #57 (line in Coconut source)
        because2: PropertySuccess  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, because1, second, because2,) = _coconut.data_field_getters(4)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'because1', 'second', 'because2'))  #57 (line in Coconut source)
class CounterExample(_coconut_union_PropertyFailure, _coconut.typing.NamedTuple("CounterExample", [("arguments", 'T.List[Argument]'), ("because", 'PropertyFailure')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('arguments', 'because')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        arguments: T.List[Argument]  #60 (line in Coconut source)
        because: PropertyFailure  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arguments, because,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arguments', 'because'))  #60 (line in Coconut source)
class PropertyFalse(_coconut_union_PropertyFailure, _coconut.typing.NamedTuple("PropertyFalse", [("reason", 'Maybe[Reason]')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('reason',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        reason: Maybe[Reason]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #61 (line in Coconut source)


# Showing them:




if TYPE_CHECKING:  #48 (line in Coconut source)
    PropertyFailure = NotExist | AtLeastTwo | CounterExample | PropertyFalse  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _coconut_union_PropertyFailure.__union_variants__ = (NotExist, AtLeastTwo, CounterExample, PropertyFalse)  #48 (line in Coconut source)
    _coconut_union_PropertyFailure.__union__ = _coconut_union_PropertyFailure  #48 (line in Coconut source)
    PropertyFailure = _coconut_union_PropertyFailure  #48 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def _coconut_op_U3c_U2f_U3e(above: Doc, below: Doc) -> Doc:  #70 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U24_U2b_U24))(above, nest(2, below))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2f_U3e)  #70 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _plural(xs: _coconut.typing.Sequence[T.Any], one: str, more: str) -> Doc:  #74 (line in Coconut source)
    return _coconut_tail_call_of(text)(more if len(xs) > 1 else one)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #74 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _arguments(args: T.List[Argument]) -> Doc:  #78 (line in Coconut source)
    return _coconut_tail_call_of(hsep)([text(arg) for arg in args])  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arguments)  #78 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _exists(args: T.List[Argument], unique: str, because: T.Any) -> Doc:  #82 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2f_U3e))((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(text("there"), _plural(args, "exists", "exist")), (text(unique) if unique else _blank)), (  #83 (line in Coconut source)
        _arguments(args))),  #84 (line in Coconut source)
        text("such that")), _pretty(because))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exists)  #82 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def _example(args: T.List[Argument], because: PropertySuccess) -> Doc:  #88 (line in Coconut source)
    return _coconut_tail_call_of(nest)(2, (_coconut_op_U3c_U2f_U3e)((_coconut_op_U3c_U2b_U3e)(text("for"), _arguments(args)), _pretty(because)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_example)  #88 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def _pretty(result: _coconut.typing.Union[PropertySuccess, PropertyFailure]) -> Doc:  #92 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        if (_coconut.isinstance(result, PropertyTrue) and _coconut.isinstance(result.reason, Just) or _coconut.isinstance(result, PropertyFalse) and _coconut.isinstance(result.reason, Just)) and _coconut.bool():  #94 (line in Coconut source)
            reason = _coconut_sentinel  #94 (line in Coconut source)
            return text(reason)  #94 (line in Coconut source)
        if _coconut.isinstance(result, PropertyTrue):  #95 (line in Coconut source)
            return text("condition is true")  #95 (line in Coconut source)
        if _coconut.isinstance(result, PropertyFalse):  #96 (line in Coconut source)
            return text("condition is false")  #96 (line in Coconut source)
        if (_coconut.isinstance(result, Exist) or _coconut.isinstance(result, CounterExample)):  #97 (line in Coconut source)
            _coconut_case_args_0 = _coconut_case_because_0 = _coconut_sentinel  #97 (line in Coconut source)
            return _exists(_coconut_case_args_0, "", _coconut_case_because_0)  #97 (line in Coconut source)
        if _coconut.isinstance(result, ExistUnique):  #98 (line in Coconut source)
            _coconut_case_args_1 = result.arguments  #98 (line in Coconut source)
            _coconut_case_because_1 = result.because  #98 (line in Coconut source)
            return _exists(_coconut_case_args_1, "unique", _coconut_case_because_1)  #98 (line in Coconut source)
        if _coconut.isinstance(result, Vacuously):  #99 (line in Coconut source)
            failure = result.failure  #99 (line in Coconut source)
            return (_coconut_op_U3c_U2f_U3e)(text("property is vacuously true because"), _pretty(failure))  #99 (line in Coconut source)
        if _coconut.isinstance(result, NotExist):  #100 (line in Coconut source)
            return text("argument does not exist")  #100 (line in Coconut source)
        if _coconut.isinstance(result, AtLeastTwo):  #101 (line in Coconut source)
            args1 = result.first  #101 (line in Coconut source)
            because1 = result.because1  #101 (line in Coconut source)
            args2 = result.second  #101 (line in Coconut source)
            because2 = result.because2  #101 (line in Coconut source)
            return (_coconut_op_U24_U2b_U24)((_coconut_op_U24_U2b_U24)(((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(text("there are at least two"),  #102 (line in Coconut source)
                (text("sets of") if len(args1) > 1 else _blank)),  #103 (line in Coconut source)
                text("arguments satisfying the property:"))),  #104 (line in Coconut source)
                _example(args1, because1)), _example(args2, because2))  #105 (line in Coconut source)


        raise _coconut.NotImplementedError  #92 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(result: _coconut.typing.Union[PropertySuccess, PropertyFailure]) -> None:  #92 (line in Coconut source)
        if _coconut.isinstance(result, PropertyTrue) or _coconut.isinstance(result, PropertyFalse) or _coconut.isinstance(result, Exist) or _coconut.isinstance(result, CounterExample) or _coconut.isinstance(result, ExistUnique) or _coconut.isinstance(result, Vacuously) or _coconut.isinstance(result, NotExist) or _coconut.isinstance(result, AtLeastTwo):  #92 (line in Coconut source)
            pass  #92 (line in Coconut source)
        else:  #92 (line in Coconut source)
            _coconut.match_must_be_total(result)  #92 (line in Coconut source)

else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": '_coconut.typing.Union[PropertySuccess, PropertyFailure]', "return": 'Doc'})  #93 (line in Coconut source)
    def _pretty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                _coconut_match_check_0 = False  #94 (line in Coconut source)
                if not _coconut_match_check_0:  #94 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, PropertyTrue):  #94 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is PropertyTrue and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, PropertyTrue, 'PropertyTrue', 1)  #94 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #94 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #94 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, Just):  #94 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #94 (line in Coconut source)
                                    _coconut_match_set_name_reason = _coconut_match_temp_3[0]  #94 (line in Coconut source)
                                    _coconut_match_check_0 = True  #94 (line in Coconut source)
                    if _coconut_match_check_0:  #94 (line in Coconut source)
                        reason = _coconut_match_set_name_reason  #94 (line in Coconut source)

                if not _coconut_match_check_0:  #94 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_0  #94 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, PropertyFalse):  #94 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PropertyFalse and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, PropertyFalse, 'PropertyFalse', 1)  #94 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #94 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #94 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, Just):  #94 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #94 (line in Coconut source)
                                    _coconut_match_set_name_reason = _coconut_match_temp_7[0]  #94 (line in Coconut source)
                                    _coconut_match_check_0 = True  #94 (line in Coconut source)
                    if _coconut_match_check_0:  #94 (line in Coconut source)
                        reason = _coconut_match_set_name_reason  #94 (line in Coconut source)


            if _coconut_match_check_0:  #94 (line in Coconut source)

                return _coconut_tail_call_of(text)(reason)  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, PropertyTrue):  #95 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is PropertyTrue and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, PropertyTrue, 'PropertyTrue', 1)  #95 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)

                return _coconut_tail_call_of(text)("condition is true")  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, PropertyFalse):  #96 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is PropertyFalse and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, PropertyFalse, 'PropertyFalse', 1)  #96 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)

                return _coconut_tail_call_of(text)("condition is false")  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                _coconut_match_check_0 = False  #97 (line in Coconut source)
                if not _coconut_match_check_0:  #97 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Exist):  #97 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Exist and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, Exist, 'Exist', 2)  #97 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #97 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_13[0]  #97 (line in Coconut source)
                            _coconut_match_set_name_because = _coconut_match_temp_13[1]  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                    if _coconut_match_check_0:  #97 (line in Coconut source)
                        args = _coconut_match_set_name_args  #97 (line in Coconut source)
                        because = _coconut_match_set_name_because  #97 (line in Coconut source)

                if not _coconut_match_check_0:  #97 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12  #97 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, CounterExample):  #97 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is CounterExample and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, CounterExample, 'CounterExample', 2)  #97 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #97 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_15[0]  #97 (line in Coconut source)
                            _coconut_match_set_name_because = _coconut_match_temp_15[1]  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                    if _coconut_match_check_0:  #97 (line in Coconut source)
                        args = _coconut_match_set_name_args  #97 (line in Coconut source)
                        because = _coconut_match_set_name_because  #97 (line in Coconut source)


            if _coconut_match_check_0:  #97 (line in Coconut source)

                return _coconut_tail_call_of(_exists)(args, "", because)  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, ExistUnique):  #98 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is ExistUnique and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, ExistUnique, 'ExistUnique', 2)  #98 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_17[0]  #98 (line in Coconut source)
                        _coconut_match_set_name_because = _coconut_match_temp_17[1]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                args = _coconut_match_set_name_args  #98 (line in Coconut source)
                because = _coconut_match_set_name_because  #98 (line in Coconut source)

                return _coconut_tail_call_of(_exists)(args, "unique", because)  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Vacuously):  #99 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Vacuously and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Vacuously, 'Vacuously', 1)  #99 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_failure = _coconut_match_temp_19[0]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #99 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U2f_U3e))(text("property is vacuously true because"), _pretty(failure))  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, NotExist):  #100 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is NotExist and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, NotExist, 'NotExist', 0)  #100 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)

                return _coconut_tail_call_of(text)("argument does not exist")  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, AtLeastTwo):  #101 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is AtLeastTwo and _coconut.len(_coconut_match_temp_22) == 4 else _coconut_match_data_fields(_coconut_match_temp_22, AtLeastTwo, 'AtLeastTwo', 4)  #101 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_args1 = _coconut_match_temp_23[0]  #101 (line in Coconut source)
                        _coconut_match_set_name_because1 = _coconut_match_temp_23[1]  #101 (line in Coconut source)
                        _coconut_match_set_name_args2 = _coconut_match_temp_23[2]  #101 (line in Coconut source)
                        _coconut_match_set_name_because2 = _coconut_match_temp_23[3]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                args1 = _coconut_match_set_name_args1  #101 (line in Coconut source)
                because1 = _coconut_match_set_name_because1  #101 (line in Coconut source)
                args2 = _coconut_match_set_name_args2  #101 (line in Coconut source)
                because2 = _coconut_match_set_name_because2  #101 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U24_U2b_U24))((_coconut_op_U24_U2b_U24)(((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(text("there are at least two"),  #102 (line in Coconut source)
                    (text("sets of") if len(args1) > 1 else _blank)),  #103 (line in Coconut source)
                    text("arguments satisfying the property:"))),  #104 (line in Coconut source)
                    _example(args1, because1)), _example(args2, because2))  #105 (line in Coconut source)



        if _coconut_match_check_0 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pretty:', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




@_coconut_tco  #108 (line in Coconut source)
def ppFailure(failure: PropertyFailure) -> str:  #108 (line in Coconut source)
    """
    ppFailure :: PropertyFailure -> String
    -- there exists 0 such that
    --    condition is false
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(render)(_pretty(failure))  #114 (line in Coconut source)


# Properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppFailure)  #108 (line in Coconut source)


class _PropertySeries(_coconut.typing.NamedTuple("_PropertySeries", [("examples", 'Series[PropertySuccess]'), ("counterExamples", 'Series[PropertyFailure]'), ("closest", 'Series[(_coconut.typing.Tuple[T.Any, T.List[Argument]])]')])):  #120 (line in Coconut source)
    """What there is to find: why it's true, why it's false, and the innermost properties with the arguments before them."""  #125 (line in Coconut source)


    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('examples', 'counterExamples', 'closest')  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        examples: Series[PropertySuccess]  #120 (line in Coconut source)
        counterExamples: Series[PropertyFailure]  #120 (line in Coconut source)
        closest: Series[(_coconut.typing.Tuple[T.Any, T.List[Argument]])]  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (examples, counterExamples, closest,) = _coconut.data_field_getters(3)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('examples', 'counterExamples', 'closest'))  #120 (line in Coconut source)

class _coconut_union__Quantifier(_coconut.union_base):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    if TYPE_CHECKING:  #128 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_ForAll], _coconut.typing.Type[_Exists], _coconut.typing.Type[_ExistsUnique]], ...]]'  #128 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Quantifier]]'  #128 (line in Coconut source)
    else:  #128 (line in Coconut source)
        _coconut_union_variants = ('_ForAll', '_Exists', '_ExistsUnique')  #128 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Quantifier'))(_coconut_union__Quantifier)  #128 (line in Coconut source)
class _ForAll(_coconut_union__Quantifier, _coconut.collections.namedtuple("_ForAll", ()), _coconut.union_variant):  #129 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ()  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)

class _Exists(_coconut_union__Quantifier, _coconut.collections.namedtuple("_Exists", ()), _coconut.union_variant):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ()  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)

class _ExistsUnique(_coconut_union__Quantifier, _coconut.collections.namedtuple("_ExistsUnique", ()), _coconut.union_variant):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ()  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)



if TYPE_CHECKING:  #128 (line in Coconut source)
    _Quantifier = _ForAll | _Exists | _ExistsUnique  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    _coconut_union__Quantifier.__union_variants__ = (_ForAll, _Exists, _ExistsUnique)  #128 (line in Coconut source)
    _coconut_union__Quantifier.__union__ = _coconut_union__Quantifier  #128 (line in Coconut source)
    _Quantifier = _coconut_union__Quantifier  #128 (line in Coconut source)

class _Env(_coconut.typing.NamedTuple("_Env", [("quantifier", '_Quantifier'), ("hook", '_coconut.typing.Optional[(_coconut.typing.Callable[[TestQuality], T.Any])]')])):  #134 (line in Coconut source)
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('quantifier', 'hook')  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        quantifier: _Quantifier  #134 (line in Coconut source)
        hook: _coconut.typing.Optional[(_coconut.typing.Callable[[TestQuality], T.Any])]  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (quantifier, hook,) = _coconut.data_field_getters(2)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)

    @_coconut_tco  #135 (line in Coconut source)
    def tested(self, quality: TestQuality) -> Series[T.Any]:  #135 (line in Coconut source)
        """Tells the hook about a test, as part of the search."""  #136 (line in Coconut source)
        if self.hook is None:  #137 (line in Coconut source)
            return _coconut_tail_call_of(pure_)(())  #137 (line in Coconut source)
        return _coconut_tail_call_of(Series.__lift__)(self.hook(quality))  #137 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('quantifier', 'hook'))  #137 (line in Coconut source)

class Property(_coconut.typing.NamedTuple("Property", [("run", '_coconut.typing.Callable[[_Env], _PropertySeries]')])):  #140 (line in Coconut source)
    """
    newtype Property m
    -- a testable property, from forAll, exists, existsUnique, over, (==>),
    --  or just a function that returns a bool
    """  #145 (line in Coconut source)

    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('run',)  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        run: _coconut.typing.Callable[[_Env], _PropertySeries]  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)

    def __repr__(self) -> str:  #147 (line in Coconut source)
        return "<Property>"  #147 (line in Coconut source)


    @_coconut_tco  #149 (line in Coconut source)
    def __evaluateExample__(self, _: T.Any) -> IO[T.Any]:  #149 (line in Coconut source)
        """What Hspec does with one: check it up to depth 5 (as hspec-smallcheck does)."""  #150 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: assertProperty(5, self))  #151 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #151 (line in Coconut source)

def _atomic(examples: Series, counter_examples: Series) -> _PropertySeries:  #154 (line in Coconut source)
    _coconut_where_prop_0 = _PropertySeries(  #156 (line in Coconut source)
        examples, counter_examples, pure_((Property(lambda _: _atomic(examples, counter_examples)), [])))  #157 (line in Coconut source)


    return _coconut_where_prop_0  #155 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atomic)  #154 (line in Coconut source)


def _always(examples: _coconut.typing.Callable[[_Env], Series], counter_examples: _coconut.typing.Callable[[_Env], Series]) -> Property:  #161 (line in Coconut source)
    return Property(lambda env: _atomic(examples(env), counter_examples(env)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_always)  #161 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _decided(ok: bool, reason: Maybe[Reason]=nothing) -> Property:  #165 (line in Coconut source)
    """A property that's just true or false, perhaps with a reason."""  #166 (line in Coconut source)
    return _coconut_tail_call_of(_always)(  #167 (line in Coconut source)
        lambda env: (bind)(env.tested(GoodTest()), (lambda _: pure_(PropertyTrue(reason)) if ok else _nothing_found)),  #168 (line in Coconut source)
        lambda env: (bind)(env.tested(GoodTest()), (lambda _: _nothing_found if ok else pure_(PropertyFalse(reason)))))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decided)  #165 (line in Coconut source)


_nothing_found: Series[T.Any] = Series.__empty__()  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _called(func: _coconut.typing.Callable[..., T.Any], *args: T.Any) -> Property:  #176 (line in Coconut source)
    """func's result as a property, which is false if it raises."""  #177 (line in Coconut source)
    try:  #178 (line in Coconut source)
        result = func(*args)  #179 (line in Coconut source)
    except Exception as err:  #180 (line in Coconut source)
        return _coconut_tail_call_of(_decided)(False, Just(": ".join((part for part in (type(err).__name__, str(err)) if part))))  #181 (line in Coconut source)
    return _coconut_tail_call_of(test)(result)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_called)  #176 (line in Coconut source)


def _later(thunk: _coconut.typing.Callable[[], Property]) -> Property:  #185 (line in Coconut source)
    """A property that's only made once something looks for what it finds."""  #186 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #187 (line in Coconut source)
        if TYPE_CHECKING:  #187 (line in Coconut source)
            env = find = _coconut.typing.cast(_coconut.typing.Any, None)  #187 (line in Coconut source)
        else:  #187 (line in Coconut source)
            try: env = _coconut_lambda_locals_0['env'] if 'env' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #187 (line in Coconut source)
            except _coconut.NameError: pass  #187 (line in Coconut source)
            try: find = _coconut_lambda_locals_0['find'] if 'find' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #187 (line in Coconut source)
            except _coconut.NameError: pass  #187 (line in Coconut source)
        @_coconut_tco  #187 (line in Coconut source)
        def _coconut_lambda_0(d: Depth):  #188 (line in Coconut source)
            return _coconut_tail_call_of(runSeries)(d, find(thunk().run(env)))  #188 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #187 (line in Coconut source)
            lambda: {"Depth": lambda: Depth})  #188 (line in Coconut source)



        return _coconut_lambda_0  #191 (line in Coconut source)
    return Property(lambda env: _PropertySeries(*(  #187 (line in Coconut source)
        Series(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: env, lambda: find, ))))  #188 (line in Coconut source)
        for find in (((lambda _coconut_obj: _coconut_obj.examples) if TYPE_CHECKING else _coconut.operator.attrgetter("examples")), ((lambda _coconut_obj: _coconut_obj.counterExamples) if TYPE_CHECKING else _coconut.operator.attrgetter("counterExamples")), ((lambda _coconut_obj: _coconut_obj.closest) if TYPE_CHECKING else _coconut.operator.attrgetter("closest"))))))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later)  #185 (line in Coconut source)


if TYPE_CHECKING:  #193 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    def test(prop: T.Any) -> Property:  #193 (line in Coconut source)
        """
    test :: Testable m a => a -> Property m
    -- a Property from a bool, a Property, None (True, so that a function can
    --  just assert things), an Either (which has a reason for being true, on
    --  the Right, or false), an IO action with any of those, or a function
    --  whose parameters are annotated with their types; a function or an
    --  action that raises is false
    """  #193 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        if _coconut.isinstance(prop, Property):  #203 (line in Coconut source)
            _coconut_case_prop_0 = prop  #203 (line in Coconut source)
            return _coconut_case_prop_0  #203 (line in Coconut source)
        _coconut_case_prop_1 = prop  #204 (line in Coconut source)
        if _coconut_case_prop_1 is None or (isinstance)(_coconut_case_prop_1, bool):  #204 (line in Coconut source)
            return _decided(_coconut_case_prop_1 is not False)  #204 (line in Coconut source)
        if _coconut.isinstance(prop, Left):  #205 (line in Coconut source)
            _coconut_case_reason_0 = _coconut.fields_of(Left)(prop)[0]  #205 (line in Coconut source)
            return _decided(False, Just(_coconut_case_reason_0))  #205 (line in Coconut source)
        if _coconut.isinstance(prop, Right):  #206 (line in Coconut source)
            _coconut_case_reason_1 = _coconut.fields_of(Right)(prop)[0]  #206 (line in Coconut source)
            return _decided(True, Just(_coconut_case_reason_1))  #206 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #207 (line in Coconut source)
        if _coconut.is_instance(prop, _coconut_case_instance_0):  #207 (line in Coconut source)
            _coconut_case_prop_2 = prop  #207 (line in Coconut source)
            return monadic(IO(lambda: _called(lambda: unIO(_coconut_case_prop_2))))  #207 (line in Coconut source)
        _coconut_case_prop_3 = prop  #208 (line in Coconut source)
        if callable(_coconut_case_prop_3):  #208 (line in Coconut source)
            return _of_function(_coconut_case_prop_3, _param_types(_coconut_case_prop_3), ())  #208 (line in Coconut source)
        raise TypeError("not a testable property: " + repr(prop))  #210 (line in Coconut source)


else:  #193 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    @_coconut_match_params('0 prop', {"prop": 'T.Any', "return": 'Property'})  #201 (line in Coconut source)
    def test(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)
        """
    test :: Testable m a => a -> Property m
    -- a Property from a bool, a Property, None (True, so that a function can
    --  just assert things), an Either (which has a reason for being true, on
    --  the Right, or false), an IO action with any of those, or a function
    --  whose parameters are annotated with their types; a function or an
    --  action that raises is false
    """  #193 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #193 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #193 (line in Coconut source)
        if not _coconut_match_check_1:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("prop" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prop")  #203 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, Property):  #203 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_24  #203 (line in Coconut source)
                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                        _coconut_match_check_1 = True  #203 (line in Coconut source)
            if _coconut_match_check_1:  #203 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #203 (line in Coconut source)

                return prop  #203 (line in Coconut source)

        if not _coconut_match_check_1:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("prop" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prop")  #204 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_25  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_1 = True  #204 (line in Coconut source)
            if _coconut_match_check_1:  #204 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #204 (line in Coconut source)
                if prop is None or (isinstance)(prop, bool):  #204 (line in Coconut source)

                    return _coconut_tail_call_of(_decided)(prop is not False)  #204 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    _coconut_match_check_1 = False  #204 (line in Coconut source)

        if not _coconut_match_check_1:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 1:  #205 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #205 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Left):  #205 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Left, 'Left', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #205 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_27[0]  #205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #205 (line in Coconut source)
                            _coconut_match_check_1 = True  #205 (line in Coconut source)
            if _coconut_match_check_1:  #205 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #205 (line in Coconut source)

                return _coconut_tail_call_of(_decided)(False, Just(reason))  #205 (line in Coconut source)

        if not _coconut_match_check_1:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 1:  #206 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Right):  #206 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Right, 'Right', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #206 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_29[0]  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_1 = True  #206 (line in Coconut source)
            if _coconut_match_check_1:  #206 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #206 (line in Coconut source)

                return _coconut_tail_call_of(_decided)(True, Just(reason))  #206 (line in Coconut source)

        if not _coconut_match_check_1:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("prop" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prop")  #207 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, IO):  #207 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_30  #207 (line in Coconut source)
                    if not _coconut_match_kwargs:  #207 (line in Coconut source)
                        _coconut_match_check_1 = True  #207 (line in Coconut source)
            if _coconut_match_check_1:  #207 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #207 (line in Coconut source)

                return _coconut_tail_call_of(monadic)(IO(lambda: _called(lambda: unIO(prop))))  #207 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("prop" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prop")  #208 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_31  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #208 (line in Coconut source)
                if callable(prop):  #208 (line in Coconut source)

                    return _coconut_tail_call_of(_of_function)(prop, _param_types(prop), ())  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut_match_check_1 = False  #208 (line in Coconut source)

        if not _coconut_match_check_1:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("prop" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prop")  #209 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_32  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #209 (line in Coconut source)

                raise TypeError("not a testable property: " + repr(prop))  #210 (line in Coconut source)



        if _coconut_match_check_1 is False:  #193 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def test:', _coconut_match_args, _coconut_match_kwargs)  #193 (line in Coconut source)




if TYPE_CHECKING:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def _of_function(func: _coconut.typing.Callable[..., T.Any], types: T.List[T.Any], args: T.Tuple[T.Any, ...]) -> Property:  #213 (line in Coconut source)
        """A function as a property, given the types of its parameters after args."""  #213 (line in Coconut source)

        if _coconut.isinstance(types, _coconut.abc.Sequence) and _coconut.len(types) == 0:  #216 (line in Coconut source)
            return _later(lambda: _called(func, *args))  #216 (line in Coconut source)
        if _coconut.isinstance(types, _coconut.abc.Sequence) and _coconut.len(types) >= 1:  #217 (line in Coconut source)
            tp = types[0]  # pyright: ignore[reportGeneralTypeIssues]  #217 (line in Coconut source)
            rest = _coconut.list(types)[1:]  #217 (line in Coconut source)
            return over(series(tp), lambda x: _of_function(func, rest, (*args, x)))  #217 (line in Coconut source)


        raise _coconut.NotImplementedError  #213 (line in Coconut source)
else:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    @_coconut_match_params('2 func, types, args', {"func": '_coconut.typing.Callable[..., T.Any]', "types": 'T.List[T.Any]', "args": 'T.Tuple[T.Any, ...]', "return": 'Property'})  #214 (line in Coconut source)
    def _of_function(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)
        """A function as a property, given the types of its parameters after args."""  #213 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #213 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #213 (line in Coconut source)
        if not _coconut_match_check_2:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #216 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #216 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #216 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 0):  #216 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_34  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                        _coconut_match_check_2 = True  #216 (line in Coconut source)
            if _coconut_match_check_2:  #216 (line in Coconut source)
                func = _coconut_match_set_name_func  #216 (line in Coconut source)
                args = _coconut_match_set_name_args  #216 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #216 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _of_function:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #216 (line in Coconut source)

                return _coconut_tail_call_of(_later)(lambda: _called(func, *args))  #216 (line in Coconut source)

        if not _coconut_match_check_2:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #217 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #217 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #217 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) >= 1):  #217 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_35[0]  #217 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_36  #217 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut.list(_coconut_match_temp_35)[1:]  #217 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_37  #217 (line in Coconut source)
                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                        _coconut_match_check_2 = True  #217 (line in Coconut source)
            if _coconut_match_check_2:  #217 (line in Coconut source)
                func = _coconut_match_set_name_func  #217 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #217 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #217 (line in Coconut source)
                args = _coconut_match_set_name_args  #217 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #217 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _of_function:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #217 (line in Coconut source)

                return _coconut_tail_call_of(over)(series(tp), lambda x: _of_function(func, rest, (*args, x)))  #217 (line in Coconut source)



        if _coconut_match_check_2 is False:  #213 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _of_function:', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #220 (line in Coconut source)

def over(s: Series[_coconut_typevar_A_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> Property:  #220 (line in Coconut source)
    """
    over :: (Show a, Testable m b) => Series m a -> (a -> b) -> Property m
    -- a property of the values of a series, instead of those of the
    --  parameter's type
    """  #225 (line in Coconut source)
    return Property(lambda env: _quantified(env.quantifier, env, asSeries(s), lambda x: _called(func, x).run(env)))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over)  #220 (line in Coconut source)


if TYPE_CHECKING:  #229 (line in Coconut source)
    _Tested = _coconut.TypeAliasType("_Tested", '_coconut.typing.Callable[[T.Any], _PropertySeries]')  # type: _coconut.typing.TypeAlias  #229 (line in Coconut source)
else:  #229 (line in Coconut source)
    _Tested = _coconut_type_alias('_Tested', '_coconut.typing.Callable[[T.Any], _PropertySeries]', _coconut.globals())  #229 (line in Coconut source)



@_coconut_tco  #232 (line in Coconut source)
def _closest(s: Series, tested: _Tested) -> Series:  #232 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #233 (line in Coconut source)
        if TYPE_CHECKING:  #233 (line in Coconut source)
            x = _coconut.typing.cast(_coconut.typing.Any, None)  #233 (line in Coconut source)
        else:  #233 (line in Coconut source)
            try: x = _coconut_lambda_locals_1['x'] if 'x' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #233 (line in Coconut source)
            except _coconut.NameError: pass  #233 (line in Coconut source)
        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((prop, [show(x), *args])) for [prop, args] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #233 (line in Coconut source)
        else:  #233 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #233 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)
                _coconut_match_check_3 = False  #233 (line in Coconut source)
                if TYPE_CHECKING:  #233 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_sentinel  #233 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #233 (line in Coconut source)
                    prop = _coconut_sentinel  #233 (line in Coconut source)
                    args = _coconut_sentinel  #233 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
                if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #233 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2):  #233 (line in Coconut source)
                        _coconut_match_set_name_prop = _coconut_match_temp_38[0]  #233 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_38[1]  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_3 = True  #233 (line in Coconut source)
                if _coconut_match_check_3:  #233 (line in Coconut source)
                    prop = _coconut_match_set_name_prop  #233 (line in Coconut source)
                    args = _coconut_match_set_name_args  #233 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #233 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'s `bind` (x => tested(x).closest |> fmap$(def ((prop, args)) => (prop, [show(x), *args])))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #233 (line in Coconut source)
                if _coconut_match_check_3 is False:  #233 (line in Coconut source)
                    raise _coconut_FunctionMatchError('s `bind` (x => tested(x).closest |> fmap$(def ((prop, args)) => (prop, [show(x), *args])))', _coconut_match_args, _coconut_match_kwargs)  #233 (line in Coconut source)
                return (prop, [show(x), *args])  #233 (line in Coconut source)

        return _coconut_lambda_1  #233 (line in Coconut source)
    return _coconut_tail_call_of((bind))(s, (lambda x: (fmap)(((lambda _coconut_lambda_arg_0: ([((prop, [show(x), *args])) for [prop, args] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, )))), tested(x).closest)))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closest)  #232 (line in Coconut source)


if TYPE_CHECKING:  #236 (line in Coconut source)
    def _quantified(quantifier: _Quantifier, env: _Env, s: Series, tested: _Tested) -> _PropertySeries:  #236 (line in Coconut source)

        if _coconut.isinstance(quantifier, _ForAll):  #238 (line in Coconut source)
            _coconut_where_failure_0 = (bind)(s, (lambda x: (fmap)(_coconut_partial(_with_counterexample, show(x)), tested(x).counterExamples)))  #241 (line in Coconut source)
            return _PropertySeries(  #238 (line in Coconut source)
                (fmap)(lambda _: PropertyTrue(nothing), lnot(_coconut_where_failure_0)), _coconut_where_failure_0, _closest(s, tested))  #239 (line in Coconut source)

        if _coconut.isinstance(quantifier, _Exists):  #242 (line in Coconut source)
            _coconut_where_success_0 = (bind)(s, (lambda x: (fmap)(_coconut_partial(_with_example, show(x)), tested(x).examples)))  #245 (line in Coconut source)
            return _PropertySeries(  #242 (line in Coconut source)
                _coconut_where_success_0, (fmap)(lambda _: NotExist(), lnot(_coconut_where_success_0)), _closest(s, tested))  #243 (line in Coconut source)

        if _coconut.isinstance(quantifier, _ExistsUnique):  #246 (line in Coconut source)
            _coconut_where_closest_0 = _closest(s, tested)  #249 (line in Coconut source)
            @_coconut_tco  #250 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #250 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)
                _coconut_match_check_4 = False  #250 (line in Coconut source)
                if TYPE_CHECKING:  #250 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_sentinel  #250 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #250 (line in Coconut source)
                    prop = _coconut_sentinel  #250 (line in Coconut source)
                    args = _coconut_sentinel  #250 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
                if _coconut_match_args_len == 1:  #250 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #250 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_39) == 2):  #250 (line in Coconut source)
                        _coconut_match_set_name_prop = _coconut_match_temp_39[0]  #250 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_39[1]  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_4 = True  #250 (line in Coconut source)
                if _coconut_match_check_4:  #250 (line in Coconut source)
                    prop = _coconut_match_set_name_prop  #250 (line in Coconut source)
                    args = _coconut_match_set_name_args  #250 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #250 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((prop, args)) => once(prop.run(env).examples) |> fmap$(because => (args, because))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #250 (line in Coconut source)
                if _coconut_match_check_4 is False:  #250 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((prop, args)) => once(prop.run(env).examples) |> fmap$(because => (args, because))', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda because: (args, because), once(prop.run(env).examples))  #251 (line in Coconut source)

            _coconut_where_search_0 = _at_most(2, (bind)(_coconut_where_closest_0, (_coconut_lambda_2)))  #250 (line in Coconut source)


            return _PropertySeries(  #246 (line in Coconut source)
                (bind)(_coconut_where_search_0, _only_one), (bind)(_coconut_where_search_0, _not_one), _coconut_where_closest_0)  #247 (line in Coconut source)

        raise _coconut.NotImplementedError  #236 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(quantifier: _Quantifier, env: _Env, s: Series, tested: _Tested) -> None:  #236 (line in Coconut source)
        if _coconut.isinstance(quantifier, _ForAll) or _coconut.isinstance(quantifier, _Exists) or _coconut.isinstance(quantifier, _ExistsUnique):  #236 (line in Coconut source)
            pass  #236 (line in Coconut source)
        else:  #236 (line in Coconut source)
            _coconut.match_must_be_total(quantifier)  #236 (line in Coconut source)

else:  #236 (line in Coconut source)
    @_coconut_match_params('1 quantifier, env, s, tested', {"quantifier": '_Quantifier', "env": '_Env', "s": 'Series', "tested": '_Tested', "return": '_PropertySeries'})  #236 (line in Coconut source)
    def _quantified(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #236 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #236 (line in Coconut source)
        if not _coconut_match_check_5:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("tested" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #238 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #238 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tested")  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, _ForAll):  #238 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is _ForAll and _coconut.len(_coconut_match_temp_40) == 0 else _coconut_match_data_fields(_coconut_match_temp_40, _ForAll, '_ForAll', 0)  #238 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_41  #238 (line in Coconut source)
                    _coconut_match_set_name_tested = _coconut_match_temp_42  #238 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_5 = True  #238 (line in Coconut source)
            if _coconut_match_check_5:  #238 (line in Coconut source)
                s = _coconut_match_set_name_s  #238 (line in Coconut source)
                tested = _coconut_match_set_name_tested  #238 (line in Coconut source)

                _coconut_where_failure_0 = (bind)(s, (lambda x: (fmap)(_coconut_partial(_with_counterexample, show(x)), tested(x).counterExamples)))  #241 (line in Coconut source)
                return _PropertySeries(  #238 (line in Coconut source)
                    (fmap)(lambda _: PropertyTrue(nothing), lnot(_coconut_where_failure_0)), _coconut_where_failure_0, _closest(s, tested))  #239 (line in Coconut source)


        if not _coconut_match_check_5:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("tested" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #242 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #242 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tested")  #242 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, _Exists):  #242 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is _Exists and _coconut.len(_coconut_match_temp_44) == 0 else _coconut_match_data_fields(_coconut_match_temp_44, _Exists, '_Exists', 0)  #242 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_45  #242 (line in Coconut source)
                    _coconut_match_set_name_tested = _coconut_match_temp_46  #242 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #242 (line in Coconut source)
                        if not _coconut_match_kwargs:  #242 (line in Coconut source)
                            _coconut_match_check_5 = True  #242 (line in Coconut source)
            if _coconut_match_check_5:  #242 (line in Coconut source)
                s = _coconut_match_set_name_s  #242 (line in Coconut source)
                tested = _coconut_match_set_name_tested  #242 (line in Coconut source)

                _coconut_where_success_0 = (bind)(s, (lambda x: (fmap)(_coconut_partial(_with_example, show(x)), tested(x).examples)))  #245 (line in Coconut source)
                return _PropertySeries(  #242 (line in Coconut source)
                    _coconut_where_success_0, (fmap)(lambda _: NotExist(), lnot(_coconut_where_success_0)), _closest(s, tested))  #243 (line in Coconut source)


        if not _coconut_match_check_5:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("tested" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #246 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("env")  #246 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #246 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tested")  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, _ExistsUnique):  #246 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is _ExistsUnique and _coconut.len(_coconut_match_temp_48) == 0 else _coconut_match_data_fields(_coconut_match_temp_48, _ExistsUnique, '_ExistsUnique', 0)  #246 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_temp_49  #246 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_50  #246 (line in Coconut source)
                    _coconut_match_set_name_tested = _coconut_match_temp_51  #246 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_5 = True  #246 (line in Coconut source)
            if _coconut_match_check_5:  #246 (line in Coconut source)
                env = _coconut_match_set_name_env  #246 (line in Coconut source)
                s = _coconut_match_set_name_s  #246 (line in Coconut source)
                tested = _coconut_match_set_name_tested  #246 (line in Coconut source)

                _coconut_where_closest_0 = _closest(s, tested)  #249 (line in Coconut source)
                @_coconut_tco  #250 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #250 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)
                    _coconut_match_check_4 = False  #250 (line in Coconut source)
                    if TYPE_CHECKING:  #250 (line in Coconut source)
                        _coconut_match_set_name_prop = _coconut_sentinel  #250 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_sentinel  #250 (line in Coconut source)
                        prop = _coconut_sentinel  #250 (line in Coconut source)
                        args = _coconut_sentinel  #250 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #250 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_args[0]  #250 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_39) == 2):  #250 (line in Coconut source)
                            _coconut_match_set_name_prop = _coconut_match_temp_39[0]  #250 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_39[1]  #250 (line in Coconut source)
                            if not _coconut_match_kwargs:  #250 (line in Coconut source)
                                _coconut_match_check_4 = True  #250 (line in Coconut source)
                    if _coconut_match_check_4:  #250 (line in Coconut source)
                        prop = _coconut_match_set_name_prop  #250 (line in Coconut source)
                        args = _coconut_match_set_name_args  #250 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #250 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((prop, args)) => once(prop.run(env).examples) |> fmap$(because => (args, because))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #250 (line in Coconut source)
                    if _coconut_match_check_4 is False:  #250 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((prop, args)) => once(prop.run(env).examples) |> fmap$(because => (args, because))', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(lambda because: (args, because), once(prop.run(env).examples))  #251 (line in Coconut source)

                _coconut_where_search_0 = _at_most(2, (bind)(_coconut_where_closest_0, (_coconut_lambda_2)))  #250 (line in Coconut source)


                return _PropertySeries(  #246 (line in Coconut source)
                    (bind)(_coconut_where_search_0, _only_one), (bind)(_coconut_where_search_0, _not_one), _coconut_where_closest_0)  #247 (line in Coconut source)


        if _coconut_match_check_5 is False:  #236 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _quantified:', _coconut_match_args, _coconut_match_kwargs)  #236 (line in Coconut source)




if TYPE_CHECKING:  #255 (line in Coconut source)
    def _with_counterexample(arg: Argument, failure: PropertyFailure) -> PropertyFailure:  #255 (line in Coconut source)

        if _coconut.isinstance(failure, CounterExample):  #257 (line in Coconut source)
            args = failure.arguments  #257 (line in Coconut source)
            because = failure.because  #257 (line in Coconut source)
            return CounterExample([arg, *args], because)  #257 (line in Coconut source)
        return CounterExample([arg,], failure)  #258 (line in Coconut source)


else:  #255 (line in Coconut source)
    @_coconut_match_params('0 arg, failure', {"arg": 'Argument', "failure": 'PropertyFailure', "return": 'PropertyFailure'})  #255 (line in Coconut source)
    def _with_counterexample(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #255 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
        if not _coconut_match_check_6:  #257 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("arg" not in _coconut_match_kwargs):  #257 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_args[0]  #257 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, CounterExample):  #257 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is CounterExample and _coconut.len(_coconut_match_temp_53) == 2 else _coconut_match_data_fields(_coconut_match_temp_53, CounterExample, 'CounterExample', 2)  #257 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #257 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_54[0]  #257 (line in Coconut source)
                        _coconut_match_set_name_because = _coconut_match_temp_54[1]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_6 = True  #257 (line in Coconut source)
            if _coconut_match_check_6:  #257 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #257 (line in Coconut source)
                args = _coconut_match_set_name_args  #257 (line in Coconut source)
                because = _coconut_match_set_name_because  #257 (line in Coconut source)

                return CounterExample([arg, *args], because)  #257 (line in Coconut source)

        if not _coconut_match_check_6:  #258 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("failure" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #258 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("failure")  #258 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_55  #258 (line in Coconut source)
                _coconut_match_set_name_failure = _coconut_match_temp_56  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_6 = True  #258 (line in Coconut source)
            if _coconut_match_check_6:  #258 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #258 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #258 (line in Coconut source)

                return CounterExample([arg,], failure)  #258 (line in Coconut source)



        if _coconut_match_check_6 is False:  #255 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_counterexample:', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)




if TYPE_CHECKING:  #261 (line in Coconut source)
    def _with_example(arg: Argument, success: PropertySuccess) -> PropertySuccess:  #261 (line in Coconut source)

        if _coconut.isinstance(success, Exist):  #263 (line in Coconut source)
            args = success.arguments  #263 (line in Coconut source)
            because = success.because  #263 (line in Coconut source)
            return Exist([arg, *args], because)  #263 (line in Coconut source)
        return Exist([arg,], success)  #264 (line in Coconut source)


else:  #261 (line in Coconut source)
    @_coconut_match_params('0 arg, success', {"arg": 'Argument', "success": 'PropertySuccess', "return": 'PropertySuccess'})  #261 (line in Coconut source)
    def _with_example(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #261 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #261 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #261 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #261 (line in Coconut source)
        if not _coconut_match_check_7:  #263 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("arg" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Exist):  #263 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Exist and _coconut.len(_coconut_match_temp_57) == 2 else _coconut_match_data_fields(_coconut_match_temp_57, Exist, 'Exist', 2)  #263 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #263 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_58[0]  #263 (line in Coconut source)
                        _coconut_match_set_name_because = _coconut_match_temp_58[1]  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_7 = True  #263 (line in Coconut source)
            if _coconut_match_check_7:  #263 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #263 (line in Coconut source)
                args = _coconut_match_set_name_args  #263 (line in Coconut source)
                because = _coconut_match_set_name_because  #263 (line in Coconut source)

                return Exist([arg, *args], because)  #263 (line in Coconut source)

        if not _coconut_match_check_7:  #264 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("success" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #264 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("success")  #264 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_59  #264 (line in Coconut source)
                _coconut_match_set_name_success = _coconut_match_temp_60  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                    _coconut_match_check_7 = True  #264 (line in Coconut source)
            if _coconut_match_check_7:  #264 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #264 (line in Coconut source)
                success = _coconut_match_set_name_success  #264 (line in Coconut source)

                return Exist([arg,], success)  #264 (line in Coconut source)



        if _coconut_match_check_7 is False:  #261 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_example:', _coconut_match_args, _coconut_match_kwargs)  #261 (line in Coconut source)




if TYPE_CHECKING:  #267 (line in Coconut source)
    _Example = _coconut.TypeAliasType("_Example", '(_coconut.typing.Tuple[T.List[Argument], PropertySuccess])')  # type: _coconut.typing.TypeAlias  #267 (line in Coconut source)
else:  #267 (line in Coconut source)
    _Example = _coconut_type_alias('_Example', '(_coconut.typing.Tuple[T.List[Argument], PropertySuccess])', _coconut.globals())  #267 (line in Coconut source)



if TYPE_CHECKING:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    def _only_one(found: T.List[_Example]) -> Series[PropertySuccess]:  #270 (line in Coconut source)

        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 1 and _coconut.bool():  #272 (line in Coconut source)
            _coconut_case_item_0 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #272 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #272 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #272 (line in Coconut source)
            args = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #272 (line in Coconut source)
            because = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #272 (line in Coconut source)
            return pure_(ExistUnique(args, because))  #272 (line in Coconut source)
        return _nothing_found  #273 (line in Coconut source)


else:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'T.List[_Example]', "return": 'Series[PropertySuccess]'})  #271 (line in Coconut source)
    def _only_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #270 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
        if not _coconut_match_check_8:  #272 (line in Coconut source)
            if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #272 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 1):  #272 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_61[0]  #272 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list) or _coconut.isinstance(_coconut_match_temp_62, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_62) == 2):  #272 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_62[0]  #272 (line in Coconut source)
                        _coconut_match_set_name_because = _coconut_match_temp_62[1]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_8 = True  #272 (line in Coconut source)
            if _coconut_match_check_8:  #272 (line in Coconut source)
                args = _coconut_match_set_name_args  #272 (line in Coconut source)
                because = _coconut_match_set_name_because  #272 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_62, _coconut.str_like_types)):  #272 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _only_one:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #272 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(ExistUnique(args, because))  #272 (line in Coconut source)

        if not _coconut_match_check_8:  #273 (line in Coconut source)
            if _coconut_match_args_len == 1:  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_8 = True  #273 (line in Coconut source)
            if _coconut_match_check_8:  #273 (line in Coconut source)

                return _nothing_found  #273 (line in Coconut source)



        if _coconut_match_check_8 is False:  #270 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _only_one:', _coconut_match_args, _coconut_match_kwargs)  #270 (line in Coconut source)




if TYPE_CHECKING:  #276 (line in Coconut source)
    @_coconut_tco  #276 (line in Coconut source)
    def _not_one(found: T.List[_Example]) -> Series[PropertyFailure]:  #276 (line in Coconut source)

        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 0:  #278 (line in Coconut source)
            return pure_(NotExist())  #278 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #279 (line in Coconut source)
            _coconut_case_item_1 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #279 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #279 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #279 (line in Coconut source)
            _coconut_case_item_2 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #279 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #279 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #279 (line in Coconut source)
            args1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #279 (line in Coconut source)
            because1 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #279 (line in Coconut source)
            args2 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #279 (line in Coconut source)
            because2 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #279 (line in Coconut source)
            return pure_(AtLeastTwo(args1, because1, args2, because2))  #279 (line in Coconut source)
        return _nothing_found  #280 (line in Coconut source)


else:  #276 (line in Coconut source)
    @_coconut_tco  #276 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'T.List[_Example]', "return": 'Series[PropertyFailure]'})  #277 (line in Coconut source)
    def _not_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #276 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #276 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #276 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #276 (line in Coconut source)
        if not _coconut_match_check_9:  #278 (line in Coconut source)
            if _coconut_match_args_len == 1:  #278 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #278 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list) or _coconut.isinstance(_coconut_match_temp_63, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_63) == 0):  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_9 = True  #278 (line in Coconut source)
            if _coconut_match_check_9:  #278 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_63, _coconut.str_like_types)):  #278 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _not_one:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #278 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(NotExist())  #278 (line in Coconut source)

        if not _coconut_match_check_9:  #279 (line in Coconut source)
            if _coconut_match_args_len == 1:  #279 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #279 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_64) == 2):  #279 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_64[0]  #279 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_64[1]  #279 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_65) == 2) and ((_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list) or _coconut.isinstance(_coconut_match_temp_66, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_66) == 2):  #279 (line in Coconut source)
                        _coconut_match_set_name_args1 = _coconut_match_temp_65[0]  #279 (line in Coconut source)
                        _coconut_match_set_name_because1 = _coconut_match_temp_65[1]  #279 (line in Coconut source)
                        _coconut_match_set_name_args2 = _coconut_match_temp_66[0]  #279 (line in Coconut source)
                        _coconut_match_set_name_because2 = _coconut_match_temp_66[1]  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_9 = True  #279 (line in Coconut source)
            if _coconut_match_check_9:  #279 (line in Coconut source)
                args1 = _coconut_match_set_name_args1  #279 (line in Coconut source)
                because1 = _coconut_match_set_name_because1  #279 (line in Coconut source)
                args2 = _coconut_match_set_name_args2  #279 (line in Coconut source)
                because2 = _coconut_match_set_name_because2  #279 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_66, _coconut.str_like_types)):  #279 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _not_one:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #279 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(AtLeastTwo(args1, because1, args2, because2))  #279 (line in Coconut source)

        if not _coconut_match_check_9:  #280 (line in Coconut source)
            if _coconut_match_args_len == 1:  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_9 = True  #280 (line in Coconut source)
            if _coconut_match_check_9:  #280 (line in Coconut source)

                return _nothing_found  #280 (line in Coconut source)



        if _coconut_match_check_9 is False:  #276 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _not_one:', _coconut_match_args, _coconut_match_kwargs)  #276 (line in Coconut source)




@_coconut_tco  #283 (line in Coconut source)
def _at_most(n: int, s: Series) -> Series[T.List[T.Any]]:  #283 (line in Coconut source)
    """The first n values, all at once."""  #284 (line in Coconut source)
    if n <= 0:  #285 (line in Coconut source)
        return _coconut_tail_call_of(pure_)([])  #285 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(s), _coconut_partial(_at_most_split, n))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_most)  #283 (line in Coconut source)


if TYPE_CHECKING:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    def _at_most_split(n: int, split: T.Any) -> Series[T.List[T.Any]]:  #288 (line in Coconut source)

        _coconut_case_split_0 = split  #290 (line in Coconut source)
        if _coconut_case_split_0:  #290 (line in Coconut source)
            return (fmap)(lambda xs: [_coconut_case_split_0.x[0], *xs], _at_most(n - 1, _coconut_case_split_0.x[1]))  #290 (line in Coconut source)
        return pure_([])  #291 (line in Coconut source)


else:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    @_coconut_match_params('0 n, split', {"n": 'int', "split": 'T.Any', "return": 'Series[T.List[T.Any]]'})  #289 (line in Coconut source)
    def _at_most_split(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #288 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #288 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #288 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #288 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #288 (line in Coconut source)
        if not _coconut_match_check_10:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #290 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("split" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #290 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("split")  #290 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_67  #290 (line in Coconut source)
                _coconut_match_set_name_split = _coconut_match_temp_68  #290 (line in Coconut source)
                if not _coconut_match_kwargs:  #290 (line in Coconut source)
                    _coconut_match_check_10 = True  #290 (line in Coconut source)
            if _coconut_match_check_10:  #290 (line in Coconut source)
                n = _coconut_match_set_name_n  #290 (line in Coconut source)
                split = _coconut_match_set_name_split  #290 (line in Coconut source)
                if split:  #290 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda xs: [split.x[0], *xs], _at_most(n - 1, split.x[1]))  #290 (line in Coconut source)
                else:  #290 (line in Coconut source)
                    _coconut_match_check_10 = False  #290 (line in Coconut source)

        if not _coconut_match_check_10:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #291 (line in Coconut source)
            if _coconut_match_args_len == 2:  #291 (line in Coconut source)
                if not _coconut_match_kwargs:  #291 (line in Coconut source)
                    _coconut_match_check_10 = True  #291 (line in Coconut source)
            if _coconut_match_check_10:  #291 (line in Coconut source)

                return _coconut_tail_call_of(pure_)([])  #291 (line in Coconut source)



        if _coconut_match_check_10 is False:  #288 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _at_most_split:', _coconut_match_args, _coconut_match_kwargs)  #288 (line in Coconut source)




@_coconut_tco  #294 (line in Coconut source)
def monadic(m: T.Any) -> Property:  #294 (line in Coconut source)
    """
    monadic :: Testable m a => m a -> Property m
    -- the property that an action gives
    """  #298 (line in Coconut source)
    @_coconut_tco  #299 (line in Coconut source)
    def _coconut_lambda_3(env: _Env):  #299 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: forAll(x).run(env), Series.__lift__(m))  #299 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"_Env": lambda: _Env})  #300 (line in Coconut source)



    _coconut_where_found_0 = _coconut_lambda_3  #300 (line in Coconut source)


    return _coconut_tail_call_of(_always)(lambda env: (bind)(_coconut_where_found_0(env), ((lambda _coconut_obj: _coconut_obj.examples) if TYPE_CHECKING else _coconut.operator.attrgetter("examples"))), lambda env: (bind)(_coconut_where_found_0(env), ((lambda _coconut_obj: _coconut_obj.counterExamples) if TYPE_CHECKING else _coconut.operator.attrgetter("counterExamples"))))  #299 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadic)  #294 (line in Coconut source)


def _quantify(quantifier: _Quantifier, prop: T.Any) -> Property:  #303 (line in Coconut source)
    return Property(lambda env: _atomic(*test(prop).run(env._replace(quantifier=quantifier))[:2]))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quantify)  #303 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def forAll(prop: T.Any) -> Property:  #307 (line in Coconut source)
    """
    forAll :: Testable m a => a -> Property m
    -- true for every value of prop's parameters, which is also what a
    --  function means by itself, unless it's inside of exists
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(_quantify)(_ForAll(), prop)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #307 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def exists(prop: T.Any) -> Property:  #316 (line in Coconut source)
    """
    exists :: Testable m a => a -> Property m
    -- true for some values of prop's parameters, up to the depth
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(_quantify)(_Exists(), prop)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #316 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def existsUnique(prop: T.Any) -> Property:  #324 (line in Coconut source)
    """
    existsUnique :: Testable m a => a -> Property m
    -- true for exactly one value (or one combination of them)
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(_quantify)(_ExistsUnique(), prop)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(existsUnique)  #324 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def implies(cond: T.Any, prop: T.Any) -> Property:  #332 (line in Coconut source)
    """
    (==>) :: (Testable m c, Testable m a) => c -> a -> Property m
    -- true if cond is false, in which case it doesn't count as a test. If
    --  prop can only be worked out when cond is true, make it a function:
    --  (xs != []) ==> (() => min(xs) in xs)
    """  #338 (line in Coconut source)
    _coconut_where_then_0 = forAll(prop)  #343 (line in Coconut source)
    @_coconut_tco  #344 (line in Coconut source)
    def _coconut_lambda_4(env: _Env):  #344 (line in Coconut source)
        return _coconut_tail_call_of(once)(forAll(cond).run(env._replace(hook=None)).counterExamples)  #344 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"_Env": lambda: _Env})  #344 (line in Coconut source)



    _coconut_where_against_0 = _coconut_lambda_4  #344 (line in Coconut source)




    return _coconut_tail_call_of(_always)(  #339 (line in Coconut source)
        lambda env: ifte(_coconut_where_against_0(env), lambda found: (fmap)(lambda _: Vacuously(found), env.tested(BadTest())), _coconut_where_then_0.run(env).examples),  #340 (line in Coconut source)
        lambda env: ifte(_coconut_where_against_0(env), lambda _: (bind)(env.tested(BadTest()), (lambda _: _nothing_found)), _coconut_where_then_0.run(env).counterExamples))  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #332 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: T.Any, prop: T.Any) -> Property:  #350 (line in Coconut source)
    """
    (==>) :: (Testable m c, Testable m a) => c -> a -> Property m
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #350 (line in Coconut source)


def changeDepth(func: _coconut.typing.Callable[[Depth], Depth], prop: T.Any) -> Property:  #357 (line in Coconut source)
    """
    changeDepth :: Testable m a => (Depth -> Depth) -> a -> Property m
    -- prop, with its parameters' values up to another depth
    """  #361 (line in Coconut source)
    return Property(lambda env: _at_depth(func, test(prop).run(env)))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changeDepth)  #357 (line in Coconut source)


def _at_depth(func: _coconut.typing.Callable[[Depth], Depth], found: _PropertySeries) -> _PropertySeries:  #365 (line in Coconut source)
    if TYPE_CHECKING:  #366 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((changeDepth(func, prop), args)) for [prop, args] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #369 (line in Coconut source)
    else:  #366 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #366 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #366 (line in Coconut source)
            _coconut_match_check_11 = False  #366 (line in Coconut source)
            if TYPE_CHECKING:  #366 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_sentinel  #366 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #366 (line in Coconut source)
                prop = _coconut_sentinel  #366 (line in Coconut source)
                args = _coconut_sentinel  #366 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #369 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #366 (line in Coconut source)
            if _coconut_match_args_len == 1:  #366 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #366 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list) or _coconut.isinstance(_coconut_match_temp_69, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_69) == 2):  #366 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_69[0]  #366 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_69[1]  #366 (line in Coconut source)
                    if not _coconut_match_kwargs:  #366 (line in Coconut source)
                        _coconut_match_check_11 = True  #366 (line in Coconut source)
            if _coconut_match_check_11:  #366 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #366 (line in Coconut source)
                args = _coconut_match_set_name_args  #366 (line in Coconut source)
            if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_69, _coconut.str_like_types)):  #366 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'localDepth(func, found.closest) |> fmap$(def ((prop, args)) => (changeDepth(func, prop), args)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #366 (line in Coconut source)
            if _coconut_match_check_11 is False:  #366 (line in Coconut source)
                raise _coconut_FunctionMatchError('localDepth(func, found.closest) |> fmap$(def ((prop, args)) => (changeDepth(func, prop), args)),', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)
            return (changeDepth(func, prop), args)  #369 (line in Coconut source)

    return _PropertySeries(  #366 (line in Coconut source)
        localDepth(func, found.examples),  #367 (line in Coconut source)
        localDepth(func, found.counterExamples),  #368 (line in Coconut source)
        (fmap)(((lambda _coconut_lambda_arg_0: ([((changeDepth(func, prop), args)) for [prop, args] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5), localDepth(func, found.closest)))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_depth)  #365 (line in Coconut source)


if TYPE_CHECKING:  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    def changeDepth1(func: _coconut.typing.Callable[[Depth], Depth], prop: _coconut.typing.Callable[..., T.Any]) -> Property:  #373 (line in Coconut source)
        """
    changeDepth1 :: (Show a, Serial m a, Testable m b) => (Depth -> Depth) -> (a -> b) -> Property m
    -- a function, with only its first parameter's values up to another depth
    """  #373 (line in Coconut source)

        _coconut_match_to_0 = _param_types(prop)  #377 (line in Coconut source)
        _coconut_match_check_12 = False  #377 (line in Coconut source)
        if TYPE_CHECKING:  #377 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #377 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #377 (line in Coconut source)
            _coconut_where_tp_0 = _coconut_sentinel  #377 (line in Coconut source)
            _coconut_where_rest_0 = _coconut_sentinel  #377 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) >= 1):  #377 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_match_to_0[0]  #377 (line in Coconut source)
            _coconut_match_temp_70 = _coconut.list(_coconut_match_to_0)[1:]  #377 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_70  #377 (line in Coconut source)
            _coconut_match_check_12 = True  #377 (line in Coconut source)
        if _coconut_match_check_12:  #377 (line in Coconut source)
            _coconut_where_tp_0 = _coconut_match_set_name_tp  #377 (line in Coconut source)
            _coconut_where_rest_0 = _coconut_match_set_name_rest  #377 (line in Coconut source)
        if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)):  #377 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[tp] + rest = _param_types(prop)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #377 (line in Coconut source)
        if _coconut_match_check_12 is False:  #377 (line in Coconut source)
            raise _coconut_MatchError('[tp] + rest = _param_types(prop)', _coconut_match_to_0)  #377 (line in Coconut source)



# Running them:


        return over(localDepth(func, series(_coconut_where_tp_0)), lambda x: _of_function(prop, _coconut_where_rest_0, (x,)))  #379 (line in Coconut source)

else:  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    @_coconut_match_params('0 func, prop', {"func": '_coconut.typing.Callable[[Depth], Depth]', "prop": '_coconut.typing.Callable[..., T.Any]', "return": 'Property'})  #377 (line in Coconut source)
    def changeDepth1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)
        """
    changeDepth1 :: (Show a, Serial m a, Testable m b) => (Depth -> Depth) -> (a -> b) -> Property m
    -- a function, with only its first parameter's values up to another depth
    """  #373 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #373 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
        if not _coconut_match_check_13:  #379 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #379 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #379 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #379 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_71  #379 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_72  #379 (line in Coconut source)
                if not _coconut_match_kwargs:  #379 (line in Coconut source)
                    _coconut_match_check_13 = True  #379 (line in Coconut source)
            if _coconut_match_check_13:  #379 (line in Coconut source)
                func = _coconut_match_set_name_func  #379 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #379 (line in Coconut source)

                _coconut_match_to_0 = _param_types(prop)  #380 (line in Coconut source)
                _coconut_match_check_12 = False  #380 (line in Coconut source)
                if TYPE_CHECKING:  #380 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #380 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #380 (line in Coconut source)
                    _coconut_where_tp_0 = _coconut_sentinel  #380 (line in Coconut source)
                    _coconut_where_rest_0 = _coconut_sentinel  #380 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) >= 1):  #380 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_to_0[0]  #380 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut.list(_coconut_match_to_0)[1:]  #380 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_70  #380 (line in Coconut source)
                    _coconut_match_check_12 = True  #380 (line in Coconut source)
                if _coconut_match_check_12:  #380 (line in Coconut source)
                    _coconut_where_tp_0 = _coconut_match_set_name_tp  #380 (line in Coconut source)
                    _coconut_where_rest_0 = _coconut_match_set_name_rest  #380 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)):  #380 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[tp] + rest = _param_types(prop)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #380 (line in Coconut source)
                if _coconut_match_check_12 is False:  #380 (line in Coconut source)
                    raise _coconut_MatchError('[tp] + rest = _param_types(prop)', _coconut_match_to_0)  #380 (line in Coconut source)






                return _coconut_tail_call_of(over)(localDepth(func, series(_coconut_where_tp_0)), lambda x: _of_function(prop, _coconut_where_rest_0, (x,)))  #379 (line in Coconut source)


        if _coconut_match_check_13 is False:  #373 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def changeDepth1:', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)




@_coconut_tco  #380 (line in Coconut source)
def runProperty(depth: Depth, hook: _coconut.typing.Optional[(_coconut.typing.Callable[[TestQuality], T.Any])], prop: Property) -> T.Any:  #386 (line in Coconut source)
    """
    runProperty :: Monad m => Depth -> (TestQuality -> m ()) -> Property m -> m (Maybe PropertyFailure)
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(listToMaybe, observeManyT(1, runSeries(depth, prop.run(_Env(_ForAll(), hook)).counterExamples)))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProperty)  #386 (line in Coconut source)


def assertProperty(depth: Depth, prop: T.Any) -> None:  #393 (line in Coconut source)
    """
    assertProperty(depth, prop) raises an AssertionError with the
    counterexample if prop isn't true up to a depth, for tests that aren't
    run by a Haskell framework:

        def test_reverse():
            assertProperty(4, def (xs: T.List[bool]) => xs[::-1][::-1] == xs)
    """  #401 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(asIO(runProperty(depth, None, test(prop))))  #402 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #403 (line in Coconut source)
    if TYPE_CHECKING:  #403 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #403 (line in Coconut source)
        _coconut_match_set_name_failure = _coconut_sentinel  #403 (line in Coconut source)
        failure = _coconut_sentinel  #403 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #403 (line in Coconut source)
        _coconut_match_temp_73 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        if _coconut_match_temp_73 is not None:  #403 (line in Coconut source)
            _coconut_match_set_name_failure = _coconut_match_temp_73[0]  #403 (line in Coconut source)
            _coconut_case_match_check_0 = True  #403 (line in Coconut source)
    if _coconut_case_match_check_0:  #403 (line in Coconut source)
        failure = _coconut_match_set_name_failure  #403 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #403 (line in Coconut source)
        raise AssertionError(ppFailure(failure))  #404 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #405 (line in Coconut source)
        if TYPE_CHECKING:  #405 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #405 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #405 (line in Coconut source)
            _coconut_match_temp_74 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #405 (line in Coconut source)
            if _coconut_match_temp_74 is not None:  #405 (line in Coconut source)
                _coconut_case_match_check_0 = True  #405 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #405 (line in Coconut source)
            pass  #406 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #402 (line in Coconut source)
        if TYPE_CHECKING:  #402 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #402 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #402 (line in Coconut source)
                _coconut.match_already_handled()  #402 (line in Coconut source)
            else:  #402 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #402 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #402 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #393 (line in Coconut source)


__all__ = [  #409 (line in Coconut source)
    "TestQuality",  #410 (line in Coconut source)
    "PropertySuccess",  #411 (line in Coconut source)
    "PropertyFailure",  #412 (line in Coconut source)
    "ppFailure",  #413 (line in Coconut source)
    "Property",  #414 (line in Coconut source)
    "test",  #415 (line in Coconut source)
    "over",  #416 (line in Coconut source)
    "monadic",  #417 (line in Coconut source)
    "forAll",  #418 (line in Coconut source)
    "exists",  #419 (line in Coconut source)
    "existsUnique",  #420 (line in Coconut source)
    "implies",  #421 (line in Coconut source)
    "changeDepth",  #422 (line in Coconut source)
    "changeDepth1",  #423 (line in Coconut source)
    "runProperty",  #424 (line in Coconut source)
    "assertProperty", "_coconut_op_U3d_U3d_U3e",  #425 (line in Coconut source)
    "Argument",  #427 (line in Coconut source)
    "Reason",  #428 (line in Coconut source)
    "GoodTest",  #429 (line in Coconut source)
    "BadTest",  #430 (line in Coconut source)
    "Exist",  #431 (line in Coconut source)
    "ExistUnique",  #432 (line in Coconut source)
    "PropertyTrue",  #433 (line in Coconut source)
    "Vacuously",  #434 (line in Coconut source)
    "NotExist",  #435 (line in Coconut source)
    "AtLeastTwo",  #436 (line in Coconut source)
    "CounterExample",  #437 (line in Coconut source)
    "PropertyFalse"]  #438 (line in Coconut source)
