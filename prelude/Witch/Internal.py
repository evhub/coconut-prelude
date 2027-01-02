#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4b774fe3

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Witch/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Witch.Internal: how conversions are declared and found, and the rules for the types that
there are too many of to list (numbers and newtypes).
"""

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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from fractions import Fraction as _Fraction  #7 (line in Coconut source)

from prelude.typevars import TypeForm  #9 (line in Coconut source)
from prelude.util import field_types  #10 (line in Coconut source)
from prelude.util import type_parts  #10 (line in Coconut source)
from prelude.util import unalias  #10 (line in Coconut source)
from prelude.base.deriving import _union_of  #11 (line in Coconut source)
from prelude.base.deriving import constructors_of  #11 (line in Coconut source)
from prelude.base.newtype import Wrapper  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Exception import LossOfPrecision  #15 (line in Coconut source)
from prelude.Control.Exception import Overflow  #15 (line in Coconut source)
from prelude.Control.Exception import Underflow  #15 (line in Coconut source)
from prelude.Data.Bifunctor import first  #16 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #17 (line in Coconut source)
from prelude.Data.Int import FixedInt  #18 (line in Coconut source)
from prelude.Data.Typeable import typeRep  #19 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #20 (line in Coconut source)


class TryFromException(Exception):  #23 (line in Coconut source)
    """
    data TryFromException source target
      = TryFromException source (Maybe SomeException)
    -- a conversion that failed: what was converted, the type that it should have been
    --  converted to, and why it failed, if anything said so
    """  #29 (line in Coconut source)

    def __init__(  #31 (line in Coconut source)
        self,  #32 (line in Coconut source)
        source: T.Any,  #33 (line in Coconut source)
        target: T.Any,  #34 (line in Coconut source)
        exception: Maybe[BaseException]=nothing  #35 (line in Coconut source)
        ) -> None:  #36 (line in Coconut source)
        super().__init__(source, target, exception)  #37 (line in Coconut source)
        self.source = source  # NOQA (an exception's fields)  #38 (line in Coconut source)
        self.target = target  # NOQA (an exception's fields)  #39 (line in Coconut source)
        self.exception = exception  # NOQA (an exception's fields)  #40 (line in Coconut source)


    def __str__(self) -> str:  #42 (line in Coconut source)
        reason = "".join([f": {exc}" for exc in self.exception])  #43 (line in Coconut source)
        return f"can't convert {show(self.source)} to {show(typeRep(self.target))}{reason}"  #44 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #44 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #44 (line in Coconut source)

def withSource(x: T.Any, exc: TryFromException) -> TryFromException:  #47 (line in Coconut source)
    """
    withSource :: newSource -> TryFromException oldSource target -> TryFromException newSource target
    """  #50 (line in Coconut source)
    return TryFromException(x, exc.target, exc.exception)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSource)  #47 (line in Coconut source)


def withTarget(tp: T.Any, exc: TryFromException) -> TryFromException:  #54 (line in Coconut source)
    """
    withTarget :: TryFromException source oldTarget -> TryFromException source newTarget
    -- the new target is given first
    """  #58 (line in Coconut source)
    return TryFromException(exc.source, tp, exc.exception)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTarget)  #54 (line in Coconut source)


class _coconut_union__Conversion(_coconut.union_base):  #62 (line in Coconut source)
    """
    A way to convert values of one type to another: always, or only some of them, with a
    function that returns a Maybe, or an Either with an exception.
    """  #66 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    if TYPE_CHECKING:  #62 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Always], _coconut.typing.Type[Sometimes]], ...]]'  #62 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Conversion]]'  #62 (line in Coconut source)
    else:  #62 (line in Coconut source)
        _coconut_union_variants = ('Always', 'Sometimes')  #62 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Conversion = _coconut.class_named(_coconut_py_str('_Conversion'))(_coconut_union__Conversion)  #62 (line in Coconut source)
class Always(_coconut_union__Conversion, _coconut.NamedTuple("Always", [("convert", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('convert',)  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        convert: _coconut.typing.Callable[[T.Any], T.Any]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (convert,) = _coconut.data_field_getters(1)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('convert',))  #67 (line in Coconut source)
class Sometimes(_coconut_union__Conversion, _coconut.NamedTuple("Sometimes", [("tryConvert", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('tryConvert',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        tryConvert: _coconut.typing.Callable[[T.Any], T.Any]  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tryConvert,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tryConvert',))  #68 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    _Conversion: _coconut.typing.TypeAlias = Always | Sometimes  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    _coconut_union__Conversion.__union_variants__ = (Always, Sometimes)  #62 (line in Coconut source)
    _coconut_union__Conversion.__union__ = _coconut_union__Conversion  #62 (line in Coconut source)
    _Conversion = _coconut_union__Conversion  #62 (line in Coconut source)

_declared: T.Dict[(_coconut.typing.Tuple[T.Any, T.Any]), _Conversion] = {}  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


def _class_of(tp: T.Any) -> T.Any:  #74 (line in Coconut source)
    """A type without its arguments, which values don't have at runtime."""  #75 (line in Coconut source)
    return type_parts(tp)[0]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_class_of)  #74 (line in Coconut source)


def declare(source: T.Any, target: T.Any, conversion: _Conversion) -> None:  #79 (line in Coconut source)
    _declared.update({(_class_of(source), _class_of(target)): conversion})  # NOQA (declaring an instance is the point)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(declare)  #79 (line in Coconut source)


def _types_of(func: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #83 (line in Coconut source)
    """The types of a function's argument and its result."""  #84 (line in Coconut source)
    types = (list)(T.get_type_hints(func).values())  #85 (line in Coconut source)
    if len(types) != 2:  #86 (line in Coconut source)
        raise TypeError(  #87 (line in Coconut source)
            f"a conversion is a function of one argument, with a type for it and for the result, unlike {func}")  #88 (line in Coconut source)
    return (types[0], types[1])  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types_of)  #83 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #93 (line in Coconut source)

def From(func: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_A_0]) -> _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_A_0]:  #93 (line in Coconut source)
    """
    class From source target where { from :: source -> target }
    -- a decorator that declares an instance, a conversion that always works. The types are
    --  those in the function's annotations:
    --      @From
    --      def nameToText(name: Name) -> str = name.text
    """  #100 (line in Coconut source)
    declare(*_types_of(func), Always(func))  #101 (line in Coconut source)
    return func  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(From)  #93 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #105 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #105 (line in Coconut source)

def TryFrom(func: _coconut.typing.Callable[[_coconut_typevar_S_1], _coconut_typevar_A_1]) -> _coconut.typing.Callable[[_coconut_typevar_S_1], _coconut_typevar_A_1]:  #105 (line in Coconut source)
    """
    class TryFrom source target where
      tryFrom :: source -> Either (TryFromException source target) target
    -- a decorator that declares a conversion that can fail, by a function that returns a
    --  Maybe, or an Either with an exception on its left (as with Haskell's maybeTryFrom
    --  and eitherTryFrom):
    --      @TryFrom
    --      def textToName(text: str) -> Maybe[Name] = Just(Name(text)) if text else nothing
    """  #114 (line in Coconut source)
    source, result = _types_of(func)  #115 (line in Coconut source)
    declare(source, _result_type(result), Sometimes(func))  #116 (line in Coconut source)
    return func  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(TryFrom)  #105 (line in Coconut source)


