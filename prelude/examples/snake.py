#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x53878bd5

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/examples/snake.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Snake: the arrows turn it, every bite makes it longer, and it's over when it
bites itself or the wall. Space starts again, and escape ends it. Or the program
plays by itself, and makes an animation of how it went:

    python -m prelude.examples.snake
    python -m prelude.examples.snake snake.gif
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA  #10 (line in Coconut source)
from prelude import *  # NOQA  #10 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #10 (line in Coconut source)
from prelude.Data.List.Extra import minimumOn  #11 (line in Coconut source)
from prelude.Graphics.Gloss.Export import exportPicturesToGif  #12 (line in Coconut source)
from prelude.Graphics.Gloss.Export import LoopingForever  #12 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.Gloss.Interface.Pure.Game")  # NOQA  #13 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import *  # NOQA  #13 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA  #13 (line in Coconut source)
from prelude.System.Environment import getArgs  #14 (line in Coconut source)
from prelude.System.Random import mkStdGen  #15 (line in Coconut source)
from prelude.System.Random import newStdGen  #15 (line in Coconut source)
from prelude.System.Random import randomR  #15 (line in Coconut source)
from prelude.System.Random import StdGen  #15 (line in Coconut source)

if TYPE_CHECKING:  #17 (line in Coconut source)
    Cell = _coconut.TypeAliasType("Cell", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    Cell = _coconut_type_alias('Cell', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #17 (line in Coconut source)


#: how many cells the field has each way from the middle, and how big they are
REACH, CELL = 10, 20  #20 (line in Coconut source)

UPWARD, DOWNWARD, LEFTWARD, RIGHTWARD = (0, 1), (0, -1), (-1, 0), (1, 0)  #22 (line in Coconut source)


class Game(_coconut.NamedTuple("Game", [("snake", '_coconut.typing.Sequence[Cell]'), ("way", 'Cell'), ("next_way", 'Cell'), ("food", 'Cell'), ("gen", 'StdGen'), ("isOver", 'bool')])):  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
    __slots__ = ()  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
    _coconut_is_data = True  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
    __match_args__ = ('snake', 'way', 'next_way', 'food', 'gen', 'isOver')  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
    def __eq__(self, other):  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
    def __hash__(self):  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
    if not TYPE_CHECKING:  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        snake: _coconut.typing.Sequence[Cell]  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        way: Cell  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        next_way: Cell  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        food: Cell  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        gen: StdGen  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        isOver: bool  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (snake, way, next_way, food, gen, isOver,) = _coconut.data_field_getters(6)  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
    def __new__(cls,  #25 (line in Coconut source)
        snake: _coconut.typing.Sequence[Cell],  # from its head  #26 (line in Coconut source)
        way: Cell,  #27 (line in Coconut source)
        next_way: Cell,  # where it has been told to turn, which it does as it moves  #28 (line in Coconut source)
        food: Cell,  #29 (line in Coconut source)
        gen: StdGen,  #30 (line in Coconut source)
        isOver: bool=False):  #31 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (snake, way, next_way, food, gen, isOver))  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
    if not TYPE_CHECKING:  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        _coconut_data_defaults = {5: __new__.__defaults__[0]}  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
        _field_defaults = {"isOver": __new__.__defaults__[0]}  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('snake', 'way', 'next_way', 'food', 'gen', 'isOver'))  # from its head  # where it has been told to turn, which it does as it moves  #25 (line in Coconut source)


def moved(cell: Cell, way: Cell) -> Cell:  #35 (line in Coconut source)
    return (cell[0] + way[0], cell[1] + way[1])  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moved)  #35 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def is_inside(cell: Cell) -> bool:  #38 (line in Coconut source)
    return _coconut_tail_call_of(all)((abs(x) <= REACH for x in cell))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_inside)  #38 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def with_food(snake: _coconut.typing.Sequence[Cell], gen: StdGen) -> (_coconut.typing.Tuple[Cell, StdGen]):  #41 (line in Coconut source)
    """A cell for the next bite, anywhere but where the snake is."""  #42 (line in Coconut source)
    while True:  #41 (line in Coconut source)
        x, gen1 = randomR((-REACH, REACH), gen)  #43 (line in Coconut source)
        y, gen2 = randomR((-REACH, REACH), gen1)  #44 (line in Coconut source)
        if (x, y) in snake:  #45 (line in Coconut source)
            try:  #45 (line in Coconut source)
                _coconut_tre_check_0 = with_food is _coconut_recursive_func_0  #45 (line in Coconut source)
            except _coconut.NameError:  #45 (line in Coconut source)
                _coconut_tre_check_0 = False  #45 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #45 (line in Coconut source)
                (snake, gen,) = (snake, gen2,)  #45 (line in Coconut source)
                continue  #45 (line in Coconut source)
            else:  #45 (line in Coconut source)
                return _coconut_tail_call_of(with_food)(snake, gen2)  #45 (line in Coconut source)
        return ((x, y), gen2)  #45 (line in Coconut source)
        return None  #41 (line in Coconut source)


