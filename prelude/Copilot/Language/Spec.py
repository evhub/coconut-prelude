#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe69c6d92

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Copilot/Language/Spec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Copilot.Language.Spec: specifications, which say what to watch for, and what to do
then. They're do blocks:

    @do
    async def spec() -> Spec:
        await observer("celsius", celsius)
        return trigger("heaton", celsius < 18.0, [celsius])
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Control.Monad.Writer import execWriter  #14 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #14 (line in Coconut source)
from prelude.Control.Monad.Writer import Writer  #14 (line in Coconut source)
from prelude.Copilot.Language.Operators import asStream  #15 (line in Coconut source)
from prelude.Copilot.Language.Operators import not_  #15 (line in Coconut source)
from prelude.Copilot.Language.Operators import Stream  #15 (line in Coconut source)


class Observer(_coconut.NamedTuple("Observer", [("observerName", 'str'), ("observerStream", 'Stream[T.Any]')])):  #18 (line in Coconut source)
    """data Observer = forall a. Observer String (Stream a)"""  #19 (line in Coconut source)


    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('observerName', 'observerStream')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        observerName: str  #18 (line in Coconut source)
        observerStream: Stream[T.Any]  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (observerName, observerStream,) = _coconut.data_field_getters(2)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('observerName', 'observerStream'))  #18 (line in Coconut source)

class Trigger(_coconut.NamedTuple("Trigger", [("triggerName", 'str'), ("triggerGuard", 'Stream[bool]'), ("triggerArgs", '_coconut.typing.Sequence[Stream[T.Any]]')])):  #22 (line in Coconut source)
    """data Trigger = Trigger Name (Stream Bool) [Arg]"""  #23 (line in Coconut source)


    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('triggerName', 'triggerGuard', 'triggerArgs')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        triggerName: str  #22 (line in Coconut source)
        triggerGuard: Stream[bool]  #22 (line in Coconut source)
        triggerArgs: _coconut.typing.Sequence[Stream[T.Any]]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (triggerName, triggerGuard, triggerArgs,) = _coconut.data_field_getters(3)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('triggerName', 'triggerGuard', 'triggerArgs'))  #22 (line in Coconut source)

class _coconut_union_Prop(_coconut.union_base):  #26 (line in Coconut source)
    """
    data Prop a where
      Forall :: Stream Bool -> Prop Universal
      Exists :: Stream Bool -> Prop Existential
    """  #31 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Forall], _coconut.typing.Type[Exists]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Prop]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('Forall', 'Exists')  #26 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Prop = _coconut.class_named(_coconut_py_str('Prop'))(_coconut_union_Prop)  #26 (line in Coconut source)