def _result_type(tp: T.Any) -> T.Any:  #120 (line in Coconut source)
    cls, args = type_parts(tp)  #121 (line in Coconut source)
    if cls not in (Maybe, Either) or not args:  #122 (line in Coconut source)
        raise TypeError(  #123 (line in Coconut source)
            f"a conversion that can fail returns a Maybe[...] or an Either[..., ...], not {tp}")  #124 (line in Coconut source)
    return args[-1]  #126 (line in Coconut source)


# Finding a conversion:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_type)  #120 (line in Coconut source)


def _classes(x: T.Any) -> T.Tuple[type, ...]:  #132 (line in Coconut source)
    """The classes whose conversions x has. (Haskell's Bool isn't a number.)"""  #133 (line in Coconut source)
    return (bool,) if (_coconut.isinstance)(x, bool) else type(x).__mro__  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classes)  #132 (line in Coconut source)


def _is_number(x: T.Any) -> bool:  #137 (line in Coconut source)
    return (isinstance)(x, (int, float, complex, _Fraction)) and not (_coconut.isinstance)(x, bool)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_number)  #137 (line in Coconut source)


def _is_already(x: T.Any, cls: T.Any) -> bool:  #141 (line in Coconut source)
    """Whether x is of the type cls as it is (an Int8 isn't an int in Haskell)."""  #142 (line in Coconut source)
    return type(x) is cls or ((_coconut.isinstance)(  #143 (line in Coconut source)
        cls, type) and (isinstance)(  #144 (line in Coconut source)
        x, cls) and not (isinstance)(  #145 (line in Coconut source)
        x, (int, float, complex, _Fraction)))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_already)  #141 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _conversion(tp: T.Any, x: T.Any) -> Maybe[_Conversion]:  #150 (line in Coconut source)
    """How x is converted to tp, if there's a way."""  #151 (line in Coconut source)
    cls = _class_of(tp)  #152 (line in Coconut source)
    if (_is_already)(x, cls):  #153 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Always(ident))  #154 (line in Coconut source)
    declared = [  #155 (line in Coconut source)
        _declared[source, cls] for source in _classes(x) if (source, cls) in _declared]  #156 (line in Coconut source)
    if declared:  #158 (line in Coconut source)
        return _coconut_tail_call_of(Just)(declared[0])  #159 (line in Coconut source)
    if (  #160 (line in Coconut source)
        _is_number(x)  #161 (line in Coconut source)
        and (_coconut.isinstance)(cls, type) and  #162 (line in Coconut source)
        (issubclass)(cls, _NUMBERS)  #163 (line in Coconut source)
        and cls is not bool):  #164 (line in Coconut source)
        return _coconut_tail_call_of(_between_numbers)(type(x), cls)  #166 (line in Coconut source)
    return _coconut_tail_call_of(_newtype)(tp, cls, x)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conversion)  #150 (line in Coconut source)