_coconut_recursive_func_0 = with_food  #41 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_food)  #41 (line in Coconut source)


def new_game(gen: StdGen) -> Game:  #48 (line in Coconut source)
    _coconut_where_snake_0 = [(0, 0), (-1, 0), (-2, 0)]  #50 (line in Coconut source)


    # What happens:


    return Game(_coconut_where_snake_0, RIGHTWARD, RIGHTWARD, *with_food(_coconut_where_snake_0, gen))  #49 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(new_game)  #48 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def step(time: float, game: Game) -> Game:  #56 (line in Coconut source)
        """One move."""  #56 (line in Coconut source)

        if _coconut.isinstance(game, Game) and _coconut.isinstance(game.isOver, _coconut.bool) and game.isOver is True:  #59 (line in Coconut source)
            _coconut_case_game_0 = game  #59 (line in Coconut source)
            return _coconut_case_game_0  #59 (line in Coconut source)
        head = moved(game.snake[0], game.next_way)  #61 (line in Coconut source)
        # (its tail moves out of the way, unless it has just had a bite)
        rest = game.snake if head == game.food else game.snake[:-1]  #63 (line in Coconut source)
        if head in rest or not is_inside(head):  #64 (line in Coconut source)
            return game._replace(isOver=True)  #65 (line in Coconut source)
        longer = game._replace(snake=[head, *rest], way=game.next_way)  #66 (line in Coconut source)
        if head != game.food:  #67 (line in Coconut source)
            return longer  #68 (line in Coconut source)
        food, gen = with_food(longer.snake, game.gen)  #69 (line in Coconut source)
        return longer._replace(food=food, gen=gen)  #70 (line in Coconut source)


else:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    @_coconut_match_params('1 time, game', {"time": 'float', "game": 'Game', "return": 'Game'})  #56 (line in Coconut source)
    def step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        """One move."""  #56 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #56 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #56 (line in Coconut source)
        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("game" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("game")  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Game if TYPE_CHECKING or _coconut_type(Game) is _coconut_type else _coconut_checkable(Game)):  #59 (line in Coconut source)
                    _coconut_match_set_name_game = _coconut_match_temp_0  #59 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Game and _coconut.len(_coconut_match_temp_0) == 6 else _coconut_match_data_fields(_coconut_match_temp_0, Game, 'Game', 6)  #59 (line in Coconut source)
                    if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[5] is True):  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                game = _coconut_match_set_name_game  #59 (line in Coconut source)

                return game  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("game" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("game")  #60 (line in Coconut source)
                _coconut_match_set_name_game = _coconut_match_temp_2  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                game = _coconut_match_set_name_game  #60 (line in Coconut source)

                head = moved(game.snake[0], game.next_way)  #61 (line in Coconut source)

                rest = game.snake if head == game.food else game.snake[:-1]  #63 (line in Coconut source)
                if head in rest or not is_inside(head):  #64 (line in Coconut source)
                    return _coconut_tail_call_of(game._replace)(isOver=True)  #65 (line in Coconut source)
                longer = game._replace(snake=[head, *rest], way=game.next_way)  #66 (line in Coconut source)
                if head != game.food:  #67 (line in Coconut source)
                    return longer  #68 (line in Coconut source)
                food, gen = with_food(longer.snake, game.gen)  #69 (line in Coconut source)
                return _coconut_tail_call_of(longer._replace)(food=food, gen=gen)  #70 (line in Coconut source)



        if _coconut_match_check_0 is False:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def step', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)




if TYPE_CHECKING:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def handle(event: Event, game: Game) -> Game:  #73 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, EventKey, 'EventKey', 4)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Special, 'Special', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, KeySpace, 'KeySpace', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Down, 'Down', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, EventKey, 'EventKey', 4)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Special, 'Special', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, KeyUp, 'KeyUp', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Down, 'Down', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, EventKey, 'EventKey', 4)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Special, 'Special', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, KeyDown, 'KeyDown', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Down, 'Down', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, EventKey, 'EventKey', 4)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Special, 'Special', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, KeyLeft, 'KeyLeft', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Down, 'Down', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, EventKey, 'EventKey', 4)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Special, 'Special', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, KeyRight, 'KeyRight', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Down, 'Down', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(KeySpace, _coconut.typing.cast(KeySpace, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #75 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Down, _coconut.typing.cast(Down, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #75 (line in Coconut source)
        if _coconut.isinstance(event, EventKey) and _coconut.bool():  #75 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[0]  #75 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Special)  #75 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Special)(_coconut_case_item_0))[0]  #75 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #75 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[1]  #75 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #75 (line in Coconut source)
            if game.isOver:  #75 (line in Coconut source)
                return new_game(game.gen)  #76 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(KeyUp, _coconut.typing.cast(KeyUp, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #77 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Down, _coconut.typing.cast(Down, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #77 (line in Coconut source)
        if _coconut.isinstance(event, EventKey) and _coconut.bool():  #77 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[0]  #77 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Special)  #77 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Special)(_coconut_case_item_3))[0]  #77 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_2)  #77 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[1]  #77 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_3)  #77 (line in Coconut source)
            return turned(game, UPWARD)  #77 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(KeyDown, _coconut.typing.cast(KeyDown, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #78 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Down, _coconut.typing.cast(Down, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #78 (line in Coconut source)
        if _coconut.isinstance(event, EventKey) and _coconut.bool():  #78 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[0]  #78 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Special)  #78 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(Special)(_coconut_case_item_6))[0]  #78 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_7, _coconut_case_instance_4)  #78 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[1]  #78 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_8, _coconut_case_instance_5)  #78 (line in Coconut source)
            return turned(game, DOWNWARD)  #78 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(KeyLeft, _coconut.typing.cast(KeyLeft, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Down, _coconut.typing.cast(Down, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        if _coconut.isinstance(event, EventKey) and _coconut.bool():  #79 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[0]  #79 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, Special)  #79 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(Special)(_coconut_case_item_9))[0]  #79 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_6)  #79 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[1]  #79 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_11, _coconut_case_instance_7)  #79 (line in Coconut source)
            return turned(game, LEFTWARD)  #79 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(KeyRight, _coconut.typing.cast(KeyRight, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #80 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Down, _coconut.typing.cast(Down, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #80 (line in Coconut source)
        if _coconut.isinstance(event, EventKey) and _coconut.bool():  #80 (line in Coconut source)
            _coconut_case_item_12 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[0]  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, Special)  #80 (line in Coconut source)
            _coconut_case_item_13 = _coconut.data_fields_tuple(_coconut.fields_of(Special)(_coconut_case_item_12))[0]  #80 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_13, _coconut_case_instance_8)  #80 (line in Coconut source)
            _coconut_case_item_14 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[1]  #80 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_14, _coconut_case_instance_9)  #80 (line in Coconut source)
            return turned(game, RIGHTWARD)  #80 (line in Coconut source)
        return game  #81 (line in Coconut source)


