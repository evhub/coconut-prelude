#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5021e74f

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
from prelude.Text.PrettyPrint import Doc  #24 (line in Coconut source)
from prelude.Text.PrettyPrint import hsep  #24 (line in Coconut source)
from prelude.Text.PrettyPrint import nest  #24 (line in Coconut source)
from prelude.Text.PrettyPrint import render  #24 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #24 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U24_U2b_U24  #24 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U3c_U2b_U3e  #24 (line in Coconut source)
from prelude.Text.PrettyPrint import empty as _blank  #24 (line in Coconut source)


#: type Argument = String
if TYPE_CHECKING:  #37 (line in Coconut source)
    Argument = _coconut.TypeAliasType("Argument", 'str')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    Argument = _coconut_type_alias('Argument', 'str', _coconut.globals())  #37 (line in Coconut source)

#: type Reason = String
if TYPE_CHECKING:  #39 (line in Coconut source)
    Reason = _coconut.TypeAliasType("Reason", 'str')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    Reason = _coconut_type_alias('Reason', 'str', _coconut.globals())  #39 (line in Coconut source)



class _coconut_union_TestQuality(_coconut.union_base):  #42 (line in Coconut source)
    """
    data TestQuality = GoodTest | BadTest
    -- whether a test met the condition of its (==>)
    """  #46 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    if TYPE_CHECKING:  #42 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GoodTest], _coconut.typing.Type[BadTest]], ...]]'  #42 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TestQuality]]'  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        _coconut_union_variants = ('GoodTest', 'BadTest')  #42 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TestQuality'))(_coconut_union_TestQuality)  #42 (line in Coconut source)