if TYPE_CHECKING:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def _newtype(tp: T.Any, cls: T.Any, x: T.Any) -> Maybe[_Conversion]:  #170 (line in Coconut source)
        """Into a newtype from what it wraps, or back."""  #170 (line in Coconut source)

        _coconut_case_item_0 = cls  #173 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #173 (line in Coconut source)
        if _coconut.bool():  #177 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #177 (line in Coconut source)
            _coconut_case_tp_0 = tp  #177 (line in Coconut source)
            _coconut_case_cls_0 = _coconut_case_item_0  #177 (line in Coconut source)
            _coconut_case_x_0 = x  #177 (line in Coconut source)
            if (issubclass)(_coconut_case_cls_0, Wrapper) and _fits(_coconut_case_x_0, _wrapped(_coconut_case_tp_0, _coconut_case_cls_0)):  #177 (line in Coconut source)
                return Just(Always(_coconut_case_cls_0))  #178 (line in Coconut source)
        _coconut_case_item_1 = x  #179 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #179 (line in Coconut source)
        if _coconut.bool():  #179 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #179 (line in Coconut source)
            _coconut_case_cls_1 = cls  #179 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_1  #179 (line in Coconut source)
            if (_is_already)(_coconut_case_x_1.unwrap(), _coconut_case_cls_1):  #179 (line in Coconut source)
                return Just(  #179 (line in Coconut source)
                    Always(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap"))))  #180 (line in Coconut source)
        return nothing  #182 (line in Coconut source)


else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('0 tp, cls, x', {"tp": 'T.Any', "cls": 'T.Any', "x": 'T.Any', "return": 'Maybe[_Conversion]'})  #170 (line in Coconut source)
    def _newtype(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)
        """Into a newtype from what it wraps, or back."""  #170 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #170 (line in Coconut source)
        if not _coconut_match_check_0:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("cls" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #173 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cls")  #173 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #173 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #173 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #173 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, type):  #173 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_1  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_0 = True  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #173 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #173 (line in Coconut source)
                x = _coconut_match_set_name_x  #173 (line in Coconut source)
                if (issubclass)(cls, Wrapper) and _fits(x, _wrapped(tp, cls)):  #177 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Always(cls))  #178 (line in Coconut source)
                else:  #177 (line in Coconut source)
                    _coconut_match_check_0 = False  #173 (line in Coconut source)

        if not _coconut_match_check_0:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("cls" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cls")  #179 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #179 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_match_temp_3  #179 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, Wrapper):  #179 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_0 = True  #179 (line in Coconut source)
            if _coconut_match_check_0:  #179 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #179 (line in Coconut source)
                x = _coconut_match_set_name_x  #179 (line in Coconut source)
                if (_is_already)(x.unwrap(), cls):  #179 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(  #179 (line in Coconut source)
                        Always(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap"))))  #180 (line in Coconut source)
                else:  #179 (line in Coconut source)
                    _coconut_match_check_0 = False  #179 (line in Coconut source)

        if not _coconut_match_check_0:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 3:  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)

                return nothing  #182 (line in Coconut source)



        if _coconut_match_check_0 is False:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _newtype', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)




@_coconut_tco  #185 (line in Coconut source)
def _wrapped(tp: T.Any, cls: T.Any) -> T.Any:  #185 (line in Coconut source)
    """The type of what a newtype wraps."""  #186 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(next, {1: T.Any}, 2, ())))(  #187 (line in Coconut source)
        (iter)(  #189 (line in Coconut source)
        field_types(cls, type_parts(tp)[1]).values()))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #185 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _fits(x: T.Any, tp: T.Any) -> bool:  #194 (line in Coconut source)
    """Whether x could be of the type tp, as far as its class says."""  #195 (line in Coconut source)
    cls = _class_of(tp)  #196 (line in Coconut source)
    if cls in (T.Any, object):  #197 (line in Coconut source)
        return True  #197 (line in Coconut source)
    if not (_coconut.isinstance)(cls, type):  #197 (line in Coconut source)
        return True  #197 (line in Coconut source)
    return _coconut_tail_call_of((_is_already))(x, cls)  #197 (line in Coconut source)


# Numbers:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits)  #194 (line in Coconut source)


_NUMBERS = (int, float, complex, _Fraction)  #202 (line in Coconut source)

#: -- the largest int below which each one is a float too
_MAX_FLOAT = 2**53 - 1  #205 (line in Coconut source)


if TYPE_CHECKING:  #208 (line in Coconut source)
    def _bounds(tp: type) -> (_coconut.typing.Tuple[float, float]):  #208 (line in Coconut source)
        """The least and the greatest value of a type of ints."""  #208 (line in Coconut source)

        if _coconut.bool():  #211 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #211 (line in Coconut source)
            return (int(_coconut_case_tp_1.__minBound__()), int(_coconut_case_tp_1.__maxBound__()))  #211 (line in Coconut source)
        if _coconut.bool():  #212 (line in Coconut source)
            _coconut_case_tp_2 = _coconut_sentinel  #212 (line in Coconut source)
            return (0, float("inf"))  #212 (line in Coconut source)
        return (-float("inf"), float("inf"))  #213 (line in Coconut source)


else:  #208 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'type', "return": '(_coconut.typing.Tuple[float, float])'})  #208 (line in Coconut source)
    def _bounds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)
        """The least and the greatest value of a type of ints."""  #208 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #208 (line in Coconut source)
        if not _coconut_match_check_1:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #211 (line in Coconut source)
                if (issubclass)(_coconut_match_temp_5, FixedInt):  #211 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_5  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_1 = True  #211 (line in Coconut source)
            if _coconut_match_check_1:  #211 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #211 (line in Coconut source)

                return (int(tp.__minBound__()), int(tp.__maxBound__()))  #211 (line in Coconut source)

        if not _coconut_match_check_1:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #212 (line in Coconut source)
                if (issubclass)(_coconut_match_temp_6, Natural):  #212 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_6  #212 (line in Coconut source)
                    if not _coconut_match_kwargs:  #212 (line in Coconut source)
                        _coconut_match_check_1 = True  #212 (line in Coconut source)
            if _coconut_match_check_1:  #212 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #212 (line in Coconut source)

                return (0, float("inf"))  #212 (line in Coconut source)

        if not _coconut_match_check_1:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 1:  #213 (line in Coconut source)
                if not _coconut_match_kwargs:  #213 (line in Coconut source)
                    _coconut_match_check_1 = True  #213 (line in Coconut source)
            if _coconut_match_check_1:  #213 (line in Coconut source)

                return (-float("inf"), float("inf"))  #213 (line in Coconut source)



        if _coconut_match_check_1 is False:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bounds', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)




def _within(inner: (_coconut.typing.Tuple[float, float]), outer: (_coconut.typing.Tuple[float, float])) -> bool:  #216 (line in Coconut source)
    return outer[0] <= inner[0] and inner[1] <= outer[1]  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #216 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _in_float(n: int) -> Either[Exception, float]:  #220 (line in Coconut source)
    if n < -_MAX_FLOAT:  #222 (line in Coconut source)
        return _coconut_tail_call_of(Left)(Underflow())  #221 (line in Coconut source)
    if n > _MAX_FLOAT:  #224 (line in Coconut source)
        return _coconut_tail_call_of(Left)(Overflow())  #223 (line in Coconut source)
    return _coconut_tail_call_of(Right)(float(n))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_float)  #220 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _in_ints(tp: T.Any, n: int) -> _coconut.typing.Union[Either[Exception, T.Any], Maybe[T.Any]]:  #229 (line in Coconut source)
    low, high = _bounds(tp)  #230 (line in Coconut source)
    if low <= n <= high:  #232 (line in Coconut source)
        return _coconut_tail_call_of(Just)(tp(n))  #232 (line in Coconut source)
    if (issubclass)(tp, Natural):  #233 (line in Coconut source)
        return _coconut_tail_call_of(Left)(Underflow())  #233 (line in Coconut source)
    return nothing  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_ints)  #229 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def _float_to_fraction(x: float) -> Either[Exception, _Fraction]:  #238 (line in Coconut source)
    """The fraction that x is written as: 0.1 is 1/10."""  #239 (line in Coconut source)
    if x != x:  #241 (line in Coconut source)
        return _coconut_tail_call_of(Left)(LossOfPrecision())  #241 (line in Coconut source)
    if x == float("inf"):  #242 (line in Coconut source)
        return _coconut_tail_call_of(Left)(Overflow())  #242 (line in Coconut source)
    if x == -float("inf"):  #243 (line in Coconut source)
        return _coconut_tail_call_of(Left)(Underflow())  #243 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_Fraction(repr(x)))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_to_fraction)  #238 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _float_to_int(x: float) -> T.Any:  #248 (line in Coconut source)
    _coconut_case_match_to_0 = tryVia(_Fraction, int, x)  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_sentinel  #249 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #249 (line in Coconut source)
    if TYPE_CHECKING:  #249 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #249 (line in Coconut source)
        _coconut_match_set_name_n = _coconut.unmatched  #249 (line in Coconut source)
        n = _coconut.unmatched  #249 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #249 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #249 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_7[0]  #249 (line in Coconut source)
            _coconut_case_match_check_0 = True  #249 (line in Coconut source)
    if _coconut_case_match_check_0:  #249 (line in Coconut source)
        n = _coconut_match_set_name_n  #249 (line in Coconut source)
    if _coconut_case_match_check_0 and not (n < -_MAX_FLOAT):  #249 (line in Coconut source)
        _coconut_case_match_check_0 = False  #249 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #249 (line in Coconut source)
        if TYPE_CHECKING:  #249 (line in Coconut source)
            assert n < -_MAX_FLOAT  #249 (line in Coconut source)
        return _coconut_tail_call_of(Left)(Underflow())  #249 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #250 (line in Coconut source)
        if TYPE_CHECKING:  #250 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #250 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #250 (line in Coconut source)
            n = _coconut.unmatched  #250 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_match_temp_7 is _coconut_case_match_to_0 or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #250 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #250 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #250 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_8[0]  #250 (line in Coconut source)
                _coconut_case_match_check_0 = True  #250 (line in Coconut source)
        if _coconut_case_match_check_0:  #250 (line in Coconut source)
            n = _coconut_match_set_name_n  #250 (line in Coconut source)
        if _coconut_case_match_check_0 and not (n > _MAX_FLOAT):  #250 (line in Coconut source)
            _coconut_case_match_check_0 = False  #250 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                assert n > _MAX_FLOAT  #250 (line in Coconut source)
            return _coconut_tail_call_of(Left)(Overflow())  #250 (line in Coconut source)
    if TYPE_CHECKING:  #251 (line in Coconut source)
        result = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #251 (line in Coconut source)
        n = _coconut_sentinel  #251 (line in Coconut source)
    result = _coconut_case_match_to_0  #251 (line in Coconut source)
    return result  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_to_int)  #248 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _fraction_to_float(x: _Fraction) -> float:  #254 (line in Coconut source)
    return _coconut_tail_call_of(safe_call(float, x)  #255 (line in Coconut source)
        .expect_error(OverflowError)  #256 (line in Coconut source)
        .result_or)(float("inf") if x > 0 else -float("inf"))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fraction_to_float)  #254 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _whole(x: _Fraction) -> Maybe[int]:  #261 (line in Coconut source)
    if x.denominator == 1:  #262 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x.numerator)  #262 (line in Coconut source)
    return nothing  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #261 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def _in_fixed(tp: T.Any, x: _Fraction) -> Maybe[T.Any]:  #265 (line in Coconut source)
    fixed = tp(x)  #266 (line in Coconut source)
    if _Fraction(fixed) == x:  #267 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fixed)  #267 (line in Coconut source)
    return nothing  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_fixed)  #265 (line in Coconut source)