else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('1 event, game', {"event": 'Event', "game": 'Game', "return": 'Game'})  #73 (line in Coconut source)
    def handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #73 (line in Coconut source)
        if not TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_temp_4 = _coconut_match_temp_5 = _coconut_sentinel  #73 (line in Coconut source)
        if not _coconut_match_check_1:  #75 (line in Coconut source)
            if not TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], EventKey if TYPE_CHECKING or _coconut_type(EventKey) is _coconut_type else _coconut_checkable(EventKey))) if 1 <= _coconut_match_args_len <= 2 else False  #75 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #75 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("game" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #75 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("game")  #75 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, EventKey if TYPE_CHECKING or _coconut_type(EventKey) is _coconut_type else _coconut_checkable(EventKey))):  #75 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_6, EventKey, 'EventKey', 4)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                        _coconut_match_set_name_game = _coconut_match_temp_7  #75 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #75 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_3[0]  #75 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_3[1]  #75 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_8, Special if TYPE_CHECKING or _coconut_type(Special) is _coconut_type else _coconut_checkable(Special))) and (_coconut.isinstance(_coconut_match_temp_9, Down if TYPE_CHECKING or _coconut_type(Down) is _coconut_type else _coconut_checkable(Down))):  #75 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_8, Special, 'Special', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_9, Down, 'Down', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                                if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_5 is not None):  #75 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut_match_temp_4[0]  #75 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_10, KeySpace if TYPE_CHECKING or _coconut_type(KeySpace) is _coconut_type else _coconut_checkable(KeySpace)):  #75 (line in Coconut source)
                                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, KeySpace, 'KeySpace', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                                        if _coconut_match_temp_11 is not None:  #75 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #75 (line in Coconut source)
                                                _coconut_match_check_1 = True  #75 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #75 (line in Coconut source)
                                            _coconut_match_check_1 = None  #75 (line in Coconut source)
                                            _coconut_match_left_out_0 = (_coconut_match_temp_10, KeySpace, 'KeySpace', 0, ())  #75 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #75 (line in Coconut source)
                                    _coconut_match_check_1 = None  #75 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_8, Special, 'Special', 1, ())  #75 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #75 (line in Coconut source)
                            _coconut_match_check_1 = None  #75 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, EventKey, 'EventKey', 4, ())  #75 (line in Coconut source)
                if _coconut_match_check_1:  #75 (line in Coconut source)
                    game = _coconut_match_set_name_game  #75 (line in Coconut source)
                    if game.isOver:  #75 (line in Coconut source)

                        return _coconut_tail_call_of(new_game)(game.gen)  #76 (line in Coconut source)
                    else:  #75 (line in Coconut source)
                        _coconut_match_check_1 = False  #75 (line in Coconut source)
                        if not TYPE_CHECKING:  #75 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], EventKey if TYPE_CHECKING or _coconut_type(EventKey) is _coconut_type else _coconut_checkable(EventKey))) if 1 <= _coconut_match_args_len <= 2 else False  #75 (line in Coconut source)

        if not _coconut_match_check_1:  #77 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("game" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #77 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("game")  #77 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, EventKey if TYPE_CHECKING or _coconut_type(EventKey) is _coconut_type else _coconut_checkable(EventKey))):  #77 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, EventKey, 'EventKey', 4) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #77 (line in Coconut source)
                        _coconut_match_set_name_game = _coconut_match_temp_13  #77 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #77 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[0]  #77 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14[1]  #77 (line in Coconut source)
                            if ((not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_match_temp_15 or _coconut.isinstance(_coconut_match_temp_15, Special if TYPE_CHECKING or _coconut_type(Special) is _coconut_type else _coconut_checkable(Special)))) and ((not TYPE_CHECKING and _coconut_match_temp_5 is _coconut_match_temp_16 or _coconut.isinstance(_coconut_match_temp_16, Down if TYPE_CHECKING or _coconut_type(Down) is _coconut_type else _coconut_checkable(Down)))):  #77 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, Special, 'Special', 1) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_match_temp_15 else _coconut_match_temp_15  # type: _coconut_matched_fields  #77 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Down, 'Down', 0) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_match_temp_16 else _coconut_match_temp_16  # type: _coconut_matched_fields  #77 (line in Coconut source)
                                if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_18 is not None):  #77 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut_match_temp_17[0]  #77 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_19, KeyUp if TYPE_CHECKING or _coconut_type(KeyUp) is _coconut_type else _coconut_checkable(KeyUp)):  #77 (line in Coconut source)
                                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, KeyUp, 'KeyUp', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                                        if _coconut_match_temp_20 is not None:  #77 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                                _coconut_match_check_1 = True  #77 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #77 (line in Coconut source)
                                            _coconut_match_check_1 = None  #77 (line in Coconut source)
                                            _coconut_match_left_out_0 = (_coconut_match_temp_19, KeyUp, 'KeyUp', 0, ())  #77 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #77 (line in Coconut source)
                                    _coconut_match_check_1 = None  #77 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_15, Special, 'Special', 1, ())  #77 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #77 (line in Coconut source)
                            _coconut_match_check_1 = None  #77 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, EventKey, 'EventKey', 4, ())  #77 (line in Coconut source)
                if _coconut_match_check_1:  #77 (line in Coconut source)
                    game = _coconut_match_set_name_game  #77 (line in Coconut source)

                    return _coconut_tail_call_of(turned)(game, UPWARD)  #77 (line in Coconut source)

        if not _coconut_match_check_1:  #78 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("game" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #78 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("game")  #78 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, EventKey if TYPE_CHECKING or _coconut_type(EventKey) is _coconut_type else _coconut_checkable(EventKey))):  #78 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, EventKey, 'EventKey', 4) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_21 else _coconut_match_temp_21  # type: _coconut_matched_fields  #78 (line in Coconut source)
                        _coconut_match_set_name_game = _coconut_match_temp_22  #78 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #78 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_23[0]  #78 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_temp_23[1]  #78 (line in Coconut source)
                            if ((not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_match_temp_24 or _coconut.isinstance(_coconut_match_temp_24, Special if TYPE_CHECKING or _coconut_type(Special) is _coconut_type else _coconut_checkable(Special)))) and ((not TYPE_CHECKING and _coconut_match_temp_5 is _coconut_match_temp_25 or _coconut.isinstance(_coconut_match_temp_25, Down if TYPE_CHECKING or _coconut_type(Down) is _coconut_type else _coconut_checkable(Down)))):  #78 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, Special, 'Special', 1) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_match_temp_24 else _coconut_match_temp_24  # type: _coconut_matched_fields  #78 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, Down, 'Down', 0) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_match_temp_25 else _coconut_match_temp_25  # type: _coconut_matched_fields  #78 (line in Coconut source)
                                if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #78 (line in Coconut source)
                                    _coconut_match_temp_28 = _coconut_match_temp_26[0]  #78 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_28, KeyDown if TYPE_CHECKING or _coconut_type(KeyDown) is _coconut_type else _coconut_checkable(KeyDown)):  #78 (line in Coconut source)
                                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, KeyDown, 'KeyDown', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                                        if _coconut_match_temp_29 is not None:  #78 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                                _coconut_match_check_1 = True  #78 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #78 (line in Coconut source)
                                            _coconut_match_check_1 = None  #78 (line in Coconut source)
                                            _coconut_match_left_out_0 = (_coconut_match_temp_28, KeyDown, 'KeyDown', 0, ())  #78 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #78 (line in Coconut source)
                                    _coconut_match_check_1 = None  #78 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_24, Special, 'Special', 1, ())  #78 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #78 (line in Coconut source)
                            _coconut_match_check_1 = None  #78 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_21, EventKey, 'EventKey', 4, ())  #78 (line in Coconut source)
                if _coconut_match_check_1:  #78 (line in Coconut source)
                    game = _coconut_match_set_name_game  #78 (line in Coconut source)

                    return _coconut_tail_call_of(turned)(game, DOWNWARD)  #78 (line in Coconut source)

        if not _coconut_match_check_1:  #79 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("game" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #79 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("game")  #79 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_30, EventKey if TYPE_CHECKING or _coconut_type(EventKey) is _coconut_type else _coconut_checkable(EventKey))):  #79 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, EventKey, 'EventKey', 4) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_30 else _coconut_match_temp_30  # type: _coconut_matched_fields  #79 (line in Coconut source)
                        _coconut_match_set_name_game = _coconut_match_temp_31  #79 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #79 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_temp_32[0]  #79 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_32[1]  #79 (line in Coconut source)
                            if ((not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_match_temp_33 or _coconut.isinstance(_coconut_match_temp_33, Special if TYPE_CHECKING or _coconut_type(Special) is _coconut_type else _coconut_checkable(Special)))) and ((not TYPE_CHECKING and _coconut_match_temp_5 is _coconut_match_temp_34 or _coconut.isinstance(_coconut_match_temp_34, Down if TYPE_CHECKING or _coconut_type(Down) is _coconut_type else _coconut_checkable(Down)))):  #79 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Special, 'Special', 1) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_match_temp_33 else _coconut_match_temp_33  # type: _coconut_matched_fields  #79 (line in Coconut source)
                                _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, Down, 'Down', 0) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_match_temp_34 else _coconut_match_temp_34  # type: _coconut_matched_fields  #79 (line in Coconut source)
                                if (_coconut_match_temp_35 is not None) and (_coconut_match_temp_36 is not None):  #79 (line in Coconut source)
                                    _coconut_match_temp_37 = _coconut_match_temp_35[0]  #79 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_37, KeyLeft if TYPE_CHECKING or _coconut_type(KeyLeft) is _coconut_type else _coconut_checkable(KeyLeft)):  #79 (line in Coconut source)
                                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, KeyLeft, 'KeyLeft', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                                        if _coconut_match_temp_38 is not None:  #79 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                                _coconut_match_check_1 = True  #79 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #79 (line in Coconut source)
                                            _coconut_match_check_1 = None  #79 (line in Coconut source)
                                            _coconut_match_left_out_0 = (_coconut_match_temp_37, KeyLeft, 'KeyLeft', 0, ())  #79 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #79 (line in Coconut source)
                                    _coconut_match_check_1 = None  #79 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_33, Special, 'Special', 1, ())  #79 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #79 (line in Coconut source)
                            _coconut_match_check_1 = None  #79 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_30, EventKey, 'EventKey', 4, ())  #79 (line in Coconut source)
                if _coconut_match_check_1:  #79 (line in Coconut source)
                    game = _coconut_match_set_name_game  #79 (line in Coconut source)

                    return _coconut_tail_call_of(turned)(game, LEFTWARD)  #79 (line in Coconut source)

        if not _coconut_match_check_1:  #80 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("game" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #80 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("game")  #80 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_39, EventKey if TYPE_CHECKING or _coconut_type(EventKey) is _coconut_type else _coconut_checkable(EventKey))):  #80 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, EventKey, 'EventKey', 4) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_39 else _coconut_match_temp_39  # type: _coconut_matched_fields  #80 (line in Coconut source)
                        _coconut_match_set_name_game = _coconut_match_temp_40  #80 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #80 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_temp_41[0]  #80 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_match_temp_41[1]  #80 (line in Coconut source)
                            if ((not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_match_temp_42 or _coconut.isinstance(_coconut_match_temp_42, Special if TYPE_CHECKING or _coconut_type(Special) is _coconut_type else _coconut_checkable(Special)))) and ((not TYPE_CHECKING and _coconut_match_temp_5 is _coconut_match_temp_43 or _coconut.isinstance(_coconut_match_temp_43, Down if TYPE_CHECKING or _coconut_type(Down) is _coconut_type else _coconut_checkable(Down)))):  #80 (line in Coconut source)
                                _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, Special, 'Special', 1) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_match_temp_42 else _coconut_match_temp_42  # type: _coconut_matched_fields  #80 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, Down, 'Down', 0) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_match_temp_43 else _coconut_match_temp_43  # type: _coconut_matched_fields  #80 (line in Coconut source)
                                if (_coconut_match_temp_44 is not None) and (_coconut_match_temp_45 is not None):  #80 (line in Coconut source)
                                    _coconut_match_temp_46 = _coconut_match_temp_44[0]  #80 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_46, KeyRight if TYPE_CHECKING or _coconut_type(KeyRight) is _coconut_type else _coconut_checkable(KeyRight)):  #80 (line in Coconut source)
                                        _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, KeyRight, 'KeyRight', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                                        if _coconut_match_temp_47 is not None:  #80 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                                _coconut_match_check_1 = True  #80 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #80 (line in Coconut source)
                                            _coconut_match_check_1 = None  #80 (line in Coconut source)
                                            _coconut_match_left_out_0 = (_coconut_match_temp_46, KeyRight, 'KeyRight', 0, ())  #80 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #80 (line in Coconut source)
                                    _coconut_match_check_1 = None  #80 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_42, Special, 'Special', 1, ())  #80 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #80 (line in Coconut source)
                            _coconut_match_check_1 = None  #80 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_39, EventKey, 'EventKey', 4, ())  #80 (line in Coconut source)
                if _coconut_match_check_1:  #80 (line in Coconut source)
                    game = _coconut_match_set_name_game  #80 (line in Coconut source)

                    return _coconut_tail_call_of(turned)(game, RIGHTWARD)  #80 (line in Coconut source)

        if not _coconut_match_check_1:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("game" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("game")  #81 (line in Coconut source)
                _coconut_match_set_name_game = _coconut_match_temp_48  #81 (line in Coconut source)
                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                    _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                game = _coconut_match_set_name_game  #81 (line in Coconut source)

                return game  #81 (line in Coconut source)



        if not _coconut_match_check_1:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def handle', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #73 (line in Coconut source)




@_coconut_tco  #84 (line in Coconut source)
def turned(game: Game, way: Cell) -> Game:  #84 (line in Coconut source)
    """(It can't turn back into itself.)"""  #85 (line in Coconut source)
    if moved(way, game.way) == (0, 0):  #86 (line in Coconut source)
        return game  #86 (line in Coconut source)
    return _coconut_tail_call_of(game._replace)(next_way=way)  #86 (line in Coconut source)


# What it looks like:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(turned)  #84 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def drawn(game: Game) -> Picture:  #92 (line in Coconut source)
    _coconut_where_size_0 = CELL * (2 * REACH + 1)  #104 (line in Coconut source)


    return _coconut_tail_call_of(pictures)([  #92 (line in Coconut source)
        rectangleWire(_coconut_where_size_0, _coconut_where_size_0),  #93 (line in Coconut source)
        color(red, in_cell(game.food, circleSolid(CELL / 2.5))),  #94 (line in Coconut source)
        color(  #95 (line in Coconut source)
            greyN(0.5) if game.isOver else dark(green),  #96 (line in Coconut source)
            pictures(  #97 (line in Coconut source)
                [in_cell(cell, rectangleSolid(CELL - 2, CELL - 2)) for cell in game.snake])),  #98 (line in Coconut source)
        label(0, _coconut_where_size_0 / 2 + 10, f"{len(game.snake) - 3}"),  #101 (line in Coconut source)
        label(-_coconut_where_size_0 / 2, -_coconut_where_size_0 / 2 - 30, "Space to start again" if game.isOver else "")])  #102 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn)  #92 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def in_cell(cell: Cell, picture: Picture) -> Picture:  #107 (line in Coconut source)
    return _coconut_tail_call_of(translate)(CELL * cell[0], CELL * cell[1], picture)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_cell)  #107 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def label(x: float, y: float, s: str) -> Picture:  #111 (line in Coconut source)
    return _coconut_tail_call_of((translate))(x, y,  #114 (line in Coconut source)
        (scale)(0.2, 0.2,  #113 (line in Coconut source)
        text(s)))  #112 (line in Coconut source)