class GoodTest(_coconut_union_TestQuality, _coconut.collections.namedtuple("GoodTest", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class BadTest(_coconut_union_TestQuality, _coconut.collections.namedtuple("BadTest", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)



if TYPE_CHECKING:  #42 (line in Coconut source)
    TestQuality = GoodTest | BadTest  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _coconut_union_TestQuality.__union_variants__ = (GoodTest, BadTest)  #42 (line in Coconut source)
    _coconut_union_TestQuality.__union__ = _coconut_union_TestQuality  #42 (line in Coconut source)
    TestQuality = _coconut_union_TestQuality  #42 (line in Coconut source)

class _coconut_union_PropertySuccess(_coconut.union_base):  #51 (line in Coconut source)
    """
    data PropertySuccess
      = Exist [Argument] PropertySuccess
      | ExistUnique [Argument] PropertySuccess
      | PropertyTrue (Maybe Reason)
      | Vacuously PropertyFailure
    """  #58 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    if TYPE_CHECKING:  #51 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Exist], _coconut.typing.Type[ExistUnique], _coconut.typing.Type[PropertyTrue], _coconut.typing.Type[Vacuously]], ...]]'  #51 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PropertySuccess]]'  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        _coconut_union_variants = ('Exist', 'ExistUnique', 'PropertyTrue', 'Vacuously')  #51 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PropertySuccess'))(_coconut_union_PropertySuccess)  #51 (line in Coconut source)
class Exist(_coconut_union_PropertySuccess, _coconut.typing.NamedTuple("Exist", [("arguments", 'T.List[Argument]'), ("because", 'PropertySuccess')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('arguments', 'because')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        arguments: T.List[Argument]  #59 (line in Coconut source)
        because: PropertySuccess  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arguments, because,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arguments', 'because'))  #59 (line in Coconut source)
class ExistUnique(_coconut_union_PropertySuccess, _coconut.typing.NamedTuple("ExistUnique", [("arguments", 'T.List[Argument]'), ("because", 'PropertySuccess')]), _coconut.union_variant):  #60 (line in Coconut source)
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
        because: PropertySuccess  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arguments, because,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arguments', 'because'))  #60 (line in Coconut source)
class PropertyTrue(_coconut_union_PropertySuccess, _coconut.typing.NamedTuple("PropertyTrue", [("reason", 'Maybe[Reason]')]), _coconut.union_variant):  #61 (line in Coconut source)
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
class Vacuously(_coconut_union_PropertySuccess, _coconut.typing.NamedTuple("Vacuously", [("failure", 'PropertyFailure')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('failure',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        failure: PropertyFailure  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failure,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failure',))  #62 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    PropertySuccess = Exist | ExistUnique | PropertyTrue | Vacuously  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _coconut_union_PropertySuccess.__union_variants__ = (Exist, ExistUnique, PropertyTrue, Vacuously)  #51 (line in Coconut source)
    _coconut_union_PropertySuccess.__union__ = _coconut_union_PropertySuccess  #51 (line in Coconut source)
    PropertySuccess = _coconut_union_PropertySuccess  #51 (line in Coconut source)

class _coconut_union_PropertyFailure(_coconut.union_base):  #65 (line in Coconut source)
    """
    data PropertyFailure
      = NotExist
      | AtLeastTwo [Argument] PropertySuccess [Argument] PropertySuccess
      | CounterExample [Argument] PropertyFailure
      | PropertyFalse (Maybe Reason)
    """  #72 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NotExist], _coconut.typing.Type[AtLeastTwo], _coconut.typing.Type[CounterExample], _coconut.typing.Type[PropertyFalse]], ...]]'  #65 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PropertyFailure]]'  #65 (line in Coconut source)
    else:  #65 (line in Coconut source)
        _coconut_union_variants = ('NotExist', 'AtLeastTwo', 'CounterExample', 'PropertyFalse')  #65 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PropertyFailure'))(_coconut_union_PropertyFailure)  #65 (line in Coconut source)
class NotExist(_coconut_union_PropertyFailure, _coconut.collections.namedtuple("NotExist", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

class AtLeastTwo(_coconut_union_PropertyFailure, _coconut.typing.NamedTuple("AtLeastTwo", [("first", 'T.List[Argument]'), ("because1", 'PropertySuccess'), ("second", 'T.List[Argument]'), ("because2", 'PropertySuccess')]), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('first', 'because1', 'second', 'because2')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        first: T.List[Argument]  #74 (line in Coconut source)
        because1: PropertySuccess  #74 (line in Coconut source)
        second: T.List[Argument]  #74 (line in Coconut source)
        because2: PropertySuccess  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, because1, second, because2,) = _coconut.data_field_getters(4)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'because1', 'second', 'because2'))  #74 (line in Coconut source)
class CounterExample(_coconut_union_PropertyFailure, _coconut.typing.NamedTuple("CounterExample", [("arguments", 'T.List[Argument]'), ("because", 'PropertyFailure')]), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('arguments', 'because')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        arguments: T.List[Argument]  #80 (line in Coconut source)
        because: PropertyFailure  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arguments, because,) = _coconut.data_field_getters(2)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arguments', 'because'))  #80 (line in Coconut source)
class PropertyFalse(_coconut_union_PropertyFailure, _coconut.typing.NamedTuple("PropertyFalse", [("reason", 'Maybe[Reason]')]), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('reason',)  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        reason: Maybe[Reason]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #81 (line in Coconut source)


# Showing them:




if TYPE_CHECKING:  #65 (line in Coconut source)
    PropertyFailure = NotExist | AtLeastTwo | CounterExample | PropertyFalse  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    _coconut_union_PropertyFailure.__union_variants__ = (NotExist, AtLeastTwo, CounterExample, PropertyFalse)  #65 (line in Coconut source)
    _coconut_union_PropertyFailure.__union__ = _coconut_union_PropertyFailure  #65 (line in Coconut source)
    PropertyFailure = _coconut_union_PropertyFailure  #65 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def _coconut_op_U3c_U2f_U3e(above: Doc, below: Doc) -> Doc:  #90 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U24_U2b_U24))(above, nest(2, below))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2f_U3e)  #90 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _plural(xs: _coconut.typing.Sequence[T.Any], one: str, more: str) -> Doc:  #94 (line in Coconut source)
    return _coconut_tail_call_of(text)(more if len(xs) > 1 else one)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #94 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _arguments(args: T.List[Argument]) -> Doc:  #98 (line in Coconut source)
    return _coconut_tail_call_of(hsep)([text(arg) for arg in args])  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arguments)  #98 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _exists(args: T.List[Argument], unique: str, because: T.Any) -> Doc:  #102 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2f_U3e))((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(text("there"), _plural(args, "exists", "exist")), (text(unique) if unique else _blank)), (  #103 (line in Coconut source)
        _arguments(args))),  #104 (line in Coconut source)
        text("such that")), _pretty(because))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exists)  #102 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _example(args: T.List[Argument], because: PropertySuccess) -> Doc:  #108 (line in Coconut source)
    return _coconut_tail_call_of(nest)(2, (_coconut_op_U3c_U2f_U3e)((_coconut_op_U3c_U2b_U3e)(text("for"), _arguments(args)), _pretty(because)))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_example)  #108 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def _pretty(result: _coconut.typing.Union[PropertySuccess, PropertyFailure]) -> Doc:  #112 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #112 (line in Coconut source)
            if _coconut.isinstance(result, PropertyTrue) or _coconut.isinstance(result, PropertyFalse) or _coconut.isinstance(result, Exist) or _coconut.isinstance(result, CounterExample) or _coconut.isinstance(result, ExistUnique) or _coconut.isinstance(result, Vacuously) or _coconut.isinstance(result, NotExist) or _coconut.isinstance(result, AtLeastTwo):  #112 (line in Coconut source)
                pass  #112 (line in Coconut source)
            else:  #112 (line in Coconut source)
                _coconut.match_must_be_total(result)  #112 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        if (_coconut.isinstance(result, PropertyTrue) and _coconut.isinstance(result.reason, Just) or _coconut.isinstance(result, PropertyFalse) and _coconut.isinstance(result.reason, Just)) and _coconut.bool():  #114 (line in Coconut source)
            reason = _coconut_sentinel  #114 (line in Coconut source)
            return text(reason)  #114 (line in Coconut source)
        if _coconut.isinstance(result, PropertyTrue):  #115 (line in Coconut source)
            return text("condition is true")  #115 (line in Coconut source)
        if _coconut.isinstance(result, PropertyFalse):  #116 (line in Coconut source)
            return text("condition is false")  #116 (line in Coconut source)
        if (_coconut.isinstance(result, Exist) or _coconut.isinstance(result, CounterExample)):  #118 (line in Coconut source)
            _coconut_case_args_0 = _coconut_case_because_0 = _coconut_sentinel  #117 (line in Coconut source)
            return _exists(_coconut_case_args_0, "", _coconut_case_because_0)  #119 (line in Coconut source)
        if _coconut.isinstance(result, ExistUnique):  #120 (line in Coconut source)
            _coconut_case_args_1 = result.arguments  #120 (line in Coconut source)
            _coconut_case_because_1 = result.because  #120 (line in Coconut source)
            return _exists(_coconut_case_args_1, "unique", _coconut_case_because_1)  #120 (line in Coconut source)
        if _coconut.isinstance(result, Vacuously):  #121 (line in Coconut source)
            failure = result.failure  #121 (line in Coconut source)
            return (_coconut_op_U3c_U2f_U3e)(text("property is vacuously true because"), _pretty(  #121 (line in Coconut source)
                failure))  #122 (line in Coconut source)
        if _coconut.isinstance(result, NotExist):  #124 (line in Coconut source)
            return text("argument does not exist")  #124 (line in Coconut source)
        if _coconut.isinstance(result, AtLeastTwo):  #125 (line in Coconut source)
            args1 = result.first  #125 (line in Coconut source)
            because1 = result.because1  #125 (line in Coconut source)
            args2 = result.second  #125 (line in Coconut source)
            because2 = result.because2  #125 (line in Coconut source)
            return (_coconut_op_U24_U2b_U24)((_coconut_op_U24_U2b_U24)(((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(text("there are at least two"),  #126 (line in Coconut source)
                (text("sets of") if len(args1) > 1 else _blank)),  #127 (line in Coconut source)
                text("arguments satisfying the property:"))),  #128 (line in Coconut source)
                _example(args1, because1)), _example(args2, because2))  #129 (line in Coconut source)


        raise _coconut.NotImplementedError  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": '_coconut.typing.Union[PropertySuccess, PropertyFailure]', "return": 'Doc'})  #113 (line in Coconut source)
    def _pretty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                _coconut_match_check_0 = False  #114 (line in Coconut source)
                if not _coconut_match_check_0:  #114 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, PropertyTrue):  #114 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is PropertyTrue and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, PropertyTrue, 'PropertyTrue', 1)  #114 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #114 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #114 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, Just):  #114 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #114 (line in Coconut source)
                                    _coconut_match_set_name_reason = _coconut_match_temp_3[0]  #114 (line in Coconut source)
                                    _coconut_match_check_0 = True  #114 (line in Coconut source)
                    if _coconut_match_check_0:  #114 (line in Coconut source)
                        reason = _coconut_match_set_name_reason  #114 (line in Coconut source)

                if not _coconut_match_check_0:  #114 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_0  #114 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, PropertyFalse):  #114 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PropertyFalse and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, PropertyFalse, 'PropertyFalse', 1)  #114 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #114 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #114 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, Just):  #114 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #114 (line in Coconut source)
                                    _coconut_match_set_name_reason = _coconut_match_temp_7[0]  #114 (line in Coconut source)
                                    _coconut_match_check_0 = True  #114 (line in Coconut source)
                    if _coconut_match_check_0:  #114 (line in Coconut source)
                        reason = _coconut_match_set_name_reason  #114 (line in Coconut source)


            if _coconut_match_check_0:  #114 (line in Coconut source)

                return _coconut_tail_call_of(text)(reason)  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, PropertyTrue):  #115 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is PropertyTrue and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, PropertyTrue, 'PropertyTrue', 1)  #115 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)

                return _coconut_tail_call_of(text)("condition is true")  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, PropertyFalse):  #116 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is PropertyFalse and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, PropertyFalse, 'PropertyFalse', 1)  #116 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)

                return _coconut_tail_call_of(text)("condition is false")  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                _coconut_match_check_0 = False  #117 (line in Coconut source)
                if not _coconut_match_check_0:  #117 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Exist):  #117 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Exist and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, Exist, 'Exist', 2)  #117 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #117 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_13[0]  #117 (line in Coconut source)
                            _coconut_match_set_name_because = _coconut_match_temp_13[1]  #117 (line in Coconut source)
                            _coconut_match_check_0 = True  #117 (line in Coconut source)
                    if _coconut_match_check_0:  #117 (line in Coconut source)
                        args = _coconut_match_set_name_args  #117 (line in Coconut source)
                        because = _coconut_match_set_name_because  #117 (line in Coconut source)

                if not _coconut_match_check_0:  #117 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12  #117 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, CounterExample):  #117 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is CounterExample and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, CounterExample, 'CounterExample', 2)  #117 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #117 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_15[0]  #117 (line in Coconut source)
                            _coconut_match_set_name_because = _coconut_match_temp_15[1]  #117 (line in Coconut source)
                            _coconut_match_check_0 = True  #117 (line in Coconut source)
                    if _coconut_match_check_0:  #117 (line in Coconut source)
                        args = _coconut_match_set_name_args  #117 (line in Coconut source)
                        because = _coconut_match_set_name_because  #117 (line in Coconut source)


            if _coconut_match_check_0:  #117 (line in Coconut source)

                return _coconut_tail_call_of(_exists)(args, "", because)  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, ExistUnique):  #120 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is ExistUnique and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, ExistUnique, 'ExistUnique', 2)  #120 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_17[0]  #120 (line in Coconut source)
                        _coconut_match_set_name_because = _coconut_match_temp_17[1]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                args = _coconut_match_set_name_args  #120 (line in Coconut source)
                because = _coconut_match_set_name_because  #120 (line in Coconut source)

                return _coconut_tail_call_of(_exists)(args, "unique", because)  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Vacuously):  #121 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Vacuously and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Vacuously, 'Vacuously', 1)  #121 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_failure = _coconut_match_temp_19[0]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #121 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U2f_U3e))(text("property is vacuously true because"), _pretty(  #121 (line in Coconut source)
                    failure))  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, NotExist):  #124 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is NotExist and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, NotExist, 'NotExist', 0)  #124 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)

                return _coconut_tail_call_of(text)("argument does not exist")  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, AtLeastTwo):  #125 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is AtLeastTwo and _coconut.len(_coconut_match_temp_22) == 4 else _coconut_match_data_fields(_coconut_match_temp_22, AtLeastTwo, 'AtLeastTwo', 4)  #125 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_args1 = _coconut_match_temp_23[0]  #125 (line in Coconut source)
                        _coconut_match_set_name_because1 = _coconut_match_temp_23[1]  #125 (line in Coconut source)
                        _coconut_match_set_name_args2 = _coconut_match_temp_23[2]  #125 (line in Coconut source)
                        _coconut_match_set_name_because2 = _coconut_match_temp_23[3]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                args1 = _coconut_match_set_name_args1  #125 (line in Coconut source)
                because1 = _coconut_match_set_name_because1  #125 (line in Coconut source)
                args2 = _coconut_match_set_name_args2  #125 (line in Coconut source)
                because2 = _coconut_match_set_name_because2  #125 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U24_U2b_U24))((_coconut_op_U24_U2b_U24)(((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(text("there are at least two"),  #126 (line in Coconut source)
                    (text("sets of") if len(args1) > 1 else _blank)),  #127 (line in Coconut source)
                    text("arguments satisfying the property:"))),  #128 (line in Coconut source)
                    _example(args1, because1)), _example(args2, because2))  #129 (line in Coconut source)



        if _coconut_match_check_0 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pretty:', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