if TYPE_CHECKING:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    def _between_numbers(source: T.Any, target: T.Any) -> Maybe[_Conversion]:  #270 (line in Coconut source)
        """The conversion from one type of numbers to another."""  #270 (line in Coconut source)

        _coconut_case_item_2 = source  #273 (line in Coconut source)
        _coconut_case_item_3 = target  #273 (line in Coconut source)
        if _coconut.bool():  #273 (line in Coconut source)
            _coconut_case_source_0 = _coconut_case_target_0 = _coconut_sentinel  #273 (line in Coconut source)
            return Just(  #273 (line in Coconut source)
                Always(_coconut_case_target_0) if  #274 (line in Coconut source)
                (_within)(_bounds(_coconut_case_source_0), _bounds(_coconut_case_target_0))  #275 (line in Coconut source)
                else Sometimes(_coconut_partial(_in_ints, _coconut_case_target_0)))  #276 (line in Coconut source)
        _coconut_case_item_4 = source  #278 (line in Coconut source)
        if _coconut.bool():  #278 (line in Coconut source)
            _coconut_case_source_1 = _coconut_case_target_1 = _coconut_sentinel  #278 (line in Coconut source)
            if _coconut_case_target_1 is float:  #278 (line in Coconut source)
                return Just(  #278 (line in Coconut source)
                    Always(float)  #279 (line in Coconut source)
                    if (_within)(_bounds(_coconut_case_source_1), (-_MAX_FLOAT, _MAX_FLOAT))  #280 (line in Coconut source)
                    else Sometimes(_in_float))  #281 (line in Coconut source)
        _coconut_case_item_5 = source  #283 (line in Coconut source)
        if _coconut.bool():  #283 (line in Coconut source)
            _coconut_case_source_2 = _coconut_case_target_2 = _coconut_sentinel  #283 (line in Coconut source)
            if _coconut_case_target_2 is _Fraction:  #283 (line in Coconut source)
                return Just(  #283 (line in Coconut source)
                    Always(_Fraction))  #284 (line in Coconut source)
        _coconut_case_item_6 = target  #286 (line in Coconut source)
        if _coconut.bool():  #286 (line in Coconut source)
            _coconut_case_source_3 = _coconut_case_target_3 = _coconut_sentinel  #286 (line in Coconut source)
            if _coconut_case_source_3 is int:  #286 (line in Coconut source)
                return Just(Always(_coconut_case_target_3))  #286 (line in Coconut source)
        _coconut_case_source_4 = _coconut_case_target_4 = _coconut_sentinel  #287 (line in Coconut source)
        if _coconut_case_source_4 is float and _coconut_case_target_4 is int:  #287 (line in Coconut source)
            return Just(  #287 (line in Coconut source)
                Sometimes(_float_to_int))  #288 (line in Coconut source)
        _coconut_case_item_7 = target  #290 (line in Coconut source)
        if _coconut.bool():  #290 (line in Coconut source)
            _coconut_case_source_5 = _coconut_case_target_5 = _coconut_sentinel  #290 (line in Coconut source)
            if _coconut_case_source_5 is float:  #290 (line in Coconut source)
                return Just(  #290 (line in Coconut source)
                    Sometimes(_coconut_partial(tryVia, int, _coconut_case_target_5)))  #291 (line in Coconut source)
        _coconut_case_source_6 = _coconut_case_target_6 = _coconut_sentinel  #293 (line in Coconut source)
        if _coconut_case_source_6 is float and _coconut_case_target_6 is _Fraction:  #293 (line in Coconut source)
            return Just(  #293 (line in Coconut source)
                Sometimes(_float_to_fraction))  #294 (line in Coconut source)
        _coconut_case_source_7 = _coconut_case_target_7 = _coconut_sentinel  #296 (line in Coconut source)
        if _coconut_case_source_7 is float and _coconut_case_target_7 is complex:  #296 (line in Coconut source)
            return Just(Always(complex))  #296 (line in Coconut source)
        _coconut_case_source_8 = _coconut_case_target_8 = _coconut_sentinel  #297 (line in Coconut source)
        if _coconut_case_source_8 is complex and _coconut_case_target_8 is float:  #297 (line in Coconut source)
            return Just(  #297 (line in Coconut source)
                Sometimes(lambda z: Just(z.real) if z.imag == 0 else nothing))  #298 (line in Coconut source)
        _coconut_case_source_9 = _coconut_case_target_9 = _coconut_sentinel  #300 (line in Coconut source)
        if _coconut_case_source_9 is _Fraction and _coconut_case_target_9 is float:  #300 (line in Coconut source)
            return Just(  #300 (line in Coconut source)
                Always(_fraction_to_float))  #301 (line in Coconut source)
        _coconut_case_item_8 = target  #303 (line in Coconut source)
        if _coconut.bool():  #303 (line in Coconut source)
            _coconut_case_source_10 = _coconut_case_target_10 = _coconut_sentinel  #303 (line in Coconut source)
            if _coconut_case_source_10 is _Fraction:  #303 (line in Coconut source)
                return Just(  #303 (line in Coconut source)
                    Sometimes(_coconut_partial(_in_fixed, _coconut_case_target_10)))  #304 (line in Coconut source)
        _coconut_case_item_9 = source  #306 (line in Coconut source)
        if _coconut.bool():  #306 (line in Coconut source)
            _coconut_case_source_11 = _coconut_case_target_11 = _coconut_sentinel  #306 (line in Coconut source)
            if _coconut_case_target_11 is _Fraction:  #306 (line in Coconut source)
                return Just(  #306 (line in Coconut source)
                    Always(_Fraction))  #307 (line in Coconut source)
        _coconut_case_item_10 = source  #309 (line in Coconut source)
        if _coconut.bool():  #309 (line in Coconut source)
            _coconut_case_source_12 = _coconut_case_target_12 = _coconut_sentinel  #309 (line in Coconut source)
            if _coconut_case_target_12 is int:  #309 (line in Coconut source)
                return Just(  #309 (line in Coconut source)
                    Sometimes(_whole))  #310 (line in Coconut source)
        return nothing  #312 (line in Coconut source)


# Converting:


else:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    @_coconut_match_params('0 source, target', {"source": 'T.Any', "target": 'T.Any', "return": 'Maybe[_Conversion]'})  #270 (line in Coconut source)
    def _between_numbers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)
        """The conversion from one type of numbers to another."""  #270 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #270 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #270 (line in Coconut source)
        if not _coconut_match_check_2:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #273 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #273 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #273 (line in Coconut source)
                if (_coconut.issubclass)(_coconut_match_temp_9, int):  #273 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_9  #273 (line in Coconut source)
                    if (_coconut.issubclass)(_coconut_match_temp_10, int):  #273 (line in Coconut source)
                        _coconut_match_set_name_target = _coconut_match_temp_10  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_2 = True  #273 (line in Coconut source)
            if _coconut_match_check_2:  #273 (line in Coconut source)
                source = _coconut_match_set_name_source  #273 (line in Coconut source)
                target = _coconut_match_set_name_target  #273 (line in Coconut source)

                return _coconut_tail_call_of(Just)(  #273 (line in Coconut source)
                    Always(target)  #274 (line in Coconut source)
                    if (_within)(_bounds(source), _bounds(target))  #275 (line in Coconut source)
                    else Sometimes(_coconut_partial(_in_ints, target)))  #276 (line in Coconut source)

        if not _coconut_match_check_2:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #278 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #278 (line in Coconut source)
                if (_coconut.issubclass)(_coconut_match_temp_11, int):  #278 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_11  #278 (line in Coconut source)
                    _coconut_match_set_name_target = _coconut_match_temp_12  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_2 = True  #278 (line in Coconut source)
            if _coconut_match_check_2:  #278 (line in Coconut source)
                source = _coconut_match_set_name_source  #278 (line in Coconut source)
                target = _coconut_match_set_name_target  #278 (line in Coconut source)
                if target is float:  #278 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(  #278 (line in Coconut source)
                        Always(float)  #279 (line in Coconut source)
                        if (_within)(_bounds(source), (-_MAX_FLOAT, _MAX_FLOAT))  #280 (line in Coconut source)
                        else Sometimes(_in_float))  #281 (line in Coconut source)
                else:  #278 (line in Coconut source)
                    _coconut_match_check_2 = False  #278 (line in Coconut source)

        if not _coconut_match_check_2:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #283 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #283 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #283 (line in Coconut source)
                if (_coconut.issubclass)(_coconut_match_temp_13, int):  #283 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_13  #283 (line in Coconut source)
                    _coconut_match_set_name_target = _coconut_match_temp_14  #283 (line in Coconut source)
                    if not _coconut_match_kwargs:  #283 (line in Coconut source)
                        _coconut_match_check_2 = True  #283 (line in Coconut source)
            if _coconut_match_check_2:  #283 (line in Coconut source)
                source = _coconut_match_set_name_source  #283 (line in Coconut source)
                target = _coconut_match_set_name_target  #283 (line in Coconut source)
                if target is _Fraction:  #283 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(  #283 (line in Coconut source)
                        Always(_Fraction))  #284 (line in Coconut source)
                else:  #283 (line in Coconut source)
                    _coconut_match_check_2 = False  #283 (line in Coconut source)

        if not _coconut_match_check_2:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #286 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #286 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #286 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_15  #286 (line in Coconut source)
                if (issubclass)(_coconut_match_temp_16, Fixed):  #286 (line in Coconut source)
                    _coconut_match_set_name_target = _coconut_match_temp_16  #286 (line in Coconut source)
                    if not _coconut_match_kwargs:  #286 (line in Coconut source)
                        _coconut_match_check_2 = True  #286 (line in Coconut source)
            if _coconut_match_check_2:  #286 (line in Coconut source)
                source = _coconut_match_set_name_source  #286 (line in Coconut source)
                target = _coconut_match_set_name_target  #286 (line in Coconut source)
                if source is int:  #286 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Always(target))  #286 (line in Coconut source)
                else:  #286 (line in Coconut source)
                    _coconut_match_check_2 = False  #286 (line in Coconut source)

        if not _coconut_match_check_2:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #287 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #287 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_17  #287 (line in Coconut source)
                _coconut_match_set_name_target = _coconut_match_temp_18  #287 (line in Coconut source)
                if not _coconut_match_kwargs:  #287 (line in Coconut source)
                    _coconut_match_check_2 = True  #287 (line in Coconut source)
            if _coconut_match_check_2:  #287 (line in Coconut source)
                source = _coconut_match_set_name_source  #287 (line in Coconut source)
                target = _coconut_match_set_name_target  #287 (line in Coconut source)
                if source is float and target is int:  #287 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(  #287 (line in Coconut source)
                        Sometimes(_float_to_int))  #288 (line in Coconut source)
                else:  #287 (line in Coconut source)
                    _coconut_match_check_2 = False  #287 (line in Coconut source)

        if not _coconut_match_check_2:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #290 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #290 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #290 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_19  #290 (line in Coconut source)
                if (_coconut.issubclass)(_coconut_match_temp_20, int):  #290 (line in Coconut source)
                    _coconut_match_set_name_target = _coconut_match_temp_20  #290 (line in Coconut source)
                    if not _coconut_match_kwargs:  #290 (line in Coconut source)
                        _coconut_match_check_2 = True  #290 (line in Coconut source)
            if _coconut_match_check_2:  #290 (line in Coconut source)
                source = _coconut_match_set_name_source  #290 (line in Coconut source)
                target = _coconut_match_set_name_target  #290 (line in Coconut source)
                if source is float:  #290 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(  #290 (line in Coconut source)
                        Sometimes(_coconut_partial(tryVia, int, target)))  #291 (line in Coconut source)
                else:  #290 (line in Coconut source)
                    _coconut_match_check_2 = False  #290 (line in Coconut source)

        if not _coconut_match_check_2:  #293 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #293 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #293 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #293 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_21  #293 (line in Coconut source)
                _coconut_match_set_name_target = _coconut_match_temp_22  #293 (line in Coconut source)
                if not _coconut_match_kwargs:  #293 (line in Coconut source)
                    _coconut_match_check_2 = True  #293 (line in Coconut source)
            if _coconut_match_check_2:  #293 (line in Coconut source)
                source = _coconut_match_set_name_source  #293 (line in Coconut source)
                target = _coconut_match_set_name_target  #293 (line in Coconut source)
                if source is float and target is _Fraction:  #293 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(  #293 (line in Coconut source)
                        Sometimes(_float_to_fraction))  #294 (line in Coconut source)
                else:  #293 (line in Coconut source)
                    _coconut_match_check_2 = False  #293 (line in Coconut source)

        if not _coconut_match_check_2:  #296 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #296 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #296 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #296 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_23  #296 (line in Coconut source)
                _coconut_match_set_name_target = _coconut_match_temp_24  #296 (line in Coconut source)
                if not _coconut_match_kwargs:  #296 (line in Coconut source)
                    _coconut_match_check_2 = True  #296 (line in Coconut source)
            if _coconut_match_check_2:  #296 (line in Coconut source)
                source = _coconut_match_set_name_source  #296 (line in Coconut source)
                target = _coconut_match_set_name_target  #296 (line in Coconut source)
                if source is float and target is complex:  #296 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Always(complex))  #296 (line in Coconut source)
                else:  #296 (line in Coconut source)
                    _coconut_match_check_2 = False  #296 (line in Coconut source)

        if not _coconut_match_check_2:  #297 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #297 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #297 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #297 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_25  #297 (line in Coconut source)
                _coconut_match_set_name_target = _coconut_match_temp_26  #297 (line in Coconut source)
                if not _coconut_match_kwargs:  #297 (line in Coconut source)
                    _coconut_match_check_2 = True  #297 (line in Coconut source)
            if _coconut_match_check_2:  #297 (line in Coconut source)
                source = _coconut_match_set_name_source  #297 (line in Coconut source)
                target = _coconut_match_set_name_target  #297 (line in Coconut source)
                if source is complex and target is float:  #297 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(  #297 (line in Coconut source)
                        Sometimes(lambda z: Just(z.real) if z.imag == 0 else nothing))  #298 (line in Coconut source)
                else:  #297 (line in Coconut source)
                    _coconut_match_check_2 = False  #297 (line in Coconut source)

        if not _coconut_match_check_2:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #300 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #300 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_27  #300 (line in Coconut source)
                _coconut_match_set_name_target = _coconut_match_temp_28  #300 (line in Coconut source)
                if not _coconut_match_kwargs:  #300 (line in Coconut source)
                    _coconut_match_check_2 = True  #300 (line in Coconut source)
            if _coconut_match_check_2:  #300 (line in Coconut source)
                source = _coconut_match_set_name_source  #300 (line in Coconut source)
                target = _coconut_match_set_name_target  #300 (line in Coconut source)
                if source is _Fraction and target is float:  #300 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(  #300 (line in Coconut source)
                        Always(_fraction_to_float))  #301 (line in Coconut source)
                else:  #300 (line in Coconut source)
                    _coconut_match_check_2 = False  #300 (line in Coconut source)

        if not _coconut_match_check_2:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #303 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #303 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_29  #303 (line in Coconut source)
                if (issubclass)(_coconut_match_temp_30, Fixed):  #303 (line in Coconut source)
                    _coconut_match_set_name_target = _coconut_match_temp_30  #303 (line in Coconut source)
                    if not _coconut_match_kwargs:  #303 (line in Coconut source)
                        _coconut_match_check_2 = True  #303 (line in Coconut source)
            if _coconut_match_check_2:  #303 (line in Coconut source)
                source = _coconut_match_set_name_source  #303 (line in Coconut source)
                target = _coconut_match_set_name_target  #303 (line in Coconut source)
                if source is _Fraction:  #303 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(  #303 (line in Coconut source)
                        Sometimes(_coconut_partial(_in_fixed, target)))  #304 (line in Coconut source)
                else:  #303 (line in Coconut source)
                    _coconut_match_check_2 = False  #303 (line in Coconut source)

        if not _coconut_match_check_2:  #306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #306 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #306 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #306 (line in Coconut source)
                if (issubclass)(_coconut_match_temp_31, Fixed):  #306 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_31  #306 (line in Coconut source)
                    _coconut_match_set_name_target = _coconut_match_temp_32  #306 (line in Coconut source)
                    if not _coconut_match_kwargs:  #306 (line in Coconut source)
                        _coconut_match_check_2 = True  #306 (line in Coconut source)
            if _coconut_match_check_2:  #306 (line in Coconut source)
                source = _coconut_match_set_name_source  #306 (line in Coconut source)
                target = _coconut_match_set_name_target  #306 (line in Coconut source)
                if target is _Fraction:  #306 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(  #306 (line in Coconut source)
                        Always(_Fraction))  #307 (line in Coconut source)
                else:  #306 (line in Coconut source)
                    _coconut_match_check_2 = False  #306 (line in Coconut source)

        if not _coconut_match_check_2:  #309 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("source")  #309 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #309 (line in Coconut source)
                if (issubclass)(_coconut_match_temp_33, _Fraction):  #309 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_33  #309 (line in Coconut source)
                    _coconut_match_set_name_target = _coconut_match_temp_34  #309 (line in Coconut source)
                    if not _coconut_match_kwargs:  #309 (line in Coconut source)
                        _coconut_match_check_2 = True  #309 (line in Coconut source)
            if _coconut_match_check_2:  #309 (line in Coconut source)
                source = _coconut_match_set_name_source  #309 (line in Coconut source)
                target = _coconut_match_set_name_target  #309 (line in Coconut source)
                if target is int:  #309 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(  #309 (line in Coconut source)
                        Sometimes(_whole))  #310 (line in Coconut source)
                else:  #309 (line in Coconut source)
                    _coconut_match_check_2 = False  #309 (line in Coconut source)

        if not _coconut_match_check_2:  #312 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #312 (line in Coconut source)
            if _coconut_match_args_len == 2:  #312 (line in Coconut source)
                if not _coconut_match_kwargs:  #312 (line in Coconut source)
                    _coconut_match_check_2 = True  #312 (line in Coconut source)
            if _coconut_match_check_2:  #312 (line in Coconut source)

                return nothing  #312 (line in Coconut source)






        if _coconut_match_check_2 is False:  #270 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _between_numbers', _coconut_match_args, _coconut_match_kwargs)  #270 (line in Coconut source)