# Playing by itself:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #111 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def steered(game: Game) -> Game:  #121 (line in Coconut source)
    """Turned toward the food, if that's safe."""  #122 (line in Coconut source)
    def _coconut_where_risk_0(way: Cell) -> (_coconut.typing.Tuple[bool, int]):  #124 (line in Coconut source)
        x, y = cell = moved(game.snake[0], way)  #125 (line in Coconut source)
        return (  #126 (line in Coconut source)
            cell in game.snake or not is_inside(cell),  #127 (line in Coconut source)
            abs(x - game.food[0]) + abs(y - game.food[1]))  #128 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_risk_0, None, lambda: {"Cell": lambda: Cell, "_coconut": lambda: _coconut, "bool": lambda: bool, "int": lambda: int})  #124 (line in Coconut source)


    return _coconut_tail_call_of(turned)(game, minimumOn(_coconut_where_risk_0, [UPWARD, DOWNWARD, LEFTWARD, RIGHTWARD]))  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(steered)  #121 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def played(seed: int, moves: int) -> _coconut.typing.Sequence[Game]:  #132 (line in Coconut source)
    """A game, move by move, until it's over or there have been enough of them."""  #133 (line in Coconut source)
    return _coconut_tail_call_of((list))(  #134 (line in Coconut source)
        _coconut_iter_getitem(((takewhile)(lambda game: not game.isOver,  #137 (line in Coconut source)
        (iterate)(_coconut_base_compose(steered, (_coconut_partial(step, 0), 0, False)),  #136 (line in Coconut source)
        new_game(mkStdGen(seed))))), (_coconut.slice(None,  #135 (line in Coconut source)
        moves))))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(played)  #132 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def main(args: _coconut.typing.Sequence[str]) -> IO[Unit]:  #143 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #145 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1:  #145 (line in Coconut source)
            path = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #145 (line in Coconut source)
            games = played(seed=1, moves=200)  #146 (line in Coconut source)
            return exportPicturesToGif(  #147 (line in Coconut source)
                8, LoopingForever(), (480, 500), white, path,  #148 (line in Coconut source)
                lambda n: drawn(games[int(n)]), range(len(games)))  #149 (line in Coconut source)
        return newStdGen.__bind__(lambda gen: play(  #151 (line in Coconut source)
            InWindow("Snake", (480, 500)), white, 8, new_game(gen), drawn, handle, step))  #152 (line in Coconut source)