class Forall(_coconut_union_Prop, _coconut.NamedTuple("Forall", [("propStream", 'Stream[bool]')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('propStream',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        propStream: Stream[bool]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (propStream,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('propStream',))  #32 (line in Coconut source)
class Exists(_coconut_union_Prop, _coconut.NamedTuple("Exists", [("propStream", 'Stream[bool]')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('propStream',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        propStream: Stream[bool]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (propStream,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('propStream',))  #33 (line in Coconut source)


if TYPE_CHECKING:  #26 (line in Coconut source)
    Prop: _coconut.typing.TypeAlias = Forall | Exists  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_Prop.__union_variants__ = (Forall, Exists)  #26 (line in Coconut source)
    _coconut_union_Prop.__union__ = _coconut_union_Prop  #26 (line in Coconut source)
    Prop = _coconut_union_Prop  #26 (line in Coconut source)

class Property(_coconut.NamedTuple("Property", [("propertyName", 'str'), ("propertyProp", 'Prop')])):  #36 (line in Coconut source)
    """data Property = forall a. Property String (Prop a)"""  #37 (line in Coconut source)


    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('propertyName', 'propertyProp')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        propertyName: str  #36 (line in Coconut source)
        propertyProp: Prop  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (propertyName, propertyProp,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('propertyName', 'propertyProp'))  #36 (line in Coconut source)

class PropRef(_coconut.NamedTuple("PropRef", [("propName", 'str')])):  #40 (line in Coconut source)
    """newtype PropRef a = PropRef String"""  #41 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('propName',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        propName: str  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (propName,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('propName',))  #40 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    SpecItem = _coconut.TypeAliasType("SpecItem", '_coconut.typing.Union[Observer, Trigger, Property]')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    SpecItem = _coconut_type_alias('SpecItem', '_coconut.typing.Union[Observer, Trigger, Property]', _coconut.globals())  #44 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    Spec = _coconut.TypeAliasType("Spec", 'Writer[_coconut.typing.Sequence[SpecItem], T.Any]')  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    Spec = _coconut_type_alias('Spec', 'Writer[_coconut.typing.Sequence[SpecItem], T.Any]', _coconut.globals())  #45 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    Arg = _coconut.TypeAliasType("Arg", 'Stream[T.Any]')  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    Arg = _coconut_type_alias('Arg', 'Stream[T.Any]', _coconut.globals())  #46 (line in Coconut source)



if TYPE_CHECKING:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def runSpec(spec: _coconut.typing.Union[Spec, (_coconut.typing.Callable[[], Spec])]) -> _coconut.typing.Sequence[SpecItem]:  #49 (line in Coconut source)
        """
    runSpec :: Spec' a -> [SpecItem]
    """  #49 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Writer, _coconut.typing.cast(Writer, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #54 (line in Coconut source)
        if _coconut.is_instance(spec, _coconut_case_instance_0):  #54 (line in Coconut source)
            _coconut_case_spec_0 = spec  #54 (line in Coconut source)
            return T.cast(T.Any, execWriter(_coconut_case_spec_0))  #54 (line in Coconut source)
        return runSpec(spec())  #55 (line in Coconut source)


else:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    @_coconut_match_params('0 spec', {"spec": '_coconut.typing.Union[Spec, (_coconut.typing.Callable[[], Spec])]', "return": '_coconut.typing.Sequence[SpecItem]'})  #49 (line in Coconut source)
    def runSpec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
        """
    runSpec :: Spec' a -> [SpecItem]
    """  #49 (line in Coconut source)
        while True:  #49 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
            if not _coconut_match_check_0:  #54 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #54 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, Writer):  #54 (line in Coconut source)
                        _coconut_match_set_name_spec = _coconut_match_temp_0  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    spec = _coconut_match_set_name_spec  #54 (line in Coconut source)

                    return T.cast(T.Any, execWriter(spec))  #54 (line in Coconut source)

            if not _coconut_match_check_0:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #55 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_1  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    spec = _coconut_match_set_name_spec  #55 (line in Coconut source)

                    try:  #55 (line in Coconut source)
                        _coconut_tre_check_0 = runSpec is _coconut_recursive_func_0  #55 (line in Coconut source)
                    except _coconut.NameError:  #55 (line in Coconut source)
                        _coconut_tre_check_0 = False  #55 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #55 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (spec(),), {}  #55 (line in Coconut source)
                        continue  #55 (line in Coconut source)
                    else:  #55 (line in Coconut source)
                        return _coconut_tail_call_of(runSpec)(spec())  #55 (line in Coconut source)




            if _coconut_match_check_0 is False:  #49 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def runSpec', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
            return None  #49 (line in Coconut source)

    _coconut_recursive_func_0 = runSpec  #49 (line in Coconut source)



def observers(items: _coconut.typing.Iterable[SpecItem]) -> T.List[Observer]:  #58 (line in Coconut source)
    """
    observers :: [SpecItem] -> [Observer]
    """  #61 (line in Coconut source)
    return [x for x in items if (_coconut.isinstance)(x, Observer)]  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observers)  #58 (line in Coconut source)


def triggers(items: _coconut.typing.Iterable[SpecItem]) -> T.List[Trigger]:  #65 (line in Coconut source)
    """
    triggers :: [SpecItem] -> [Trigger]
    """  #68 (line in Coconut source)
    return [x for x in items if (_coconut.isinstance)(x, Trigger)]  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(triggers)  #65 (line in Coconut source)


def properties(items: _coconut.typing.Iterable[SpecItem]) -> T.List[Property]:  #72 (line in Coconut source)
    """
    properties :: [SpecItem] -> [Property]
    """  #75 (line in Coconut source)
    return [x for x in items if (_coconut.isinstance)(x, Property)]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(properties)  #72 (line in Coconut source)


def observer(name: str, stream: Stream[T.Any]) -> Writer[_coconut.typing.Sequence[SpecItem], Unit]:  #79 (line in Coconut source)
    """
    observer :: Typed a => String -> Stream a -> Spec
    -- a stream to show when the specification is interpreted
    """  #83 (line in Coconut source)
    return T.cast(T.Any, tell([Observer(name, stream),]))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observer)  #79 (line in Coconut source)


def trigger(  #87 (line in Coconut source)
    name: str,  #88 (line in Coconut source)
    guard: _coconut.typing.Union[Stream[bool], bool],  #89 (line in Coconut source)
    args: _coconut.typing.Iterable[Stream[T.Any]]=()  #90 (line in Coconut source)
    ) -> Writer[_coconut.typing.Sequence[SpecItem], Unit]:  #91 (line in Coconut source)
    """
    trigger :: String -> Stream Bool -> [Arg] -> Spec
    -- a function in C to call, with these arguments, at each step when the guard is true
    """  #95 (line in Coconut source)
    return T.cast(T.Any, tell([Trigger(name, asStream(bool, guard), tuple(args)),]))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trigger)  #87 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #99 (line in Coconut source)

def arg(stream: Stream[_coconut_typevar_A_0]) -> Stream[_coconut_typevar_A_0]:  #99 (line in Coconut source)
    """
    arg :: Typed a => Stream a -> Arg
    -- (a list can have streams of any types in Coconut, so this isn't needed)
    """  #103 (line in Coconut source)
    return stream  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arg)  #99 (line in Coconut source)


def prop(name: str, what: Prop) -> Writer[_coconut.typing.Sequence[SpecItem], PropRef]:  #107 (line in Coconut source)
    """
    prop :: String -> Prop a -> Writer [SpecItem] (PropRef a)
    -- something that should be true
    """  #111 (line in Coconut source)
    return T.cast(T.Any, tell([Property(name, what),]).__fmap__(lambda _: PropRef(name)))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop)  #107 (line in Coconut source)


def forAll(stream: Stream[bool]) -> Prop:  #115 (line in Coconut source)
    """
    forAll :: Stream Bool -> Prop Universal
    -- it's true at every step
    """  #119 (line in Coconut source)
    return Forall(stream)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #115 (line in Coconut source)


def exists(stream: Stream[bool]) -> Prop:  #123 (line in Coconut source)
    """
    exists :: Stream Bool -> Prop Existential
    -- it's true at some step
    """  #127 (line in Coconut source)
    return Exists(stream)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #123 (line in Coconut source)


def extractProp(what: Prop) -> Stream[bool]:  #131 (line in Coconut source)
    """
    extractProp :: Prop a -> Stream Bool
    """  #134 (line in Coconut source)
    return what.propStream  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractProp)  #131 (line in Coconut source)


if TYPE_CHECKING:  #138 (line in Coconut source)
    def notProp(what: Prop) -> Prop:  #138 (line in Coconut source)
        """
    not :: Negatable a b => a -> b
    -- a property isn't always true if it's false at some step
    """  #138 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #138 (line in Coconut source)
            if _coconut.isinstance(what, Forall) or _coconut.isinstance(what, Exists):  #138 (line in Coconut source)
                pass  #138 (line in Coconut source)
            else:  #138 (line in Coconut source)
                _coconut.match_must_be_total(what)  #138 (line in Coconut source)
        if _coconut.isinstance(what, Forall):  #144 (line in Coconut source)
            _coconut_case_stream_0 = what.propStream  #144 (line in Coconut source)
            return Exists(not_(_coconut_case_stream_0))  #144 (line in Coconut source)
        if _coconut.isinstance(what, Exists):  #145 (line in Coconut source)
            _coconut_case_stream_1 = what.propStream  #145 (line in Coconut source)
            return Forall(not_(_coconut_case_stream_1))  #145 (line in Coconut source)


        raise _coconut.NotImplementedError  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    @_coconut_match_params('1 what', {"what": 'Prop', "return": 'Prop'})  #138 (line in Coconut source)
    def notProp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)
        """
    not :: Negatable a b => a -> b
    -- a property isn't always true if it's false at some step
    """  #138 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #138 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
        if not _coconut_match_check_1:  #144 (line in Coconut source)
            if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Forall):  #144 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Forall and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Forall, 'Forall', 1)  #144 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_stream = _coconut_match_temp_3[0]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #144 (line in Coconut source)

                return Exists(not_(stream))  #144 (line in Coconut source)

        if not _coconut_match_check_1:  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Exists):  #145 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Exists and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Exists, 'Exists', 1)  #145 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_stream = _coconut_match_temp_5[0]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_match_check_1:  #145 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #145 (line in Coconut source)

                return Forall(not_(stream))  #145 (line in Coconut source)



        if _coconut_match_check_1 is False:  #138 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def notProp', _coconut_match_args, _coconut_match_kwargs)  #138 (line in Coconut source)




__all__ = [  #148 (line in Coconut source)
    "arg",  #149 (line in Coconut source)
    "Arg",  #150 (line in Coconut source)
    "Exists",  #151 (line in Coconut source)
    "exists",  #152 (line in Coconut source)
    "extractProp",  #153 (line in Coconut source)
    "Forall",  #154 (line in Coconut source)
    "forAll",  #155 (line in Coconut source)
    "notProp",  #156 (line in Coconut source)
    "Observer",  #157 (line in Coconut source)
    "observer",  #158 (line in Coconut source)
    "observers",  #159 (line in Coconut source)
    "Prop",  #160 (line in Coconut source)
    "prop",  #161 (line in Coconut source)
    "properties",  #162 (line in Coconut source)
    "Property",  #163 (line in Coconut source)
    "PropRef",  #164 (line in Coconut source)
    "runSpec",  #165 (line in Coconut source)
    "Spec",  #166 (line in Coconut source)
    "SpecItem",  #167 (line in Coconut source)
    "Trigger",  #168 (line in Coconut source)
    "trigger",  #169 (line in Coconut source)
    "triggers"]  #170 (line in Coconut source)