def _no_conversion(name: str, tp: T.Any, x: T.Any, hint: str="") -> T.NoReturn:  #318 (line in Coconut source)
    raise TypeError(  #319 (line in Coconut source)
        f"no {name} instance from {show(typeRep(type(x)))} to {show(typeRep(tp))}{hint}")  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_conversion)  #318 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def into(tp: TypeForm[_coconut_typevar_A_2], x: T.Any) -> _coconut_typevar_A_2:  #324 (line in Coconut source)
    """
    into :: forall target source. From source target => source -> target
    -- x as a value of another type, which works for any value of x's type (it's a
    --  TypeError if it wouldn't, even if it would for x): into(int, Int8(3)) == 3
    """  #329 (line in Coconut source)
    _coconut_case_match_to_1 = _conversion(unalias(tp), x)  #330 (line in Coconut source)
    if not TYPE_CHECKING:  #331 (line in Coconut source)
        _coconut_match_temp_35 = _coconut_sentinel  #331 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #331 (line in Coconut source)
    if not TYPE_CHECKING:  #331 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #331 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #331 (line in Coconut source)
        if TYPE_CHECKING:  #331 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #331 (line in Coconut source)
            _coconut_match_set_name_convert = _coconut.unmatched  #331 (line in Coconut source)
            convert = _coconut.unmatched  #331 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #331 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #331 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #331 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_temp_35[0]  #331 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Always):  #331 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is Always and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, Always, 'Always', 1)  #331 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #331 (line in Coconut source)
                        _coconut_match_set_name_convert = _coconut_match_temp_37[0]  #331 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #331 (line in Coconut source)
        if _coconut_case_match_check_1:  #331 (line in Coconut source)
            convert = _coconut_match_set_name_convert  #331 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #331 (line in Coconut source)
        return _coconut_tail_call_of(convert)(x)  #332 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #333 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #333 (line in Coconut source)
            if TYPE_CHECKING:  #333 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #333 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #333 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_35 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #333 (line in Coconut source)
                if _coconut_match_temp_38 is not None:  #333 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38[0]  #333 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, Sometimes):  #333 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is Sometimes and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, Sometimes, 'Sometimes', 1)  #333 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #333 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #333 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #333 (line in Coconut source)
            _no_conversion("From", tp, x, " (it can fail, so use tryInto)")  #334 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #335 (line in Coconut source)
        if TYPE_CHECKING:  #335 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #335 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #335 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #335 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #335 (line in Coconut source)
                _coconut_case_match_check_1 = True  #335 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #335 (line in Coconut source)
            _no_conversion("From", tp, x)  #336 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #330 (line in Coconut source)
        if TYPE_CHECKING:  #330 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #330 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #330 (line in Coconut source)
                _coconut.match_already_handled()  #330 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #330 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #330 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_1))[0]  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, Always) or _coconut.isinstance(_coconut_exhaustiveness_field_0, Sometimes):  #330 (line in Coconut source)
                    _coconut.match_already_handled()  #330 (line in Coconut source)
                else:  #330 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #330 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #330 (line in Coconut source)
            else:  #330 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #330 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #330 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(into)  #324 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #339 (line in Coconut source)