else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": '_coconut.typing.Sequence[str]', "return": 'IO[Unit]'})  #143 (line in Coconut source)
    def main(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if not _coconut_match_check_2:  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #145 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_49, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_49) == 1):  #145 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_49[0]  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_2 = True  #145 (line in Coconut source)
            if _coconut_match_check_2:  #145 (line in Coconut source)
                path = _coconut_match_set_name_path  #145 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #145 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([path])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #145 (line in Coconut source)

                games = played(seed=1, moves=200)  #146 (line in Coconut source)
                return _coconut_tail_call_of(exportPicturesToGif)(  #147 (line in Coconut source)
                    8, LoopingForever(), (480, 500), white, path,  #148 (line in Coconut source)
                    lambda n: drawn(games[int(n)]), range(len(games)))  #149 (line in Coconut source)

        if not _coconut_match_check_2:  #151 (line in Coconut source)
            if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_2 = True  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)

                return _coconut_tail_call_of(newStdGen.__bind__)(lambda gen: play(  #151 (line in Coconut source)
                    InWindow("Snake", (480, 500)), white, 8, new_game(gen), drawn, handle, step))  #152 (line in Coconut source)



        if _coconut_match_check_2 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def main', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)




if __name__ == "__main__":  #156 (line in Coconut source)
    unIO(getArgs.__bind__(main))  #157 (line in Coconut source)