@_coconut_tco  #132 (line in Coconut source)
def ppFailure(failure: PropertyFailure) -> str:  #132 (line in Coconut source)
    """
    ppFailure :: PropertyFailure -> String
    -- there exists 0 such that
    --    condition is false
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(render)(_pretty(failure))  #138 (line in Coconut source)


# Properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppFailure)  #132 (line in Coconut source)


class _PropertySeries(_coconut.typing.NamedTuple("_PropertySeries", [("examples", 'Series[PropertySuccess]'), ("counterExamples", 'Series[PropertyFailure]'), ("closest", 'Series[(_coconut.typing.Tuple[T.Any, T.List[Argument]])]')])):  #144 (line in Coconut source)
    """What there is to find: why it's true, why it's false, and the innermost properties with the arguments before them."""  #149 (line in Coconut source)


    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('examples', 'counterExamples', 'closest')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        examples: Series[PropertySuccess]  #144 (line in Coconut source)
        counterExamples: Series[PropertyFailure]  #144 (line in Coconut source)
        closest: Series[(_coconut.typing.Tuple[T.Any, T.List[Argument]])]  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (examples, counterExamples, closest,) = _coconut.data_field_getters(3)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('examples', 'counterExamples', 'closest'))  #144 (line in Coconut source)

class _coconut_union__Quantifier(_coconut.union_base):  #152 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    if TYPE_CHECKING:  #152 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_ForAll], _coconut.typing.Type[_Exists], _coconut.typing.Type[_ExistsUnique]], ...]]'  #152 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Quantifier]]'  #152 (line in Coconut source)
    else:  #152 (line in Coconut source)
        _coconut_union_variants = ('_ForAll', '_Exists', '_ExistsUnique')  #152 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Quantifier'))(_coconut_union__Quantifier)  #152 (line in Coconut source)
class _ForAll(_coconut_union__Quantifier, _coconut.collections.namedtuple("_ForAll", ()), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ()  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)

class _Exists(_coconut_union__Quantifier, _coconut.collections.namedtuple("_Exists", ()), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ()  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)

class _ExistsUnique(_coconut_union__Quantifier, _coconut.collections.namedtuple("_ExistsUnique", ()), _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ()  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)



if TYPE_CHECKING:  #152 (line in Coconut source)
    _Quantifier = _ForAll | _Exists | _ExistsUnique  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    _coconut_union__Quantifier.__union_variants__ = (_ForAll, _Exists, _ExistsUnique)  #152 (line in Coconut source)
    _coconut_union__Quantifier.__union__ = _coconut_union__Quantifier  #152 (line in Coconut source)
    _Quantifier = _coconut_union__Quantifier  #152 (line in Coconut source)

class _Env(_coconut.typing.NamedTuple("_Env", [("quantifier", '_Quantifier'), ("hook", '_coconut.typing.Optional[(_coconut.typing.Callable[[TestQuality], T.Any])]')])):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('quantifier', 'hook')  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        quantifier: _Quantifier  #158 (line in Coconut source)
        hook: _coconut.typing.Optional[(_coconut.typing.Callable[[TestQuality], T.Any])]  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (quantifier, hook,) = _coconut.data_field_getters(2)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)

    @_coconut_tco  #159 (line in Coconut source)
    def tested(self, quality: TestQuality) -> Series[T.Any]:  #159 (line in Coconut source)
        """Tells the hook about a test, as part of the search."""  #160 (line in Coconut source)
        if self.hook is None:  #161 (line in Coconut source)
            return _coconut_tail_call_of(pure_)(())  #161 (line in Coconut source)
        return _coconut_tail_call_of(Series.__lift__)(self.hook(quality))  #161 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('quantifier', 'hook'))  #161 (line in Coconut source)

class Property(_coconut.typing.NamedTuple("Property", [("run", '_coconut.typing.Callable[[_Env], _PropertySeries]')])):  #164 (line in Coconut source)
    """
    newtype Property m
    -- a testable property, from forAll, exists, existsUnique, over, (==>),
    --  or just a function that returns a bool
    """  #169 (line in Coconut source)

    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('run',)  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        run: _coconut.typing.Callable[[_Env], _PropertySeries]  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)

    def __repr__(self) -> str:  #171 (line in Coconut source)
        return "<Property>"  #171 (line in Coconut source)


    @_coconut_tco  #173 (line in Coconut source)
    def __evaluateExample__(self, _: T.Any) -> IO[T.Any]:  #173 (line in Coconut source)
        """What Hspec does with one: check it up to depth 5 (as hspec-smallcheck does)."""  #174 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: assertProperty(5, self))  #175 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #175 (line in Coconut source)

def _atomic(examples: Series, counter_examples: Series) -> _PropertySeries:  #178 (line in Coconut source)
    _coconut_where_prop_0 = _PropertySeries(  #180 (line in Coconut source)
        examples,  #181 (line in Coconut source)
        counter_examples,  #182 (line in Coconut source)
        pure_((Property(lambda _: _atomic(examples, counter_examples)), [])))  #183 (line in Coconut source)


    return _coconut_where_prop_0  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atomic)  #178 (line in Coconut source)


def _always(examples: _coconut.typing.Callable[[_Env], Series], counter_examples: _coconut.typing.Callable[[_Env], Series]) -> Property:  #187 (line in Coconut source)
    return Property(lambda env: _atomic(examples(env), counter_examples(env)))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_always)  #187 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _decided(ok: bool, reason: Maybe[Reason]=nothing) -> Property:  #191 (line in Coconut source)
    """A property that's just true or false, perhaps with a reason."""  #192 (line in Coconut source)
    return _coconut_tail_call_of(_always)(  #193 (line in Coconut source)
        lambda env: (bind)(env.tested(GoodTest()),  #194 (line in Coconut source)
            (lambda _: pure_(PropertyTrue(reason)) if ok else _nothing_found)),  #195 (line in Coconut source)
        lambda env: (bind)(env.tested(GoodTest()),  #197 (line in Coconut source)
            (lambda _: _nothing_found if ok else pure_(PropertyFalse(reason)))))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decided)  #191 (line in Coconut source)


_nothing_found: Series[T.Any] = Series.__empty__()  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _called(func: _coconut.typing.Callable[..., T.Any], *args: T.Any) -> Property:  #206 (line in Coconut source)
    """func's result as a property, which is false if it raises."""  #207 (line in Coconut source)
    try:  #208 (line in Coconut source)
        result = func(*args)  #209 (line in Coconut source)
    except Exception as err:  #210 (line in Coconut source)
        return _coconut_tail_call_of(_decided)(  #211 (line in Coconut source)
            False,  #212 (line in Coconut source)
            Just(": ".join((part for part in (type(err).__name__, str(err)) if part))))  #213 (line in Coconut source)
    return _coconut_tail_call_of(test)(result)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_called)  #206 (line in Coconut source)


def _later(thunk: _coconut.typing.Callable[[], Property]) -> Property:  #218 (line in Coconut source)
    """A property that's only made once something looks for what it finds."""  #219 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #220 (line in Coconut source)
        if TYPE_CHECKING:  #220 (line in Coconut source)
            env = find = _coconut.typing.cast(_coconut.typing.Any, None)  #220 (line in Coconut source)
        else:  #220 (line in Coconut source)
            try: env = _coconut_lambda_locals_0['env'] if 'env' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #220 (line in Coconut source)
            except _coconut.NameError: pass  #220 (line in Coconut source)
            try: find = _coconut_lambda_locals_0['find'] if 'find' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #220 (line in Coconut source)
            except _coconut.NameError: pass  #220 (line in Coconut source)
        @_coconut_tco  #220 (line in Coconut source)
        def _coconut_lambda_0(d: Depth):  #221 (line in Coconut source)
            return _coconut_tail_call_of(runSeries)(d, find(thunk().run(env)))  #221 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #220 (line in Coconut source)
            lambda: {"Depth": lambda: Depth})  #221 (line in Coconut source)



        return _coconut_lambda_0  #224 (line in Coconut source)
    return Property(lambda env: _PropertySeries(*(  #220 (line in Coconut source)
        Series(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: env, lambda: find, ))))  #221 (line in Coconut source)
        for find in (((lambda _coconut_obj: _coconut_obj.examples) if TYPE_CHECKING else _coconut.operator.attrgetter("examples")), ((lambda _coconut_obj: _coconut_obj.counterExamples) if TYPE_CHECKING else _coconut.operator.attrgetter("counterExamples")), ((lambda _coconut_obj: _coconut_obj.closest) if TYPE_CHECKING else _coconut.operator.attrgetter("closest"))))))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later)  #218 (line in Coconut source)


if TYPE_CHECKING:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    def test(prop: T.Any) -> Property:  #226 (line in Coconut source)
        """
    test :: Testable m a => a -> Property m
    -- a Property from a bool, a Property, None (True, so that a function can
    --  just assert things), an Either (which has a reason for being true, on
    --  the Right, or false), an IO action with any of those, or a function
    --  whose parameters are annotated with their types; a function or an
    --  action that raises is false
    """  #226 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        if _coconut.isinstance(prop, Property):  #236 (line in Coconut source)
            _coconut_case_prop_0 = prop  #236 (line in Coconut source)
            return _coconut_case_prop_0  #236 (line in Coconut source)
        _coconut_case_prop_1 = prop  #237 (line in Coconut source)
        if _coconut_case_prop_1 is None or (isinstance)(_coconut_case_prop_1, bool):  #237 (line in Coconut source)
            return _decided(_coconut_case_prop_1 is not False)  #237 (line in Coconut source)
        if _coconut.isinstance(prop, Left):  #238 (line in Coconut source)
            _coconut_case_reason_0 = _coconut.fields_of(Left)(prop)[0]  #238 (line in Coconut source)
            return _decided(False, Just(_coconut_case_reason_0))  #238 (line in Coconut source)
        if _coconut.isinstance(prop, Right):  #239 (line in Coconut source)
            _coconut_case_reason_1 = _coconut.fields_of(Right)(prop)[0]  #239 (line in Coconut source)
            return _decided(True, Just(_coconut_case_reason_1))  #239 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #240 (line in Coconut source)
        if _coconut.is_instance(prop, _coconut_case_instance_0):  #240 (line in Coconut source)
            _coconut_case_prop_2 = prop  #240 (line in Coconut source)
            return monadic(IO(lambda: _called(lambda: unIO(_coconut_case_prop_2))))  #240 (line in Coconut source)
        _coconut_case_prop_3 = prop  #241 (line in Coconut source)
        if callable(_coconut_case_prop_3):  #241 (line in Coconut source)
            return _of_function(_coconut_case_prop_3, _param_types(_coconut_case_prop_3), ())  #241 (line in Coconut source)
        raise TypeError("not a testable property: " + repr(prop))  #243 (line in Coconut source)


else:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    @_coconut_match_params('0 prop', {"prop": 'T.Any', "return": 'Property'})  #234 (line in Coconut source)
    def test(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
        """
    test :: Testable m a => a -> Property m
    -- a Property from a bool, a Property, None (True, so that a function can
    --  just assert things), an Either (which has a reason for being true, on
    --  the Right, or false), an IO action with any of those, or a function
    --  whose parameters are annotated with their types; a function or an
    --  action that raises is false
    """  #226 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #226 (line in Coconut source)
        if not _coconut_match_check_1:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("prop" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prop")  #236 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, Property):  #236 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_24  #236 (line in Coconut source)
                    if not _coconut_match_kwargs:  #236 (line in Coconut source)
                        _coconut_match_check_1 = True  #236 (line in Coconut source)
            if _coconut_match_check_1:  #236 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #236 (line in Coconut source)

                return prop  #236 (line in Coconut source)

        if not _coconut_match_check_1:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("prop" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prop")  #237 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_25  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_1 = True  #237 (line in Coconut source)
            if _coconut_match_check_1:  #237 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #237 (line in Coconut source)
                if prop is None or (isinstance)(prop, bool):  #237 (line in Coconut source)

                    return _coconut_tail_call_of(_decided)(prop is not False)  #237 (line in Coconut source)
                else:  #237 (line in Coconut source)
                    _coconut_match_check_1 = False  #237 (line in Coconut source)

        if not _coconut_match_check_1:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #238 (line in Coconut source)
            if _coconut_match_args_len == 1:  #238 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Left):  #238 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Left, 'Left', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #238 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_27[0]  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_1 = True  #238 (line in Coconut source)
            if _coconut_match_check_1:  #238 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #238 (line in Coconut source)

                return _coconut_tail_call_of(_decided)(False, Just(reason))  #238 (line in Coconut source)

        if not _coconut_match_check_1:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Right):  #239 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Right, 'Right', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #239 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_29[0]  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_1 = True  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #239 (line in Coconut source)

                return _coconut_tail_call_of(_decided)(True, Just(reason))  #239 (line in Coconut source)

        if not _coconut_match_check_1:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("prop" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prop")  #240 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, IO):  #240 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_30  #240 (line in Coconut source)
                    if not _coconut_match_kwargs:  #240 (line in Coconut source)
                        _coconut_match_check_1 = True  #240 (line in Coconut source)
            if _coconut_match_check_1:  #240 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #240 (line in Coconut source)

                return _coconut_tail_call_of(monadic)(IO(lambda: _called(lambda: unIO(prop))))  #240 (line in Coconut source)

        if not _coconut_match_check_1:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("prop" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prop")  #241 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_31  #241 (line in Coconut source)
                if not _coconut_match_kwargs:  #241 (line in Coconut source)
                    _coconut_match_check_1 = True  #241 (line in Coconut source)
            if _coconut_match_check_1:  #241 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #241 (line in Coconut source)
                if callable(prop):  #241 (line in Coconut source)

                    return _coconut_tail_call_of(_of_function)(prop, _param_types(prop), ())  #241 (line in Coconut source)
                else:  #241 (line in Coconut source)
                    _coconut_match_check_1 = False  #241 (line in Coconut source)

        if not _coconut_match_check_1:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("prop" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prop")  #242 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_32  #242 (line in Coconut source)
                if not _coconut_match_kwargs:  #242 (line in Coconut source)
                    _coconut_match_check_1 = True  #242 (line in Coconut source)
            if _coconut_match_check_1:  #242 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #242 (line in Coconut source)

                raise TypeError("not a testable property: " + repr(prop))  #243 (line in Coconut source)



        if _coconut_match_check_1 is False:  #226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def test:', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)




if TYPE_CHECKING:  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    def _of_function(func: _coconut.typing.Callable[..., T.Any], types: T.List[T.Any], args: T.Tuple[T.Any, ...]) -> Property:  #246 (line in Coconut source)
        """A function as a property, given the types of its parameters after args."""  #246 (line in Coconut source)

        if _coconut.isinstance(types, _coconut.abc.Sequence) and _coconut.len(types) == 0:  #253 (line in Coconut source)
            return _later(lambda: _called(func, *args))  #253 (line in Coconut source)
        if _coconut.isinstance(types, _coconut.abc.Sequence) and _coconut.len(types) >= 1:  #254 (line in Coconut source)
            tp = types[0]  # pyright: ignore[reportGeneralTypeIssues]  #254 (line in Coconut source)
            rest = _coconut.list(types)[1:]  #254 (line in Coconut source)
            return over(  #254 (line in Coconut source)
                series(tp), lambda x: _of_function(func, rest, (*args, x)))  #255 (line in Coconut source)


        raise _coconut.NotImplementedError  #246 (line in Coconut source)
else:  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    @_coconut_match_params('2 func, types, args', {"func": '_coconut.typing.Callable[..., T.Any]', "types": 'T.List[T.Any]', "args": 'T.Tuple[T.Any, ...]', "return": 'Property'})  #247 (line in Coconut source)
    def _of_function(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)
        """A function as a property, given the types of its parameters after args."""  #246 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #246 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #246 (line in Coconut source)
        if not _coconut_match_check_2:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #253 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #253 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #253 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #253 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 0):  #253 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_34  #253 (line in Coconut source)
                    if not _coconut_match_kwargs:  #253 (line in Coconut source)
                        _coconut_match_check_2 = True  #253 (line in Coconut source)
            if _coconut_match_check_2:  #253 (line in Coconut source)
                func = _coconut_match_set_name_func  #253 (line in Coconut source)
                args = _coconut_match_set_name_args  #253 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #253 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _of_function:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #253 (line in Coconut source)

                return _coconut_tail_call_of(_later)(lambda: _called(func, *args))  #253 (line in Coconut source)

        if not _coconut_match_check_2:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #254 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #254 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #254 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) >= 1):  #254 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_35[0]  #254 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_36  #254 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut.list(_coconut_match_temp_35)[1:]  #254 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_37  #254 (line in Coconut source)
                    if not _coconut_match_kwargs:  #254 (line in Coconut source)
                        _coconut_match_check_2 = True  #254 (line in Coconut source)
            if _coconut_match_check_2:  #254 (line in Coconut source)
                func = _coconut_match_set_name_func  #254 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #254 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #254 (line in Coconut source)
                args = _coconut_match_set_name_args  #254 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #254 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _of_function:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #254 (line in Coconut source)

                return _coconut_tail_call_of(over)(  #254 (line in Coconut source)
                    series(tp), lambda x: _of_function(func, rest, (*args, x)))  #255 (line in Coconut source)



        if _coconut_match_check_2 is False:  #246 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _of_function:', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #259 (line in Coconut source)

def over(s: Series[_coconut_typevar_A_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> Property:  #259 (line in Coconut source)
    """
    over :: (Show a, Testable m b) => Series m a -> (a -> b) -> Property m
    -- a property of the values of a series, instead of those of the
    --  parameter's type
    """  #264 (line in Coconut source)
    return Property(  #265 (line in Coconut source)
        lambda env: _quantified(  #266 (line in Coconut source)
            env.quantifier, env, asSeries(s), lambda x: _called(func, x).run(env)))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over)  #259 (line in Coconut source)


if TYPE_CHECKING:  #272 (line in Coconut source)
    _Tested = _coconut.TypeAliasType("_Tested", '_coconut.typing.Callable[[T.Any], _PropertySeries]')  # type: _coconut.typing.TypeAlias  #272 (line in Coconut source)
else:  #272 (line in Coconut source)
    _Tested = _coconut_type_alias('_Tested', '_coconut.typing.Callable[[T.Any], _PropertySeries]', _coconut.globals())  #272 (line in Coconut source)



@_coconut_tco  #275 (line in Coconut source)
def _closest(s: Series, tested: _Tested) -> Series:  #275 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #276 (line in Coconut source)
        if TYPE_CHECKING:  #276 (line in Coconut source)
            x = _coconut.typing.cast(_coconut.typing.Any, None)  #276 (line in Coconut source)
        else:  #276 (line in Coconut source)
            try: x = _coconut_lambda_locals_1['x'] if 'x' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #276 (line in Coconut source)
            except _coconut.NameError: pass  #276 (line in Coconut source)
        if TYPE_CHECKING:  #276 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((prop, [show(x), *args])) for [prop, args] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #276 (line in Coconut source)
        else:  #276 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #276 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #276 (line in Coconut source)
                _coconut_match_check_3 = False  #276 (line in Coconut source)
                if TYPE_CHECKING:  #276 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_sentinel  #276 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #276 (line in Coconut source)
                    prop = _coconut_sentinel  #276 (line in Coconut source)
                    args = _coconut_sentinel  #276 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #276 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #276 (line in Coconut source)
                if _coconut_match_args_len == 1:  #276 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #276 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2):  #276 (line in Coconut source)
                        _coconut_match_set_name_prop = _coconut_match_temp_38[0]  #276 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_38[1]  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_3 = True  #276 (line in Coconut source)
                if _coconut_match_check_3:  #276 (line in Coconut source)
                    prop = _coconut_match_set_name_prop  #276 (line in Coconut source)
                    args = _coconut_match_set_name_args  #276 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #276 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'s `bind` (x => tested(x).closest |> fmap$(def ((prop, args)) => (prop, [show(x), *args])))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #276 (line in Coconut source)
                if _coconut_match_check_3 is False:  #276 (line in Coconut source)
                    raise _coconut_FunctionMatchError('s `bind` (x => tested(x).closest |> fmap$(def ((prop, args)) => (prop, [show(x), *args])))', _coconut_match_args, _coconut_match_kwargs)  #276 (line in Coconut source)
                return (prop, [show(x), *args])  #276 (line in Coconut source)

        return _coconut_lambda_1  #276 (line in Coconut source)
    return _coconut_tail_call_of((bind))(s, (lambda x: (fmap)(((lambda _coconut_lambda_arg_0: ([((prop, [show(x), *args])) for [prop, args] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, )))), tested(x).closest)))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closest)  #275 (line in Coconut source)


if TYPE_CHECKING:  #279 (line in Coconut source)
    def _quantified(quantifier: _Quantifier, env: _Env, s: Series, tested: _Tested) -> _PropertySeries:  #279 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #279 (line in Coconut source)
            if _coconut.isinstance(quantifier, _ForAll) or _coconut.isinstance(quantifier, _Exists) or _coconut.isinstance(quantifier, _ExistsUnique):  #279 (line in Coconut source)
                pass  #279 (line in Coconut source)
            else:  #279 (line in Coconut source)
                _coconut.match_must_be_total(quantifier)  #279 (line in Coconut source)
        if _coconut.isinstance(quantifier, _ForAll):  #286 (line in Coconut source)
            _coconut_where_failure_0 = (bind)(s,  #289 (line in Coconut source)
                (lambda x: (fmap)(_coconut_partial(_with_counterexample, show(x)), tested(x).counterExamples)))  #290 (line in Coconut source)
            return _PropertySeries(  #286 (line in Coconut source)
                (fmap)(lambda _: PropertyTrue(nothing), lnot(_coconut_where_failure_0)), _coconut_where_failure_0, _closest(s, tested))  #287 (line in Coconut source)

        if _coconut.isinstance(quantifier, _Exists):  #292 (line in Coconut source)
            _coconut_where_success_0 = (bind)(s, (lambda x: (fmap)(_coconut_partial(_with_example, show(x)), tested(x).examples)))  #295 (line in Coconut source)
            return _PropertySeries(  #292 (line in Coconut source)
                _coconut_where_success_0, (fmap)(lambda _: NotExist(), lnot(_coconut_where_success_0)), _closest(s, tested))  #293 (line in Coconut source)

        if _coconut.isinstance(quantifier, _ExistsUnique):  #296 (line in Coconut source)
            _coconut_where_closest_0 = _closest(s, tested)  #299 (line in Coconut source)
            @_coconut_tco  #300 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #300 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)
                _coconut_match_check_4 = False  #300 (line in Coconut source)
                if TYPE_CHECKING:  #300 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_sentinel  #300 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #300 (line in Coconut source)
                    prop = _coconut_sentinel  #300 (line in Coconut source)
                    args = _coconut_sentinel  #300 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #301 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
                if _coconut_match_args_len == 1:  #300 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #300 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_39) == 2):  #300 (line in Coconut source)
                        _coconut_match_set_name_prop = _coconut_match_temp_39[0]  #300 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_39[1]  #300 (line in Coconut source)
                        if not _coconut_match_kwargs:  #300 (line in Coconut source)
                            _coconut_match_check_4 = True  #300 (line in Coconut source)
                if _coconut_match_check_4:  #300 (line in Coconut source)
                    prop = _coconut_match_set_name_prop  #300 (line in Coconut source)
                    args = _coconut_match_set_name_args  #300 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #300 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((prop, args)) => once(prop.run(env).examples) |> fmap$(because => (args, because))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #300 (line in Coconut source)
                if _coconut_match_check_4 is False:  #300 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((prop, args)) => once(prop.run(env).examples) |> fmap$(because => (args, because))', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda because: (args, because), once(prop.run(env).examples))  #301 (line in Coconut source)

            _coconut_where_search_0 = _at_most(2, (bind)(_coconut_where_closest_0, (_coconut_lambda_2)))  #300 (line in Coconut source)


            return _PropertySeries(  #296 (line in Coconut source)
                (bind)(_coconut_where_search_0, _only_one), (bind)(_coconut_where_search_0, _not_one), _coconut_where_closest_0)  #297 (line in Coconut source)

        raise _coconut.NotImplementedError  #279 (line in Coconut source)
else:  #279 (line in Coconut source)
    @_coconut_match_params('1 quantifier, env, s, tested', {"quantifier": '_Quantifier', "env": '_Env', "s": 'Series', "tested": '_Tested', "return": '_PropertySeries'})  #279 (line in Coconut source)
    def _quantified(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #279 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #279 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #279 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #279 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #279 (line in Coconut source)
        if not _coconut_match_check_5:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #286 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("tested" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #286 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #286 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tested")  #286 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, _ForAll):  #286 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is _ForAll and _coconut.len(_coconut_match_temp_40) == 0 else _coconut_match_data_fields(_coconut_match_temp_40, _ForAll, '_ForAll', 0)  #286 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_41  #286 (line in Coconut source)
                    _coconut_match_set_name_tested = _coconut_match_temp_42  #286 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_5 = True  #286 (line in Coconut source)
            if _coconut_match_check_5:  #286 (line in Coconut source)
                s = _coconut_match_set_name_s  #286 (line in Coconut source)
                tested = _coconut_match_set_name_tested  #286 (line in Coconut source)

                _coconut_where_failure_0 = (bind)(s,  #289 (line in Coconut source)
                    (lambda x: (fmap)(_coconut_partial(_with_counterexample, show(x)), tested(x).counterExamples)))  #290 (line in Coconut source)
                return _PropertySeries(  #286 (line in Coconut source)
                    (fmap)(lambda _: PropertyTrue(nothing), lnot(_coconut_where_failure_0)), _coconut_where_failure_0, _closest(s, tested))  #287 (line in Coconut source)


        if not _coconut_match_check_5:  #292 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #292 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("tested" in _coconut_match_kwargs)):  #292 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #292 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #292 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tested")  #292 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, _Exists):  #292 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is _Exists and _coconut.len(_coconut_match_temp_44) == 0 else _coconut_match_data_fields(_coconut_match_temp_44, _Exists, '_Exists', 0)  #292 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_45  #292 (line in Coconut source)
                    _coconut_match_set_name_tested = _coconut_match_temp_46  #292 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_5 = True  #292 (line in Coconut source)
            if _coconut_match_check_5:  #292 (line in Coconut source)
                s = _coconut_match_set_name_s  #292 (line in Coconut source)
                tested = _coconut_match_set_name_tested  #292 (line in Coconut source)

                _coconut_where_success_0 = (bind)(s, (lambda x: (fmap)(_coconut_partial(_with_example, show(x)), tested(x).examples)))  #295 (line in Coconut source)
                return _PropertySeries(  #292 (line in Coconut source)
                    _coconut_where_success_0, (fmap)(lambda _: NotExist(), lnot(_coconut_where_success_0)), _closest(s, tested))  #293 (line in Coconut source)


        if not _coconut_match_check_5:  #296 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #296 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("tested" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #296 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("env")  #296 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #296 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tested")  #296 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, _ExistsUnique):  #296 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is _ExistsUnique and _coconut.len(_coconut_match_temp_48) == 0 else _coconut_match_data_fields(_coconut_match_temp_48, _ExistsUnique, '_ExistsUnique', 0)  #296 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_temp_49  #296 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_50  #296 (line in Coconut source)
                    _coconut_match_set_name_tested = _coconut_match_temp_51  #296 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #296 (line in Coconut source)
                        if not _coconut_match_kwargs:  #296 (line in Coconut source)
                            _coconut_match_check_5 = True  #296 (line in Coconut source)
            if _coconut_match_check_5:  #296 (line in Coconut source)
                env = _coconut_match_set_name_env  #296 (line in Coconut source)
                s = _coconut_match_set_name_s  #296 (line in Coconut source)
                tested = _coconut_match_set_name_tested  #296 (line in Coconut source)

                _coconut_where_closest_0 = _closest(s, tested)  #299 (line in Coconut source)
                @_coconut_tco  #300 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #300 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)
                    _coconut_match_check_4 = False  #300 (line in Coconut source)
                    if TYPE_CHECKING:  #300 (line in Coconut source)
                        _coconut_match_set_name_prop = _coconut_sentinel  #300 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_sentinel  #300 (line in Coconut source)
                        prop = _coconut_sentinel  #300 (line in Coconut source)
                        args = _coconut_sentinel  #300 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #301 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #300 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_args[0]  #300 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_39) == 2):  #300 (line in Coconut source)
                            _coconut_match_set_name_prop = _coconut_match_temp_39[0]  #300 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_39[1]  #300 (line in Coconut source)
                            if not _coconut_match_kwargs:  #300 (line in Coconut source)
                                _coconut_match_check_4 = True  #300 (line in Coconut source)
                    if _coconut_match_check_4:  #300 (line in Coconut source)
                        prop = _coconut_match_set_name_prop  #300 (line in Coconut source)
                        args = _coconut_match_set_name_args  #300 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #300 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((prop, args)) => once(prop.run(env).examples) |> fmap$(because => (args, because))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #300 (line in Coconut source)
                    if _coconut_match_check_4 is False:  #300 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((prop, args)) => once(prop.run(env).examples) |> fmap$(because => (args, because))', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(lambda because: (args, because), once(prop.run(env).examples))  #301 (line in Coconut source)

                _coconut_where_search_0 = _at_most(2, (bind)(_coconut_where_closest_0, (_coconut_lambda_2)))  #300 (line in Coconut source)


                return _PropertySeries(  #296 (line in Coconut source)
                    (bind)(_coconut_where_search_0, _only_one), (bind)(_coconut_where_search_0, _not_one), _coconut_where_closest_0)  #297 (line in Coconut source)


        if _coconut_match_check_5 is False:  #279 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _quantified:', _coconut_match_args, _coconut_match_kwargs)  #279 (line in Coconut source)




if TYPE_CHECKING:  #305 (line in Coconut source)
    def _with_counterexample(arg: Argument, failure: PropertyFailure) -> PropertyFailure:  #305 (line in Coconut source)

        if _coconut.isinstance(failure, CounterExample):  #307 (line in Coconut source)
            args = failure.arguments  #307 (line in Coconut source)
            because = failure.because  #307 (line in Coconut source)
            return CounterExample([arg, *args], because)  #307 (line in Coconut source)
        return CounterExample([arg,], failure)  #308 (line in Coconut source)


else:  #305 (line in Coconut source)
    @_coconut_match_params('0 arg, failure', {"arg": 'Argument', "failure": 'PropertyFailure', "return": 'PropertyFailure'})  #305 (line in Coconut source)
    def _with_counterexample(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #305 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #305 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #305 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #305 (line in Coconut source)
        if not _coconut_match_check_6:  #307 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("arg" not in _coconut_match_kwargs):  #307 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_args[0]  #307 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, CounterExample):  #307 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is CounterExample and _coconut.len(_coconut_match_temp_53) == 2 else _coconut_match_data_fields(_coconut_match_temp_53, CounterExample, 'CounterExample', 2)  #307 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #307 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_54[0]  #307 (line in Coconut source)
                        _coconut_match_set_name_because = _coconut_match_temp_54[1]  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_6 = True  #307 (line in Coconut source)
            if _coconut_match_check_6:  #307 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #307 (line in Coconut source)
                args = _coconut_match_set_name_args  #307 (line in Coconut source)
                because = _coconut_match_set_name_because  #307 (line in Coconut source)

                return CounterExample([arg, *args], because)  #307 (line in Coconut source)

        if not _coconut_match_check_6:  #308 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("failure" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #308 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("failure")  #308 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_55  #308 (line in Coconut source)
                _coconut_match_set_name_failure = _coconut_match_temp_56  #308 (line in Coconut source)
                if not _coconut_match_kwargs:  #308 (line in Coconut source)
                    _coconut_match_check_6 = True  #308 (line in Coconut source)
            if _coconut_match_check_6:  #308 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #308 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #308 (line in Coconut source)

                return CounterExample([arg,], failure)  #308 (line in Coconut source)



        if _coconut_match_check_6 is False:  #305 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_counterexample:', _coconut_match_args, _coconut_match_kwargs)  #305 (line in Coconut source)




if TYPE_CHECKING:  #311 (line in Coconut source)
    def _with_example(arg: Argument, success: PropertySuccess) -> PropertySuccess:  #311 (line in Coconut source)

        if _coconut.isinstance(success, Exist):  #313 (line in Coconut source)
            args = success.arguments  #313 (line in Coconut source)
            because = success.because  #313 (line in Coconut source)
            return Exist([arg, *args], because)  #313 (line in Coconut source)
        return Exist([arg,], success)  #314 (line in Coconut source)


else:  #311 (line in Coconut source)
    @_coconut_match_params('0 arg, success', {"arg": 'Argument', "success": 'PropertySuccess', "return": 'PropertySuccess'})  #311 (line in Coconut source)
    def _with_example(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #311 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
        if not _coconut_match_check_7:  #313 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("arg" not in _coconut_match_kwargs):  #313 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_args[0]  #313 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Exist):  #313 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Exist and _coconut.len(_coconut_match_temp_57) == 2 else _coconut_match_data_fields(_coconut_match_temp_57, Exist, 'Exist', 2)  #313 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #313 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_58[0]  #313 (line in Coconut source)
                        _coconut_match_set_name_because = _coconut_match_temp_58[1]  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_7 = True  #313 (line in Coconut source)
            if _coconut_match_check_7:  #313 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #313 (line in Coconut source)
                args = _coconut_match_set_name_args  #313 (line in Coconut source)
                because = _coconut_match_set_name_because  #313 (line in Coconut source)

                return Exist([arg, *args], because)  #313 (line in Coconut source)

        if not _coconut_match_check_7:  #314 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("success" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #314 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("success")  #314 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_59  #314 (line in Coconut source)
                _coconut_match_set_name_success = _coconut_match_temp_60  #314 (line in Coconut source)
                if not _coconut_match_kwargs:  #314 (line in Coconut source)
                    _coconut_match_check_7 = True  #314 (line in Coconut source)
            if _coconut_match_check_7:  #314 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #314 (line in Coconut source)
                success = _coconut_match_set_name_success  #314 (line in Coconut source)

                return Exist([arg,], success)  #314 (line in Coconut source)



        if _coconut_match_check_7 is False:  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_example:', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)




if TYPE_CHECKING:  #317 (line in Coconut source)
    _Example = _coconut.TypeAliasType("_Example", '(_coconut.typing.Tuple[T.List[Argument], PropertySuccess])')  # type: _coconut.typing.TypeAlias  #317 (line in Coconut source)
else:  #317 (line in Coconut source)
    _Example = _coconut_type_alias('_Example', '(_coconut.typing.Tuple[T.List[Argument], PropertySuccess])', _coconut.globals())  #317 (line in Coconut source)



if TYPE_CHECKING:  #320 (line in Coconut source)
    @_coconut_tco  #320 (line in Coconut source)
    def _only_one(found: T.List[_Example]) -> Series[PropertySuccess]:  #320 (line in Coconut source)

        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 1 and _coconut.bool():  #322 (line in Coconut source)
            _coconut_case_item_0 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #322 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #322 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #322 (line in Coconut source)
            args = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #322 (line in Coconut source)
            because = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #322 (line in Coconut source)
            return pure_(ExistUnique(args, because))  #322 (line in Coconut source)
        return _nothing_found  #323 (line in Coconut source)


else:  #320 (line in Coconut source)
    @_coconut_tco  #320 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'T.List[_Example]', "return": 'Series[PropertySuccess]'})  #321 (line in Coconut source)
    def _only_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #320 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #320 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #320 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #320 (line in Coconut source)
        if not _coconut_match_check_8:  #322 (line in Coconut source)
            if _coconut_match_args_len == 1:  #322 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #322 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 1):  #322 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_61[0]  #322 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list) or _coconut.isinstance(_coconut_match_temp_62, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_62) == 2):  #322 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_62[0]  #322 (line in Coconut source)
                        _coconut_match_set_name_because = _coconut_match_temp_62[1]  #322 (line in Coconut source)
                        if not _coconut_match_kwargs:  #322 (line in Coconut source)
                            _coconut_match_check_8 = True  #322 (line in Coconut source)
            if _coconut_match_check_8:  #322 (line in Coconut source)
                args = _coconut_match_set_name_args  #322 (line in Coconut source)
                because = _coconut_match_set_name_because  #322 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_62, _coconut.str_like_types)):  #322 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _only_one:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #322 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(ExistUnique(args, because))  #322 (line in Coconut source)

        if not _coconut_match_check_8:  #323 (line in Coconut source)
            if _coconut_match_args_len == 1:  #323 (line in Coconut source)
                if not _coconut_match_kwargs:  #323 (line in Coconut source)
                    _coconut_match_check_8 = True  #323 (line in Coconut source)
            if _coconut_match_check_8:  #323 (line in Coconut source)

                return _nothing_found  #323 (line in Coconut source)



        if _coconut_match_check_8 is False:  #320 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _only_one:', _coconut_match_args, _coconut_match_kwargs)  #320 (line in Coconut source)




if TYPE_CHECKING:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    def _not_one(found: T.List[_Example]) -> Series[PropertyFailure]:  #326 (line in Coconut source)

        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 0:  #328 (line in Coconut source)
            return pure_(NotExist())  #328 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #329 (line in Coconut source)
            _coconut_case_item_1 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #329 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #329 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #329 (line in Coconut source)
            _coconut_case_item_2 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #329 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #329 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #329 (line in Coconut source)
            args1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #329 (line in Coconut source)
            because1 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #329 (line in Coconut source)
            args2 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #329 (line in Coconut source)
            because2 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #329 (line in Coconut source)
            return pure_(  #329 (line in Coconut source)
                AtLeastTwo(args1, because1, args2, because2))  #330 (line in Coconut source)
        return _nothing_found  #332 (line in Coconut source)


else:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'T.List[_Example]', "return": 'Series[PropertyFailure]'})  #327 (line in Coconut source)
    def _not_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #326 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #326 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
        if not _coconut_match_check_9:  #328 (line in Coconut source)
            if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #328 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list) or _coconut.isinstance(_coconut_match_temp_63, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_63) == 0):  #328 (line in Coconut source)
                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                        _coconut_match_check_9 = True  #328 (line in Coconut source)
            if _coconut_match_check_9:  #328 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_63, _coconut.str_like_types)):  #328 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _not_one:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #328 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(NotExist())  #328 (line in Coconut source)

        if not _coconut_match_check_9:  #329 (line in Coconut source)
            if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #329 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_64) == 2):  #329 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_64[0]  #329 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_64[1]  #329 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_65) == 2) and ((_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list) or _coconut.isinstance(_coconut_match_temp_66, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_66) == 2):  #329 (line in Coconut source)
                        _coconut_match_set_name_args1 = _coconut_match_temp_65[0]  #329 (line in Coconut source)
                        _coconut_match_set_name_because1 = _coconut_match_temp_65[1]  #329 (line in Coconut source)
                        _coconut_match_set_name_args2 = _coconut_match_temp_66[0]  #329 (line in Coconut source)
                        _coconut_match_set_name_because2 = _coconut_match_temp_66[1]  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_9 = True  #329 (line in Coconut source)
            if _coconut_match_check_9:  #329 (line in Coconut source)
                args1 = _coconut_match_set_name_args1  #329 (line in Coconut source)
                because1 = _coconut_match_set_name_because1  #329 (line in Coconut source)
                args2 = _coconut_match_set_name_args2  #329 (line in Coconut source)
                because2 = _coconut_match_set_name_because2  #329 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_66, _coconut.str_like_types)):  #329 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _not_one:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #329 (line in Coconut source)

                return _coconut_tail_call_of(pure_)(  #329 (line in Coconut source)
                    AtLeastTwo(args1, because1, args2, because2))  #330 (line in Coconut source)

        if not _coconut_match_check_9:  #332 (line in Coconut source)
            if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                if not _coconut_match_kwargs:  #332 (line in Coconut source)
                    _coconut_match_check_9 = True  #332 (line in Coconut source)
            if _coconut_match_check_9:  #332 (line in Coconut source)

                return _nothing_found  #332 (line in Coconut source)



        if _coconut_match_check_9 is False:  #326 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _not_one:', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)




@_coconut_tco  #335 (line in Coconut source)
def _at_most(n: int, s: Series) -> Series[T.List[T.Any]]:  #335 (line in Coconut source)
    """The first n values, all at once."""  #336 (line in Coconut source)
    if n <= 0:  #337 (line in Coconut source)
        return _coconut_tail_call_of(pure_)([])  #337 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(s), _coconut_partial(_at_most_split, n))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_most)  #335 (line in Coconut source)


if TYPE_CHECKING:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    def _at_most_split(n: int, split: T.Any) -> Series[T.List[T.Any]]:  #340 (line in Coconut source)

        _coconut_case_split_0 = split  #342 (line in Coconut source)
        if _coconut_case_split_0:  #342 (line in Coconut source)
            return (fmap)(  #342 (line in Coconut source)
                lambda xs: [_coconut_case_split_0.x[0], *xs],  #343 (line in Coconut source)
                _at_most(n - 1, _coconut_case_split_0.x[1]))  #342 (line in Coconut source)
        return pure_([])  #345 (line in Coconut source)


else:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    @_coconut_match_params('0 n, split', {"n": 'int', "split": 'T.Any', "return": 'Series[T.List[T.Any]]'})  #341 (line in Coconut source)
    def _at_most_split(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #340 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #340 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #340 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #340 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #340 (line in Coconut source)
        if not _coconut_match_check_10:  #342 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #342 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("split" in _coconut_match_kwargs)):  #342 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #342 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("split")  #342 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_67  #342 (line in Coconut source)
                _coconut_match_set_name_split = _coconut_match_temp_68  #342 (line in Coconut source)
                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                    _coconut_match_check_10 = True  #342 (line in Coconut source)
            if _coconut_match_check_10:  #342 (line in Coconut source)
                n = _coconut_match_set_name_n  #342 (line in Coconut source)
                split = _coconut_match_set_name_split  #342 (line in Coconut source)
                if split:  #342 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #342 (line in Coconut source)
                        lambda xs: [split.x[0], *xs],  #343 (line in Coconut source)
                        _at_most(n - 1, split.x[1]))  #342 (line in Coconut source)
                else:  #342 (line in Coconut source)
                    _coconut_match_check_10 = False  #342 (line in Coconut source)

        if not _coconut_match_check_10:  #345 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #345 (line in Coconut source)
            if _coconut_match_args_len == 2:  #345 (line in Coconut source)
                if not _coconut_match_kwargs:  #345 (line in Coconut source)
                    _coconut_match_check_10 = True  #345 (line in Coconut source)
            if _coconut_match_check_10:  #345 (line in Coconut source)

                return _coconut_tail_call_of(pure_)([])  #345 (line in Coconut source)



        if _coconut_match_check_10 is False:  #340 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _at_most_split:', _coconut_match_args, _coconut_match_kwargs)  #340 (line in Coconut source)




@_coconut_tco  #348 (line in Coconut source)
def monadic(m: T.Any) -> Property:  #348 (line in Coconut source)
    """
    monadic :: Testable m a => m a -> Property m
    -- the property that an action gives
    """  #352 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    def _coconut_lambda_3(env: _Env):  #353 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: forAll(x).run(env), Series.__lift__(m))  #353 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"_Env": lambda: _Env})  #354 (line in Coconut source)



    _coconut_where_found_0 = _coconut_lambda_3  #354 (line in Coconut source)


    return _coconut_tail_call_of(_always)(lambda env: (bind)(_coconut_where_found_0(env), ((lambda _coconut_obj: _coconut_obj.examples) if TYPE_CHECKING else _coconut.operator.attrgetter("examples"))), lambda env: (bind)(_coconut_where_found_0(env), ((lambda _coconut_obj: _coconut_obj.counterExamples) if TYPE_CHECKING else _coconut.operator.attrgetter("counterExamples"))))  #353 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadic)  #348 (line in Coconut source)


def _quantify(quantifier: _Quantifier, prop: T.Any) -> Property:  #357 (line in Coconut source)
    return Property(lambda env: _atomic(*test(prop).run(env._replace(quantifier=quantifier))[:2]))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quantify)  #357 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def forAll(prop: T.Any) -> Property:  #361 (line in Coconut source)
    """
    forAll :: Testable m a => a -> Property m
    -- true for every value of prop's parameters, which is also what a
    --  function means by itself, unless it's inside of exists
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(_quantify)(_ForAll(), prop)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #361 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def exists(prop: T.Any) -> Property:  #370 (line in Coconut source)
    """
    exists :: Testable m a => a -> Property m
    -- true for some values of prop's parameters, up to the depth
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(_quantify)(_Exists(), prop)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #370 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def existsUnique(prop: T.Any) -> Property:  #378 (line in Coconut source)
    """
    existsUnique :: Testable m a => a -> Property m
    -- true for exactly one value (or one combination of them)
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(_quantify)(_ExistsUnique(), prop)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(existsUnique)  #378 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def implies(cond: T.Any, prop: T.Any) -> Property:  #386 (line in Coconut source)
    """
    (==>) :: (Testable m c, Testable m a) => c -> a -> Property m
    -- true if cond is false, in which case it doesn't count as a test. If
    --  prop can only be worked out when cond is true, make it a function:
    --  (xs != []) ==> (() => min(xs) in xs)
    """  #392 (line in Coconut source)
    _coconut_where_then_0 = forAll(prop)  #397 (line in Coconut source)
    @_coconut_tco  #398 (line in Coconut source)
    def _coconut_lambda_4(env: _Env):  #398 (line in Coconut source)
        return _coconut_tail_call_of(once)(  #398 (line in Coconut source)
            forAll(cond).run(env._replace(hook=None)).counterExamples)  #399 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"_Env": lambda: _Env})  #398 (line in Coconut source)



    _coconut_where_against_0 = _coconut_lambda_4  #398 (line in Coconut source)




    return _coconut_tail_call_of(_always)(  #393 (line in Coconut source)
        lambda env: ifte(_coconut_where_against_0(env), lambda found: (fmap)(lambda _: Vacuously(found), env.tested(BadTest())), _coconut_where_then_0.run(env).examples),  #394 (line in Coconut source)
        lambda env: ifte(_coconut_where_against_0(env), lambda _: (bind)(env.tested(BadTest()), (lambda _: _nothing_found)), _coconut_where_then_0.run(env).counterExamples))  #395 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #386 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: T.Any, prop: T.Any) -> Property:  #406 (line in Coconut source)
    """
    (==>) :: (Testable m c, Testable m a) => c -> a -> Property m
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #406 (line in Coconut source)


def changeDepth(func: _coconut.typing.Callable[[Depth], Depth], prop: T.Any) -> Property:  #413 (line in Coconut source)
    """
    changeDepth :: Testable m a => (Depth -> Depth) -> a -> Property m
    -- prop, with its parameters' values up to another depth
    """  #417 (line in Coconut source)
    return Property(lambda env: _at_depth(func, test(prop).run(env)))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changeDepth)  #413 (line in Coconut source)


def _at_depth(func: _coconut.typing.Callable[[Depth], Depth], found: _PropertySeries) -> _PropertySeries:  #421 (line in Coconut source)
    if TYPE_CHECKING:  #422 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((changeDepth(func, prop), args)) for [prop, args] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #425 (line in Coconut source)
    else:  #422 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #422 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #422 (line in Coconut source)
            _coconut_match_check_11 = False  #422 (line in Coconut source)
            if TYPE_CHECKING:  #422 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_sentinel  #422 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #422 (line in Coconut source)
                prop = _coconut_sentinel  #422 (line in Coconut source)
                args = _coconut_sentinel  #422 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #425 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #422 (line in Coconut source)
            if _coconut_match_args_len == 1:  #422 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #422 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list) or _coconut.isinstance(_coconut_match_temp_69, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_69) == 2):  #422 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_69[0]  #422 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_69[1]  #422 (line in Coconut source)
                    if not _coconut_match_kwargs:  #422 (line in Coconut source)
                        _coconut_match_check_11 = True  #422 (line in Coconut source)
            if _coconut_match_check_11:  #422 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #422 (line in Coconut source)
                args = _coconut_match_set_name_args  #422 (line in Coconut source)
            if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_69, _coconut.str_like_types)):  #422 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'localDepth(func, found.closest) |> fmap$(def ((prop, args)) => (changeDepth(func, prop), args)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #422 (line in Coconut source)
            if _coconut_match_check_11 is False:  #422 (line in Coconut source)
                raise _coconut_FunctionMatchError('localDepth(func, found.closest) |> fmap$(def ((prop, args)) => (changeDepth(func, prop), args)),', _coconut_match_args, _coconut_match_kwargs)  #422 (line in Coconut source)
            return (changeDepth(func, prop), args)  #425 (line in Coconut source)

    return _PropertySeries(  #422 (line in Coconut source)
        localDepth(func, found.examples),  #423 (line in Coconut source)
        localDepth(func, found.counterExamples),  #424 (line in Coconut source)
        (fmap)(((lambda _coconut_lambda_arg_0: ([((changeDepth(func, prop), args)) for [prop, args] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5), localDepth(func, found.closest)))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_depth)  #421 (line in Coconut source)


if TYPE_CHECKING:  #429 (line in Coconut source)
    @_coconut_tco  #429 (line in Coconut source)
    def changeDepth1(func: _coconut.typing.Callable[[Depth], Depth], prop: _coconut.typing.Callable[..., T.Any]) -> Property:  #429 (line in Coconut source)
        """
    changeDepth1 :: (Show a, Serial m a, Testable m b) => (Depth -> Depth) -> (a -> b) -> Property m
    -- a function, with only its first parameter's values up to another depth
    """  #429 (line in Coconut source)

        _coconut_match_to_0 = _param_types(prop)  #433 (line in Coconut source)
        _coconut_match_check_12 = False  #433 (line in Coconut source)
        if TYPE_CHECKING:  #433 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #433 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #433 (line in Coconut source)
            _coconut_where_tp_0 = _coconut_sentinel  #433 (line in Coconut source)
            _coconut_where_rest_0 = _coconut_sentinel  #433 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) >= 1):  #433 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_match_to_0[0]  #433 (line in Coconut source)
            _coconut_match_temp_70 = _coconut.list(_coconut_match_to_0)[1:]  #433 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_70  #433 (line in Coconut source)
            _coconut_match_check_12 = True  #433 (line in Coconut source)
        if _coconut_match_check_12:  #433 (line in Coconut source)
            _coconut_where_tp_0 = _coconut_match_set_name_tp  #433 (line in Coconut source)
            _coconut_where_rest_0 = _coconut_match_set_name_rest  #433 (line in Coconut source)
        if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)):  #433 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[tp] + rest = _param_types(prop)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #433 (line in Coconut source)
        if _coconut_match_check_12 is False:  #433 (line in Coconut source)
            raise _coconut_MatchError('[tp] + rest = _param_types(prop)', _coconut_match_to_0)  #433 (line in Coconut source)



# Running them:


        return over(localDepth(func, series(_coconut_where_tp_0)), lambda x: _of_function(prop, _coconut_where_rest_0, (x,)))  #435 (line in Coconut source)

else:  #429 (line in Coconut source)
    @_coconut_tco  #429 (line in Coconut source)
    @_coconut_match_params('0 func, prop', {"func": '_coconut.typing.Callable[[Depth], Depth]', "prop": '_coconut.typing.Callable[..., T.Any]', "return": 'Property'})  #433 (line in Coconut source)
    def changeDepth1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)
        """
    changeDepth1 :: (Show a, Serial m a, Testable m b) => (Depth -> Depth) -> (a -> b) -> Property m
    -- a function, with only its first parameter's values up to another depth
    """  #429 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #429 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #429 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #429 (line in Coconut source)
        if not _coconut_match_check_13:  #435 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #435 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #435 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #435 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_71  #435 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_72  #435 (line in Coconut source)
                if not _coconut_match_kwargs:  #435 (line in Coconut source)
                    _coconut_match_check_13 = True  #435 (line in Coconut source)
            if _coconut_match_check_13:  #435 (line in Coconut source)
                func = _coconut_match_set_name_func  #435 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #435 (line in Coconut source)

                _coconut_match_to_0 = _param_types(prop)  #436 (line in Coconut source)
                _coconut_match_check_12 = False  #436 (line in Coconut source)
                if TYPE_CHECKING:  #436 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #436 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #436 (line in Coconut source)
                    _coconut_where_tp_0 = _coconut_sentinel  #436 (line in Coconut source)
                    _coconut_where_rest_0 = _coconut_sentinel  #436 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) >= 1):  #436 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_to_0[0]  #436 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut.list(_coconut_match_to_0)[1:]  #436 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_70  #436 (line in Coconut source)
                    _coconut_match_check_12 = True  #436 (line in Coconut source)
                if _coconut_match_check_12:  #436 (line in Coconut source)
                    _coconut_where_tp_0 = _coconut_match_set_name_tp  #436 (line in Coconut source)
                    _coconut_where_rest_0 = _coconut_match_set_name_rest  #436 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)):  #436 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[tp] + rest = _param_types(prop)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #436 (line in Coconut source)
                if _coconut_match_check_12 is False:  #436 (line in Coconut source)
                    raise _coconut_MatchError('[tp] + rest = _param_types(prop)', _coconut_match_to_0)  #436 (line in Coconut source)






                return _coconut_tail_call_of(over)(localDepth(func, series(_coconut_where_tp_0)), lambda x: _of_function(prop, _coconut_where_rest_0, (x,)))  #435 (line in Coconut source)


        if _coconut_match_check_13 is False:  #429 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def changeDepth1:', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)




@_coconut_tco  #436 (line in Coconut source)
def runProperty(depth: Depth, hook: _coconut.typing.Optional[(_coconut.typing.Callable[[TestQuality], T.Any])], prop: Property) -> T.Any:  #442 (line in Coconut source)
    """
    runProperty :: Monad m => Depth -> (TestQuality -> m ()) -> Property m -> m (Maybe PropertyFailure)
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(listToMaybe,  #446 (line in Coconut source)
        observeManyT(  #447 (line in Coconut source)
            1, runSeries(depth, prop.run(_Env(_ForAll(), hook)).counterExamples)))  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProperty)  #442 (line in Coconut source)


def assertProperty(depth: Depth, prop: T.Any) -> None:  #454 (line in Coconut source)
    """
    assertProperty(depth, prop) raises an AssertionError with the
    counterexample if prop isn't true up to a depth, for tests that aren't
    run by a Haskell framework:

        def test_reverse():
            assertProperty(4, def (xs: T.List[bool]) => xs[::-1][::-1] == xs)
    """  #462 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(asIO(runProperty(depth, None, test(prop))))  #463 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #464 (line in Coconut source)
    if TYPE_CHECKING:  #464 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #464 (line in Coconut source)
        _coconut_match_set_name_failure = _coconut_sentinel  #464 (line in Coconut source)
        failure = _coconut_sentinel  #464 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #464 (line in Coconut source)
        _coconut_match_temp_73 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #464 (line in Coconut source)
        if _coconut_match_temp_73 is not None:  #464 (line in Coconut source)
            _coconut_match_set_name_failure = _coconut_match_temp_73[0]  #464 (line in Coconut source)
            _coconut_case_match_check_0 = True  #464 (line in Coconut source)
    if _coconut_case_match_check_0:  #464 (line in Coconut source)
        failure = _coconut_match_set_name_failure  #464 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #464 (line in Coconut source)
        raise AssertionError(ppFailure(failure))  #465 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #466 (line in Coconut source)
        if TYPE_CHECKING:  #466 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #466 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #466 (line in Coconut source)
            _coconut_match_temp_74 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #466 (line in Coconut source)
            if _coconut_match_temp_74 is not None:  #466 (line in Coconut source)
                _coconut_case_match_check_0 = True  #466 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #466 (line in Coconut source)
            pass  #467 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #463 (line in Coconut source)
        if TYPE_CHECKING:  #463 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #463 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #463 (line in Coconut source)
                _coconut.match_already_handled()  #463 (line in Coconut source)
            else:  #463 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #463 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #463 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #454 (line in Coconut source)


__all__ = [  #470 (line in Coconut source)
    "TestQuality",  #471 (line in Coconut source)
    "PropertySuccess",  #472 (line in Coconut source)
    "PropertyFailure",  #473 (line in Coconut source)
    "ppFailure",  #474 (line in Coconut source)
    "Property",  #475 (line in Coconut source)
    "test",  #476 (line in Coconut source)
    "over",  #477 (line in Coconut source)
    "monadic",  #478 (line in Coconut source)
    "forAll",  #479 (line in Coconut source)
    "exists",  #480 (line in Coconut source)
    "existsUnique",  #481 (line in Coconut source)
    "implies",  #482 (line in Coconut source)
    "changeDepth",  #483 (line in Coconut source)
    "changeDepth1",  #484 (line in Coconut source)
    "runProperty",  #485 (line in Coconut source)
    "assertProperty", "_coconut_op_U3d_U3d_U3e",  #486 (line in Coconut source)
    "Argument",  #488 (line in Coconut source)
    "Reason",  #489 (line in Coconut source)
    "GoodTest",  #490 (line in Coconut source)
    "BadTest",  #491 (line in Coconut source)
    "Exist",  #492 (line in Coconut source)
    "ExistUnique",  #493 (line in Coconut source)
    "PropertyTrue",  #494 (line in Coconut source)
    "Vacuously",  #495 (line in Coconut source)
    "NotExist",  #496 (line in Coconut source)
    "AtLeastTwo",  #497 (line in Coconut source)
    "CounterExample",  #498 (line in Coconut source)
    "PropertyFalse"]  #499 (line in Coconut source)