@_coconut_tco  #347 (line in Coconut source)
def tryInto(tp: TypeForm[_coconut_typevar_A_3], x: T.Any) -> Either[TryFromException, _coconut_typevar_A_3]:  #339 (line in Coconut source)
    """
    tryInto
      :: forall target source
       . TryFrom source target => source -> Either (TryFromException source target) target
    -- x as a value of another type, if it can be: tryInto(Int8, 100) == Right(Int8(100)),
    --  and tryInto(Int8, 1000) is a Left. It can also be used for a conversion that
    --  always works
    """  #347 (line in Coconut source)
    _coconut_case_match_to_2 = _conversion(unalias(tp), x)  #348 (line in Coconut source)
    if not TYPE_CHECKING:  #349 (line in Coconut source)
        _coconut_match_temp_42 = _coconut_sentinel  #349 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #349 (line in Coconut source)
    if not TYPE_CHECKING:  #349 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #349 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1:  #349 (line in Coconut source)
        if TYPE_CHECKING:  #349 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #349 (line in Coconut source)
            _coconut_match_set_name_convert = _coconut.unmatched  #349 (line in Coconut source)
            convert = _coconut.unmatched  #349 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #349 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #349 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #349 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_temp_42[0]  #349 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Always):  #349 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Always and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, Always, 'Always', 1)  #349 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #349 (line in Coconut source)
                        _coconut_match_set_name_convert = _coconut_match_temp_44[0]  #349 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #349 (line in Coconut source)
        if _coconut_case_match_check_2:  #349 (line in Coconut source)
            convert = _coconut_match_set_name_convert  #349 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #349 (line in Coconut source)
        return _coconut_tail_call_of(Right)(convert(x))  #350 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #351 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #351 (line in Coconut source)
                _coconut_match_set_name_tryConvert = _coconut.unmatched  #351 (line in Coconut source)
                tryConvert = _coconut.unmatched  #351 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #351 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_42 is not _coconut_case_match_to_2 else _coconut_case_match_to_2  # type: _coconut_matched_fields  #351 (line in Coconut source)
                if _coconut_match_temp_45 is not None:  #351 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45[0]  #351 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, Sometimes):  #351 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is Sometimes and _coconut.len(_coconut_match_temp_46) == 1 else _coconut_match_data_fields(_coconut_match_temp_46, Sometimes, 'Sometimes', 1)  #351 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #351 (line in Coconut source)
                            _coconut_match_set_name_tryConvert = _coconut_match_temp_47[0]  #351 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #351 (line in Coconut source)
            if _coconut_case_match_check_2:  #351 (line in Coconut source)
                tryConvert = _coconut_match_set_name_tryConvert  #351 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #351 (line in Coconut source)
            return _coconut_tail_call_of(_result)(tp, x, tryConvert(x))  #352 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #353 (line in Coconut source)
        if TYPE_CHECKING:  #353 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #353 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #353 (line in Coconut source)
            _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #353 (line in Coconut source)
            if _coconut_match_temp_48 is not None:  #353 (line in Coconut source)
                _coconut_case_match_check_2 = True  #353 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #353 (line in Coconut source)
            _no_conversion("TryFrom", tp, x)  #354 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #348 (line in Coconut source)
        if TYPE_CHECKING:  #348 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #348 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #348 (line in Coconut source)
                _coconut.match_already_handled()  #348 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #348 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #348 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_2))[0]  #348 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, Always) or _coconut.isinstance(_coconut_exhaustiveness_field_1, Sometimes):  #348 (line in Coconut source)
                    _coconut.match_already_handled()  #348 (line in Coconut source)
                else:  #348 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #348 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #348 (line in Coconut source)
            else:  #348 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #348 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #348 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryInto)  #339 (line in Coconut source)


if TYPE_CHECKING:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    def _result(tp: T.Any, x: T.Any, result: T.Any) -> Either[TryFromException, T.Any]:  #357 (line in Coconut source)
        """What a conversion that can fail returned, as an Either with a TryFromException."""  #357 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #361 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #362 (line in Coconut source)
        if _coconut.isinstance(result, Just):  #360 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #360 (line in Coconut source)
            return Right(_coconut_case_y_0)  #360 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #361 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_2):  #361 (line in Coconut source)
            return Left(TryFromException(x, tp))  #361 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #362 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #362 (line in Coconut source)
            return Left(TryFromException(x, tp, Just(exc)))  #362 (line in Coconut source)
        _coconut_case_y_1 = result  #363 (line in Coconut source)
        return _coconut_case_y_1  #363 (line in Coconut source)


else:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    @_coconut_match_params('3 tp, x, result', {"tp": 'T.Any', "x": 'T.Any', "result": 'T.Any', "return": 'Either[TryFromException, T.Any]'})  #357 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)
        """What a conversion that can fail returned, as an Either with a TryFromException."""  #357 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #357 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #357 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
        if not _coconut_match_check_3:  #360 (line in Coconut source)
            if _coconut_match_args_len == 3:  #360 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #360 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #360 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Just, 'Just', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #360 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_50[0]  #360 (line in Coconut source)
                        if not _coconut_match_kwargs:  #360 (line in Coconut source)
                            _coconut_match_check_3 = True  #360 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #360 (line in Coconut source)
                        _coconut_match_check_3 = None  #360 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_49, Just, 'Just', 1, ())  #360 (line in Coconut source)
            if _coconut_match_check_3:  #360 (line in Coconut source)
                y = _coconut_match_set_name_y  #360 (line in Coconut source)

                return _coconut_tail_call_of(Right)(y)  #360 (line in Coconut source)

        if not _coconut_match_check_3:  #361 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs) and ("x" not in _coconut_match_kwargs):  #361 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #361 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #361 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2]  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #361 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #361 (line in Coconut source)
                        if not _coconut_match_kwargs:  #361 (line in Coconut source)
                            _coconut_match_check_3 = True  #361 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #361 (line in Coconut source)
                        _coconut_match_check_3 = None  #361 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_51, Nothing, 'Nothing', 0, ())  #361 (line in Coconut source)
            if _coconut_match_check_3:  #361 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #361 (line in Coconut source)
                x = _coconut_match_set_name_x  #361 (line in Coconut source)

                return _coconut_tail_call_of(Left)(TryFromException(x, tp))  #361 (line in Coconut source)

        if not _coconut_match_check_3:  #362 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs) and ("x" not in _coconut_match_kwargs):  #362 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #362 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #362 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2]  #362 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #362 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, Left, 'Left', 1)  # type: _coconut_matched_fields  #362 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #362 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_54[0]  #362 (line in Coconut source)
                        if not _coconut_match_kwargs:  #362 (line in Coconut source)
                            _coconut_match_check_3 = True  #362 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #362 (line in Coconut source)
                        _coconut_match_check_3 = None  #362 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_53, Left, 'Left', 1, ())  #362 (line in Coconut source)
            if _coconut_match_check_3:  #362 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #362 (line in Coconut source)
                x = _coconut_match_set_name_x  #362 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #362 (line in Coconut source)

                return _coconut_tail_call_of(Left)(TryFromException(x, tp, Just(exc)))  #362 (line in Coconut source)

        if not _coconut_match_check_3:  #363 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #363 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #363 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_55  #363 (line in Coconut source)
                if not _coconut_match_kwargs:  #363 (line in Coconut source)
                    _coconut_match_check_3 = True  #363 (line in Coconut source)
            if _coconut_match_check_3:  #363 (line in Coconut source)
                y = _coconut_match_set_name_y  #363 (line in Coconut source)

                return y  #363 (line in Coconut source)



        if not _coconut_match_check_3:  #357 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #357 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #366 (line in Coconut source)

def unsafeInto(tp: TypeForm[_coconut_typevar_A_4], x: T.Any) -> _coconut_typevar_A_4:  #366 (line in Coconut source)
    """
    unsafeInto :: forall target source. (TryFrom source target, …) => source -> target
    -- like tryInto, but a failure is raised
    """  #370 (line in Coconut source)
    _coconut_case_match_to_3 = tryInto(tp, x)  #371 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #372 (line in Coconut source)
    if TYPE_CHECKING:  #372 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #372 (line in Coconut source)
        _coconut_match_set_name_y = _coconut.unmatched  #372 (line in Coconut source)
        y = _coconut.unmatched  #372 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #372 (line in Coconut source)
        _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #372 (line in Coconut source)
        if _coconut_match_temp_56 is not None:  #372 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_56[0]  #372 (line in Coconut source)
            _coconut_case_match_check_3 = True  #372 (line in Coconut source)
    if _coconut_case_match_check_3:  #372 (line in Coconut source)
        y = _coconut_match_set_name_y  #372 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #372 (line in Coconut source)
        return y  #373 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #374 (line in Coconut source)
        if TYPE_CHECKING:  #374 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #374 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut.unmatched  #374 (line in Coconut source)
            exc = _coconut.unmatched  #374 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #374 (line in Coconut source)
            _coconut_match_temp_57 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #374 (line in Coconut source)
            if _coconut_match_temp_57 is not None:  #374 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_57[0]  #374 (line in Coconut source)
                _coconut_case_match_check_3 = True  #374 (line in Coconut source)
        if _coconut_case_match_check_3:  #374 (line in Coconut source)
            exc = _coconut_match_set_name_exc  #374 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #374 (line in Coconut source)
            raise exc  #375 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #371 (line in Coconut source)
        if TYPE_CHECKING:  #371 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #371 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #371 (line in Coconut source)
                _coconut.match_already_handled()  #371 (line in Coconut source)
            else:  #371 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #371 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #371 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeInto)  #366 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def over(tp: TypeForm[_coconut_typevar_A_5], func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_A_5], x: T.Any) -> T.Any:  #378 (line in Coconut source)
    """
    over
      :: forall target source
       . (From source target, From target source) => (target -> target) -> source -> source
    -- changes x as if it were of another type: over(int, (. + 1), Sum(2)) == Sum(3)
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(into)(type(x), func(into(tp, x)))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over)  #378 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #388 (line in Coconut source)

@_coconut_tco  #394 (line in Coconut source)
def via(through: T.Any, tp: TypeForm[_coconut_typevar_A_6], x: T.Any) -> _coconut_typevar_A_6:  #388 (line in Coconut source)
    """
    via
      :: forall through source target
       . (From source through, From through target) => source -> target
    -- converts x to one type and then to another
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(into)(tp, into(through, x))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(via)  #388 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #398 (line in Coconut source)

@_coconut_tco  #398 (line in Coconut source)
def tryVia(  #398 (line in Coconut source)
    through: T.Any,  #399 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_7],  #400 (line in Coconut source)
    x: T.Any  #401 (line in Coconut source)
    ) -> Either[TryFromException, _coconut_typevar_A_7]:  #402 (line in Coconut source)
    _coconut_case_match_to_4 = tryInto(through, x)  #402 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #403 (line in Coconut source)
    if TYPE_CHECKING:  #403 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #403 (line in Coconut source)
        _coconut_match_set_name_y = _coconut.unmatched  #403 (line in Coconut source)
        y = _coconut.unmatched  #403 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #403 (line in Coconut source)
        _coconut_match_temp_58 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        if _coconut_match_temp_58 is not None:  #403 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_58[0]  #403 (line in Coconut source)
            _coconut_case_match_check_4 = True  #403 (line in Coconut source)
    if _coconut_case_match_check_4:  #403 (line in Coconut source)
        y = _coconut_match_set_name_y  #403 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #403 (line in Coconut source)
        return _coconut_tail_call_of(first)(_coconut_partial(withSource, x), tryInto(tp, y))  #403 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #404 (line in Coconut source)
        if TYPE_CHECKING:  #404 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #404 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut.unmatched  #404 (line in Coconut source)
            exc = _coconut.unmatched  #404 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #404 (line in Coconut source)
            _coconut_match_temp_59 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #404 (line in Coconut source)
            if _coconut_match_temp_59 is not None:  #404 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_59[0]  #404 (line in Coconut source)
                _coconut_case_match_check_4 = True  #404 (line in Coconut source)
        if _coconut_case_match_check_4:  #404 (line in Coconut source)
            exc = _coconut_match_set_name_exc  #404 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #404 (line in Coconut source)
            return _coconut_tail_call_of(Left)(withTarget(tp, exc))  #404 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #398 (line in Coconut source)
        if TYPE_CHECKING:  #398 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #398 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #398 (line in Coconut source)
                _coconut.match_already_handled()  #398 (line in Coconut source)
            else:  #398 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #398 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #398 (line in Coconut source)

    raise _coconut_MatchError('def tryVia[A](through: T.Any, tp: TypeForm[A], x: T.Any) -> Either[TryFromException, A] = match tryInto(through, x):', _coconut_case_match_to_4)  #398 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryVia)  #398 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #407 (line in Coconut source)

@_coconut_tco  #412 (line in Coconut source)
def intoGeneric(tp: TypeForm[_coconut_typevar_A_8], x: T.Any) -> _coconut_typevar_A_8:  #407 (line in Coconut source)
    """
    instance (Generic s, Generic t, GFrom (Rep s) (Rep t)) => From s (Generically t)
    -- converts between data types (or unions) of the same shape: x's constructor to the
    --  one in the same place in the other type, and each of its fields with into
    """  #412 (line in Coconut source)
    origin, args = type_parts(tp)  #413 (line in Coconut source)
    sources = constructors_of(_union_of(type(x)) or type(x))  #414 (line in Coconut source)
    targets = constructors_of(origin)  #415 (line in Coconut source)
    if len(sources) != len(targets):  #416 (line in Coconut source)
        _no_conversion("Generic From", tp, x, " (they don't have as many constructors)")  #417 (line in Coconut source)
    target = targets[sources.index(type(x))]  #418 (line in Coconut source)
    types = (list)(field_types(target, args, origin).values())  #419 (line in Coconut source)
    fields = (list)(tuple.__iter__(x))  #420 (line in Coconut source)
    if len(types) != len(fields):  #421 (line in Coconut source)
        _no_conversion("Generic From", tp, x, " (they don't have as many fields)")  #422 (line in Coconut source)
    return _coconut_tail_call_of(target)(*map(into, types, fields))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intoGeneric)  #407 (line in Coconut source)


__all__ = [  #426 (line in Coconut source)
    "From",  #427 (line in Coconut source)
    "TryFrom",  #428 (line in Coconut source)
    "TryFromException",  #429 (line in Coconut source)
    "withSource",  #430 (line in Coconut source)
    "withTarget",  #431 (line in Coconut source)
    "into",  #432 (line in Coconut source)
    "tryInto",  #433 (line in Coconut source)
    "unsafeInto",  #434 (line in Coconut source)
    "over",  #435 (line in Coconut source)
    "via",  #436 (line in Coconut source)
    "tryVia",  #437 (line in Coconut source)
    "intoGeneric"]  #438 (line in Coconut source)
